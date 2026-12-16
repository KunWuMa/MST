# -*- coding: utf-8 -*-
import os
os.environ['OMP_NUM_THREADS']='2'
os.environ['MKL_NUM_THREADS']='2'
import sys,json,time,pickle,hashlib
from pathlib import Path
import numpy as np,pandas as pd,torch,joblib
from scipy.special import logit
from sklearn.model_selection import StratifiedKFold,train_test_split
from sklearn.linear_model import LogisticRegression
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/'work'
H=ROOT/'base';P=H/'private';P.mkdir(exist_ok=True,parents=True)
import run_adaptation as a

from risk_components import make_model
SEEDS=[20261111,20261112,20261113];CONFIGS=a.CONFIGS
VARIANTS={'Plain':'A1_GRUD_control','Aug':'A2_GRUD_aug'}
MODELS=['Plain_raw','Plain_cal','Aug_raw','Aug_cal','Spline_raw','Spline_cal']
PRIMARY=('Aug_cal','Plain_cal')

def save(name,obj):
 (H/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False,default=lambda x:x.item() if isinstance(x,np.generic) else str(x)),encoding='utf8')

def calfit(y,p):return LogisticRegression(C=1e6,max_iter=2000).fit(logit(np.clip(p,1e-6,1-1e-6)).reshape(-1,1),y)
def calpredict(cal,p):return cal.predict_proba(logit(np.clip(p,1e-6,1-1e-6)).reshape(-1,1))[:,1]
def packet(pre,d):return a.packet(pre,d,np.full(len(d['y']),.5))

def fit_context(label,d,frame,train_pool,eval_ix,seed):
 folder=P/label;folder.mkdir(exist_ok=True)
 # Core fits the model; independent calibration subset is never used for tuning.
 core,cal=train_test_split(train_pool,test_size=.2,random_state=seed,stratify=d['y'][train_pool])
 inner,valid=train_test_split(core,test_size=.2,random_state=seed+1,stratify=d['y'][core])
 np.savez(folder/'split.npz',core=core,calibration=cal,inner_train=inner,inner_validation=valid,evaluation=eval_ix)
 assert set(core).isdisjoint(set(cal)) and set(train_pool).isdisjoint(set(eval_ix))
 pre_inner=a.td.Preprocess().fit(d,inner);pack_inner=packet(pre_inner,d)
 pre=a.td.Preprocess().fit(d,core);pack=packet(pre,d)
 with open(folder/'preprocessing.pkl','wb') as f:pickle.dump(pre,f)
 with open(folder/'inner_preprocessing.pkl','wb') as f:pickle.dump(pre_inner,f)
 output={};selected={};nets={};calibrators={};logs={}
 for variant,oldname in VARIANTS.items():
  candidates=[]
  for cfg in CONFIGS:
   _,history=a.fit(oldname,cfg,20261111,pack_inner,inner,valid)
   candidates.append({'configuration':cfg,'history':history,'criterion':history['best_validation_criterion']})
   print(json.dumps({'context':label,'stage':'selection','model':variant,'lr':cfg['lr'],'epochs':history['best_epoch'],'criterion':history['best_validation_criterion']}),flush=True)
  best=min(candidates,key=lambda z:z['criterion']);cfg=best['configuration'];epochs=best['history']['best_epoch'];selected[variant]={'configuration':cfg,'epochs':epochs};logs[variant]=candidates
  members=[];member_p=[]
  for trainseed in SEEDS:
   net,_=a.fit(oldname,cfg,trainseed,pack,core,epochs=epochs);members.append(net)
   torch.save({'variant':variant,'name':oldname,'seed':trainseed,'configuration':cfg,'epochs':epochs,'state_dict':net.state_dict()},folder/f'{variant}_{trainseed}.pt')
   member_p.append(a.predict(net,pack)[0])
  raw=np.mean(member_p,axis=0);calibrator=calfit(d['y'][cal],raw[cal]);calibrators[variant]=calibrator;nets[variant]=members;output[variant+'_raw']=raw;output[variant+'_cal']=calpredict(calibrator,raw)
 spline=make_model('M2_seven_splines').fit(frame.iloc[core],d['y'][core]);raw=spline.predict_proba(frame)[:,1];splinecal=calfit(d['y'][cal],raw[cal]);output['Spline_raw']=raw;output['Spline_cal']=calpredict(splinecal,raw);joblib.dump({'calibrators':calibrators,'spline':spline,'spline_calibrator':splinecal},folder/'sklearn_models.joblib')
 record={'context':label,'pool_n':len(train_pool),'core_n':len(core),'core_events':int(d['y'][core].sum()),'calibration_n':len(cal),'calibration_events':int(d['y'][cal].sum()),'inner_train_n':len(inner),'inner_validation_n':len(valid),'evaluation_n':len(eval_ix),'selected':selected,'all_selection_runs':logs,'selection_seed':20261111,'final_seeds':SEEDS,'calibration':'untouched source calibration holdout, sigmoid on ensemble logit','calibration_coefficients':{k:{'intercept':float(v.intercept_[0]),'slope':float(v.coef_[0,0])} for k,v in {**calibrators,'Spline':splinecal}.items()}}
 (folder/'training_record.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf8')
 return output,record,(pre,nets,calibrators,spline,splinecal)

