from core import *
from scipy.optimize import brentq

def scenarios(site):
 rows=[{'name':'natural','kind':'natural','q':0,'rep':-1}]
 for kind in ['random_timestamp','day','panel_day']:
  for q in [.25,.5,.75]:
   for rep in range(30):rows.append({'name':f'{kind}_{q}_{rep}','kind':kind,'q':q,'rep':rep})
 for lag in [1,2]:rows.append({'name':f'latency_{lag}d','kind':'latency','q':lag,'rep':-1})
 if site!='hospital':
  rows.append({'name':'date_coarse','kind':'date_coarse','q':0,'rep':-1})
 return rows

def make_scenario(raw,s,devmask,devage):
 kind=s['kind'];q=s['q'];rep=s['rep']
 if kind=='natural':return raw.data()
 if kind in ['random_timestamp','day','panel_day']:return evaluation_deletion(raw,kind,q,rep)
 if kind=='latency':return raw.data(available=raw.av+q*raw.day_ns)
 if kind=='date_coarse':return raw.data(available=(raw.av//raw.day_ns+1)*raw.day_ns-1000)
 raise ValueError(kind)

def calstats(y,p):
 y=np.asarray(y);lp=logit(np.clip(p,1e-6,1-1e-6));out={'calibration_in_the_large':None,'calibration_slope':None,'calibration_intercept':None}
 if 0<y.sum()<len(y):
  out['calibration_in_the_large']=float(brentq(lambda z:expit(lp+z).sum()-y.sum(),-40,40))
  if lp.std()>1e-8:
   # Unpenalized two-parameter calibration logistic fit; bounded Newton steps for numerical stability.
   X=np.c_[np.ones(len(lp)),lp];b=np.array([0.,1.]);success=False
   for _ in range(100):
    pp=expit(X@b);w=np.maximum(pp*(1-pp),1e-12);h=(X.T*w)@X;g=X.T@(y-pp)
    try:step=np.linalg.solve(h,g)
    except np.linalg.LinAlgError:break
    scale=min(1,5/max(np.abs(step).max(),1e-8));b+=scale*step
    if np.abs(step).max()<1e-7:success=True;break
   if success:out.update(calibration_intercept=float(b[0]),calibration_slope=float(b[1]))
 return out

def score(y,p,pi,cal=False):
 b=float(np.mean((p-y)**2));ref=np.mean((y-pi)**2);out={'n':len(y),'events':int(y.sum()),'Brier':b,'BSS':float(1-b/ref),'AUROC':float(roc_auc_score(y,p)) if 0<y.sum()<len(y) else None,'AUPRC':float(average_precision_score(y,p)) if y.sum() else None,'mean_risk':float(p.mean()),'risk_sd':float(p.std()),'observed_expected':float(y.sum()/p.sum()) if p.sum()>0 else None}
 if cal:out.update(calstats(y,p))
 return out

def main():
 t=time.time();dev=load_data('development');settings={};meta={};inputrows=[];bundles={label:reload(label) for label in CONTEXTS};dones=[]
 for site in ['development','test','hospital']:
  rows=scenarios(site);settings[site]=rows;raw=raw_read(site);original=load_data(site);n=raw.n;labels=CONTEXTS[:-1] if site=='development' else ['final'];target={};indices={};sinks={};Rs={};empraw={};donor={}
  for label in labels:
   ix=np.load(ROOT/'base/private'/label/'split.npz')['evaluation'] if site=='development' else np.arange(n);indices[label]=ix
   coreix=np.load(ROOT/'base/private'/label/'split.npz')['core'];donor[label]=(dev['mask'][coreix],dev['demo'][coreix,0]);empraw[label]=Raw(raw.c.iloc[ix].copy().reset_index(drop=True),raw.l) if site=='development' else raw
   file=P/f'{site}_{label}_predictions.npy';target[label]=np.lib.format.open_memmap(file,mode='w+',dtype='float32',shape=(len(rows),len(ix),len(MODELS)));Rs[label]=np.lib.format.open_memmap(P/f'{site}_{label}_availability.npy',mode='w+',dtype='float32',shape=(len(rows),len(ix)));sinks[label]=[]
  for si,s in enumerate(rows):
   dm,da=donor[labels[0]];d=make_scenario(raw,s,dm,da)
   inputrows.append({'site':site,'scenario':s['name'],'kind':s['kind'],'q':s['q'],'mask_rep':s['rep'],'available_cells':int(d['mask'].sum()),'available_cell_fraction':float(d['mask'].mean()),'R_zero_n':int((availability(d)==0).sum()),'patients_all_labs_unavailable':int((d['mask'].sum((1,2))==0).sum()),'raw_sequence_unchanged_n':int(((np.nan_to_num(d['values'],nan=-999)==np.nan_to_num(original['values'],nan=-999)).all((1,2))&(d['mask']==original['mask']).all((1,2))&(d['delta']==original['delta']).all((1,2))).sum()),'snapshot_features_lost':int((np.isfinite(original['first'][:,2:])&~np.isfinite(d['first'][:,2:])).sum())})
   if s['kind'] in ['random_timestamp','day','panel_day']:
    assert np.allclose(d['first'],original['first'],atol=1e-5,equal_nan=True),(site,s['name'],'snapshot changed')
   for label in labels:
    ix=indices[label];subset(d,ix);pred=all_predictions(bundles[label],dd);mat=np.stack([pred[m] for m in MODELS],1);assert np.isfinite(mat).all() and ((mat>=0)&(mat<=1)).all();target[label][si]=mat;Rs[label][si]=availability(dd)
   if si%30==0:print(json.dumps({'site':site,'scenario':si,'total':len(rows),'elapsed':round(time.time()-t)}),flush=True)
  for label in labels:
   target[label].flush();Rs[label].flush();save(P/f'{site}_{label}_metadata.json',{'models':MODELS,'scenarios':rows,'case_id':raw.c.case_id.iloc[indices[label]].to_numpy(str),'patient_id':raw.c.patient_id.iloc[indices[label]].to_numpy(str),'y':raw.c.death.iloc[indices[label]].to_numpy(int),'index':indices[label],'source_pi':bundles[label][2]['pi']});dones.append(site+'_'+label)
  save(H/'评价进度.json',{'completed':dones,'elapsed_seconds':time.time()-t})
 pd.DataFrame(inputrows).to_csv(RESULT/'Table_input_scenario_availability.csv',index=False,encoding='utf-8-sig');save(H/'场景索引.json',settings);save(H/'预测完成.json',{'complete':True,'completed':dones,'elapsed_seconds':time.time()-t});print('PREDICT_DONE',flush=True)
if __name__=='__main__':main()
