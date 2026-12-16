from core import *
from sklearn.model_selection import train_test_split
from evaluate import score
from train import seq_sparse

def refit_study(name,data):
 folder=P/'sensitivity'/name;folder.mkdir(parents=True,exist_ok=True);old.P=folder;d=data['development'];out,rec,bundle=old.fit_context('refit',d,frame(d),np.arange(len(d['y'])),np.array([],int),20261299)
 split=np.load(folder/'refit/split.npz');inner=split['inner_train'];valid=split['inner_validation'];core=split['core'];cal=split['calibration'];models={}
 for kind in ['Summary_LR','Summary_XGB']:
  cfgs=[{'C':q} for q in [.1,1,10]] if kind=='Summary_LR' else [{'depth':2,'reg':10},{'depth':3,'reg':10},{'depth':2,'reg':50}];validsets=[d]+[seq_sparse(d,20261121+i,q) for i,q in enumerate([.25,.5,.75])];choices=[]
  for cfg in cfgs:
   model=simple_model(kind,cfg).fit(features(d,kind)[inner],d['y'][inner]);ll=[log_loss(d['y'][valid],model.predict_proba(features(z,kind)[valid])[:,1],labels=[0,1]) for z in validsets];choices.append((.5*ll[0]+.5*np.mean(ll[1:]),cfg))
  cfg=min(choices,key=lambda x:x[0])[1];model=simple_model(kind,cfg).fit(features(d,kind)[core],d['y'][core]);cc=calfit(d['y'][cal],model.predict_proba(features(d,kind)[cal])[:,1]);models[kind]=(model,cc)
 joblib.dump({k:{'model':z[0],'cal':z[1]} for k,z in models.items()},folder/'refit/simple_models.joblib')
 result={'refitted':True,'training_record':rec,'sites':{}}
 for site,ds in data.items():
  if site=='development':continue
  pp=base_predictions(bundle,ds)
  for kind,(model,cc) in models.items():pp[kind]=cpred(cc,model.predict_proba(features(ds,kind))[:,1])
  result['sites'][site]={k:score(ds['y'],v,float(d['y'][core].mean()),True) for k,v in pp.items()};np.savez_compressed(folder/f'{site}_predictions.npz',y=ds['y'],case_id=ds['case_id'],**pp)
 save(RESULT/f'Sensitivity_{name}.json',result);print('SENSITIVITY_DONE '+name,flush=True)
 return result

def load_frame(site):
 return pd.read_csv(ROOT/'inputs'/f'direction2_{"hospital" if site=="hospital" else "mimic"}_early_features.csv.gz',dtype={'case_id':str,'patient_id':str},parse_dates=['admit'])

def make_cohorts(exact=False,minimum=6):
 ml=pd.read_pickle(P/'mimic_all_labs.pkl');hl=pd.read_pickle(P/'hospital_all_labs.pkl');assignment=pd.read_csv(ROOT/'inputs/direction2_assignments.csv.gz',dtype={'case_id':str});mapping=assignment.set_index('case_id').site.to_dict();source=load_frame('development');cohorts={};flow={}
 source['partition']=source.case_id.map(mapping)
 missing=source.partition.isna();source.loc[missing,'partition']=source.loc[missing,'patient_id'].map(lambda x:'MIMIC_test' if int(hashlib.sha256(str(x).encode()).hexdigest()[:8],16)%5==0 else 'MIMIC_train')
 for site in (['development','test'] if exact else ['development','test','hospital']):
  c=(source[source.partition.eq('MIMIC_train' if site=='development' else 'MIMIC_test')].copy() if site!='hospital' else load_frame('hospital'));c['landmark']=(c.admit if exact else c.admit.dt.normalize())+pd.Timedelta(days=3);end=pd.to_datetime(c['discharge'] if site=='hospital' else c.dischtime);evt=end.where(c.death.eq(1)) if site=='hospital' else pd.to_datetime(c.deathtime,errors='coerce');eligible=(end>c.landmark)&(c.death.eq(0)|(evt.notna()&(evt>c.landmark)));c=c[eligible].copy().reset_index(drop=True);raw=Raw(c,hl if site=='hospital' else ml,exact=exact);d=raw.data();keep=np.isfinite(d['first'][:,2:]).sum(1)>=minimum;c=c[keep].copy().reset_index(drop=True);d=subset(d,np.flatnonzero(keep));cohorts[site]=d;flow[site]={'n':len(c),'events':int(c.death.sum()),'minimum_first_labs':minimum,'new_to_original_main':int((~c.case_id.isin(pd.read_csv(ROOT/f'inputs/{site}_day3_cohort.csv.gz',dtype={'case_id':str}).case_id)).sum())};c.to_csv(P/'sensitivity'/f'{"exact72" if exact else "relaxed4"}_{site}_cohort.csv.gz',index=False,compression='gzip')
 return cohorts,flow