def predict_bundle(bundle,d,frame):
 pre,nets,cals,spline,splinecal=bundle;pack=packet(pre,d);out={}
 for variant,members in nets.items():
  raw=np.mean([a.predict(net,pack)[0] for net in members],axis=0);out[variant+'_raw']=raw;out[variant+'_cal']=calpredict(cals[variant],raw)
 raw=spline.predict_proba(frame)[:,1];out['Spline_raw']=raw;out['Spline_cal']=calpredict(splinecal,raw);return out

def main():
 started=time.time();d,frame=a.load('development');n=len(d['y']);allix=np.arange(n)
 cv=np.full((2,n,len(MODELS)),np.nan);foldrows=[];contexts=[]
 for repeat in range(2):
  folds=StratifiedKFold(3,shuffle=True,random_state=20261130+repeat)
  for fold,(pool,ev) in enumerate(folds.split(allix,d['y'])):
   label=f'repeat{repeat}_fold{fold}';out,record,_=fit_context(label,d,frame,pool,ev,20261200+repeat*10+fold)
   for j,m in enumerate(MODELS):cv[repeat,ev,j]=out[m][ev];foldrows.append({'repeat':repeat,'fold':fold,'model':m,**a.td.metrics(d['y'][ev],out[m][ev])})
   contexts.append(record);np.savez_compressed(P/'repeated_oof.npz',predictions=cv,y=d['y'],case_id=d['case_id'],patient_id=d['patient_id'],models=np.array(MODELS));save('重复验证进度.json',{'completed_contexts':[z['context'] for z in contexts],'elapsed_seconds':time.time()-started})
   print(json.dumps({'stage':'outer_context_done','context':label,'Aug_cal_AUC':a.td.metrics(d['y'][ev],out['Aug_cal'][ev],False)['AUROC'],'Aug_cal_Brier':a.td.metrics(d['y'][ev],out['Aug_cal'][ev],False)['Brier'],'Plain_cal_Brier':a.td.metrics(d['y'][ev],out['Plain_cal'][ev],False)['Brier']}),flush=True)
 assert np.isfinite(cv).all()
 pd.DataFrame(foldrows).to_csv(H/'Table_重复外层验证.csv',index=False,encoding='utf-8-sig')
 out,record,bundle=fit_context('final',d,frame,allix,np.array([],dtype=int),20261299)
 contexts.append(record)
 for site in a.td.SITES:
  ds,ff=a.load(site);pred=predict_bundle(bundle,ds,ff);pd.DataFrame({'case_id':ds['case_id'],'patient_id':ds['patient_id'],'death':ds['y'],**pred}).to_csv(P/f'{site}_predictions.csv.gz',index=False,compression='gzip')
  print(json.dumps({'stage':'final_prediction','site':site,'models':{m:a.td.metrics(ds['y'],p,False) for m,p in pred.items()}},ensure_ascii=False),flush=True)
 save('全部训练记录.json',{'contexts':contexts,'elapsed_seconds':time.time()-started})
 save('训练完成.json',{'complete':True,'contexts':7,'checkpoints':42,'neural_fits':70,'elapsed_seconds':time.time()-started})
 print('STABILITY_TRAIN_DONE',flush=True)

if __name__=='__main__':main()