def main():
 (P/'sensitivity').mkdir(exist_ok=True);t=time.time();result={}
 # Actual remaining hospital duration, with anomalous death times explicitly flagged.
 durations=[]
 for site in ['development','test','hospital']:
  c=pd.read_csv(ROOT/f'inputs/{site}_day3_cohort.csv.gz',parse_dates=['landmark','end_time','event_time']);end=pd.to_datetime(c.end_time);evt=pd.to_datetime(c.event_time);stay=(end-c.landmark).dt.total_seconds()/86400;event=(evt-c.landmark).dt.total_seconds()/86400
  for group,mask in [('all',np.ones(len(c),bool)),('survivors',c.death.eq(0)),('deaths',c.death.eq(1))]:
   vals=stay[mask];ev=event[mask&c.death.eq(1)]
   durations.append({'site':site,'group':group,'n':int(mask.sum()),'events':int(c.loc[mask,'death'].sum()),'landmark_to_discharge_median_days':float(vals.median()),'landmark_to_discharge_p25':float(vals.quantile(.25)),'landmark_to_discharge_p75':float(vals.quantile(.75)),'landmark_to_death_median_days':float(ev.median()) if len(ev) else None,'death_after_discharge_n':int((c.loc[mask,'event_after_recorded_discharge']==True).sum())})
 pd.DataFrame(durations).to_csv(RESULT/'Table_E8_remaining_hospital_duration.csv',index=False,encoding='utf-8-sig')
 # Full independent reconstruction/refit for exact 72 h and relaxed inclusion; never mix with primary cohort.
 for name,exact,minimum in [('exact72',True,6),('relaxed4',False,4)]:
  data,flow=make_cohorts(exact,minimum);res=refit_study(name,data);result[name]={'flow':flow,'source_split':'original assignment retained; previously unassigned patients allocated by fixed SHA256 modulo-5 rule','results':res};save(H/'敏感性进度.json',{'completed':list(result),'elapsed_seconds':time.time()-t})
 # Death-time inconsistencies: remove from model-fit/calibration core as well as evaluation, fixed old hyperparameters.
 d=load_data('development');folder=ROOT/'base/private/final';sp=np.load(folder/'split.npz');c=pd.read_csv(ROOT/'inputs/development_day3_cohort.csv.gz');bad=c.event_after_recorded_discharge.eq(True).to_numpy();core=sp['core'][~bad[sp['core']]];cal=sp['calibration'][~bad[sp['calibration']]];pre=td.Preprocess().fit(d,core);ppack=pack(pre,d);rec=json.loads((folder/'training_record.json').read_text('utf8'));nets={};cals={};counts={'development_excluded':int(bad.sum()),'core_excluded':int(bad[sp['core']].sum()),'calibration_excluded':int(bad[sp['calibration']].sum())}
 sf=P/'sensitivity'/'exclude_inconsistent';sf.mkdir(exist_ok=True)
 for kind,oldname in [('Plain','A1_GRUD_control'),('Aug','A2_GRUD_aug')]:
  cfg=rec['selected'][kind]['configuration'];epochs=rec['selected'][kind]['epochs'];nets[kind]=[]
  for seed in SEEDS:
   net,_=a.fit(oldname,cfg,seed,ppack,core,epochs=epochs);nets[kind].append(net);torch.save({'state_dict':net.state_dict(),'configuration':cfg,'epochs':epochs},sf/f'{kind}_{seed}.pt')
  pred=np.mean([a.predict(net,ppack)[0] for net in nets[kind]],0);cals[kind]=calfit(d['y'][cal],pred[cal])
 spline=make_model('M2_seven_splines').fit(frame(d).iloc[core],d['y'][core]);scal=calfit(d['y'][cal],spline.predict_proba(frame(d).iloc[cal])[:,1]);pickle.dump(pre,open(sf/'preprocessing.pkl','wb'));joblib.dump({'calibrators':cals,'spline':spline,'spline_calibrator':scal},sf/'sklearn_models.joblib');np.savez(sf/'split.npz',core=core,calibration=cal);bundle=(pre,nets,cals,spline,scal);pi=float(d['y'][core].mean());rr={}
 for site in ['test','hospital']:
  ds=load_data(site);cc=pd.read_csv(ROOT/f'inputs/{site}_day3_cohort.csv.gz');ok=~cc.event_after_recorded_discharge.eq(True).to_numpy();counts[site+'_excluded']=int((~ok).sum());ds=subset(ds,np.flatnonzero(ok));pred=base_predictions(bundle,ds);rr[site]={kind:score(ds['y'],v,pi,True) for kind,v in pred.items()};np.savez_compressed(sf/f'{site}_predictions.npz',y=ds['y'],case_id=ds['case_id'],**pred)
 save(RESULT/'Sensitivity_exclude_inconsistent.json',{'counts':counts,'refit':True,'hyperparameters':'frozen original final settings, preprocessing and models refitted on anomaly-excluded source core, calibration refitted on anomaly-excluded source calibration','sites':rr});result['exclude_inconsistent']={'counts':counts,'sites':rr}
 save(H/'敏感性完成.json',{'complete':True,'results':result,'elapsed_seconds':time.time()-t});print('SENSITIVITY_ALL_DONE',flush=True)
if __name__=='__main__':main()
