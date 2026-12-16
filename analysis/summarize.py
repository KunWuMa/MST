from core import *
from evaluate import score,calstats
from scipy.stats import beta

def load_site(site):
 if site!='development':
  pp=np.load(P/f'{site}_final_predictions.npy',mmap_mode='r');meta=json.loads((P/f'{site}_final_metadata.json').read_text('utf8'));return np.asarray(pp)[None],np.array(meta['y']),meta
 dev=load_data(site);rows=json.loads((P/'development_repeat0_fold0_metadata.json').read_text('utf8'))['scenarios'];out=np.empty((2,len(rows),4805,len(MODELS)),np.float32);pis=np.empty((2,4805))
 for label in CONTEXTS[:-1]:
  r=int(label[6]);meta=json.loads((P/f'development_{label}_metadata.json').read_text('utf8'));ix=meta['index'];arr=np.load(P/f'development_{label}_predictions.npy',mmap_mode='r');out[r][:,ix,:]=arr;pis[r,ix]=meta['source_pi']
 np.savez_compressed(P/'development_oof_natural.npz',predictions=out[:,0],y=dev['y'],case_id=dev['case_id'],models=MODELS,pi=pis)
 return out,dev['y'],{'scenarios':rows,'source_pi':float(dev['y'].mean()),'pi_per_patient':pis}

def mean_ci(v,seed=20264000):
 v=np.asarray(v,float);rng=np.random.default_rng(seed);dist=[]
 for b in range(0,2000,100):ix=rng.integers(0,len(v),(100,len(v)));dist.extend(v[ix].mean(1))
 return {'difference':float(v.mean()),'low':float(np.quantile(dist,.025)),'high':float(np.quantile(dist,.975)),'B':2000}

def fastauc(y,p):
 order=np.argsort(-p,kind='mergesort');ys=y[order];ps=p[order];ends=np.r_[np.flatnonzero(np.diff(ps)),len(ps)-1];tp=np.cumsum(ys)[ends];fp=(ends+1)-tp;t0=np.r_[0,tp[:-1]];f0=np.r_[0,fp[:-1]];e=y.sum();return float(np.sum((tp+t0)*(fp-f0)/2)/(e*(len(y)-e))) if 0<e<len(y) else np.nan

def fastap(y,p):
 order=np.argsort(-p,kind='mergesort');ys=y[order];ps=p[order];ends=np.r_[np.flatnonzero(np.diff(ps)),len(ps)-1];tp=np.cumsum(ys)[ends];oldtp=np.r_[0,tp[:-1]];return float(np.sum((tp-oldtp)*tp/(ends+1))/y.sum()) if y.sum() else np.nan

def discrim_boot(y,pred,pairs):
 # pred shape repeats x patient x model. Fixed single stress mask for paired discrimination; all-mask point estimates separately.
 names=sorted(set([a for a,b in pairs]+[b for a,b in pairs]));inds=[MODELS.index(m) for m in names];pred=pred[:,:,inds];rng=np.random.default_rng(20264001);pt=np.array([[np.mean([f(y,v[:,j]) for v in pred]) for f in [fastauc,fastap]] for j in range(len(names))]);dist=np.empty((2000,len(names),2));valid=0
 for b in range(2000):
  ix=rng.integers(0,len(y),len(y));yy=y[ix]
  if not 0<yy.sum()<len(y):continue
  dist[valid]=[[np.mean([f(yy,v[ix,j]) for v in pred]) for f in [fastauc,fastap]] for j in range(len(names))];valid+=1
 rows=[]
 for ia,mname in enumerate(names):
  for j,metric in enumerate(['AUROC','AUPRC']):rows.append({'comparison':mname,'estimate_type':'model_interval','metric':metric,'difference':float(pt[ia,j]),'low':float(np.quantile(dist[:valid,ia,j],.025)),'high':float(np.quantile(dist[:valid,ia,j],.975)),'B':valid})
 for a,b in pairs:
  ia=names.index(a);ib=names.index(b)
  for j,m in enumerate(['AUROC','AUPRC']):rows.append({'comparison':a+' - '+b,'estimate_type':'paired','metric':m,'difference':float(pt[ia,j]-pt[ib,j]),'low':float(np.quantile(dist[:valid,ia,j]-dist[:valid,ib,j],.025)),'high':float(np.quantile(dist[:valid,ia,j]-dist[:valid,ib,j],.975)),'B':valid})
 return rows

def wilson(k,n):
 if not n:return (None,None)
 z=1.95996398454;p=k/n;center=(p+z*z/(2*n))/(1+z*z/n);half=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n);return float(center-half),float(center+half)

def alert(y,p,p0,threshold):
 hi=p>=threshold;h0=p0>=threshold;tp=int(np.sum(hi&(y==1)));fp=int(np.sum(hi&(y==0)));n=len(y);e=int(y.sum());lo,up=wilson(tp,e)
 return {'threshold':threshold,'alert_rate':float(hi.mean()),'alert_flip_rate':float((hi!=h0).mean()),'high_to_low_n':int((h0&~hi).sum()),'low_to_high_n':int((~h0&hi).sum()),'deaths_flagged':tp,'total_deaths':e,'death_sensitivity':tp/e if e else None,'sensitivity_wilson_low':lo,'sensitivity_wilson_high':up,'false_alerts':fp,'alerts_per_detected_death':float(hi.sum()/tp) if tp else None}

def main():
 t=time.time();natural=[];allrows=[];pairsrows=[];curve=[];subgroups=[];calrows=[];alertrows=[];stability=[];diagnostics={};preddata={};cvthreshold={};summary={}
 PAIRS=[('Aug','Plain'),('StructuredAug','Aug'),('CleanClean','Plain'),('SparseOnly','Aug'),('AdaptiveFusion','Spline'),('AdaptiveFusion','FixedFusion'),('HardSwitch','Spline'),('FixedFusion','Spline'),('Summary_LR','Spline'),('Summary_XGB','Spline'),('Summary_XGB','Aug'),('Mask_LR','AgeSex_LR'),('Aug','Shrink25'),('Aug','Shrink50'),('Aug','Shrink75'),('AdaptiveFusion','Summary_LR'),('AdaptiveFusion','Summary_XGB'),('Summary_LR','Aug'),('Summary_LR','Summary_XGB')]
 for site in ['development','test','hospital']:
  pp,y,meta=load_site(site);preddata[site]=(pp,y,meta);sc=meta['scenarios'];pi=meta['source_pi'];base=pp[:,0].astype(float);b0=(base-y[None,:,None])**2;err=(pp.astype(float)-y[None,None,:,None])**2;ix=lambda k,q=None:[i for i,s in enumerate(sc) if s['kind']==k and (q is None or s['q']==q)]
  if site=='development':
   for j,m in enumerate(MODELS):
    cvthreshold[m]={str(b):float(np.quantile(base[:,:,j].mean(0),1-b)) for b in [.1,.2]};stability.append({'model':m,'mean_absolute_between_repeat_drift':float(np.mean(np.abs(base[0,:,j]-base[1,:,j])))})
   save(H/'冻结预警阈值.json',{'source':'two-repeat natural development OOF mean predictions; no target tuning','thresholds':cvthreshold})
  for si,s in enumerate(sc):
   for j,m in enumerate(MODELS):
    rows=[]
    for rep in range(len(pp)):
     z=score(y,pp[rep,si,:,j],pi,cal=(s['kind']=='natural' or (s['kind'] in ['day','panel_day'] and s['q'] in [.5,.75]) or s['kind']=='latency'))
     if site=='development':z['BSS']=float(1-z['Brier']/np.mean((y-meta['pi_per_patient'][rep])**2))
     rows.append(z)
    vals={key:float(np.mean([z[key] for z in rows if z[key] is not None])) if any(z[key] is not None for z in rows) else None for key in rows[0]};vals['n']=len(y);vals['events']=int(y.sum());record={'site':site,'scenario':s['name'],'kind':s['kind'],'q':s['q'],'mask_rep':s['rep'],'model':m,**vals,'Brier_degradation':float((err[:,si,:,j]-b0[:,:,j]).mean()),'mean_absolute_probability_drift':float(np.abs(pp[:,si,:,j]-base[:,:,j]).mean())};allrows.append(record)
    if si==0:natural.append(record)
  structured=ix('day',.75)+ix('panel_day',.75);e75=err[:,structured].mean((0,1));deg=e75-b0.mean(0);drift=np.abs(pp[:,structured]-base[:,None]).mean((0,1));audc=np.zeros_like(e75);absauc=np.zeros_like(e75)
  for kind in ['random_timestamp','day','panel_day']:
   ev=np.stack([b0.mean(0)]+[err[:,ix(kind,q)].mean((0,1)) for q in [.25,.5,.75]],0);aabs=np.trapz(ev,x=[0,.25,.5,.75],axis=0);absauc+=aabs/3;audc+=np.trapz(ev-ev[0],x=[0,.25,.5,.75],axis=0)/3
  targets={'natural_Brier':b0.mean(0),'structured75_Brier':e75,'structured75_degradation':deg,'structured75_probability_drift':drift,'AUDC':audc,'absolute_Brier_AUC':absauc,'latency1_Brier':err[:,ix('latency',1)].mean((0,1)),'latency2_Brier':err[:,ix('latency',2)].mean((0,1))}
  summary[site]={'n':len(y),'events':int(y.sum()),'models':{m:{metric:float(v[:,j].mean()) for metric,v in targets.items()} for j,m in enumerate(MODELS)}}
  for metric,v in targets.items():
   if metric in ['natural_Brier','structured75_Brier']:
    for j,m in enumerate(MODELS):pairsrows.append({'site':site,'comparison':m,'estimate_type':'model_interval','metric':metric,**mean_ci(v[:,j])})
   for a,b in PAIRS:pairsrows.append({'site':site,'comparison':a+' - '+b,'metric':metric,**mean_ci(v[:,MODELS.index(a)]-v[:,MODELS.index(b)])})
  # Preserve paired discrimination inference without changing statistical estimand: natural and prespecified panel-day75 mask0 only.
  for which,si in [('natural',0),('panel_day75_mask0',ix('panel_day',.75)[0])]:
   dr=discrim_boot(y,pp[:,si],PAIRS[:12]+PAIRS[15:]);pairsrows.extend([{'site':site,'scenario':which,**z} for z in dr])
  # Native availability subgroups, plus raw patient scatter/ECDF arrays remain private.
  R=availability(load_data(site));groups=[('R=0',R==0),('0<R<=0.5',(R>0)&(R<=.5)),('R>0.5',R>.5)]
  for group,mask in groups:
   for j,m in enumerate(MODELS):
    if mask.sum():subgroups.append({'site':site,'group':group,'model':m,**score(y[mask],base[:,:,j].mean(0)[mask],pi,False),'Brier_average_over_repeats':float(b0[:,mask,j].mean())})
  # Calibration points from one fixed stress mask so plots do not pretend averaged predictions are one deployed observation.
  for condition,si in [('natural',0),('panel_day50_mask0',ix('panel_day',.5)[0]),('panel_day75_mask0',ix('panel_day',.75)[0]),('latency1',ix('latency',1)[0])]:
   for j,m in enumerate(MODELS):
    p=pp[0,si,:,j];bands=pd.qcut(pd.Series(p),4 if site=='hospital' else 5,duplicates='drop')
    for band in bands.cat.categories:
     mask=(bands==band).to_numpy();k=int(y[mask].sum());n=int(mask.sum());lo,hi=wilson(k,n);calrows.append({'site':site,'condition':condition,'model':m,'n':n,'events':k,'mean_prediction':float(p[mask].mean()),'observed':k/n,'wilson_low':lo,'wilson_high':hi})
  for j,m in enumerate(MODELS):
   for burden in [.1,.2]:
    for si,s in enumerate(sc):
     if s['kind'] not in ['natural','day','panel_day','latency']:continue
     if s['kind'] in ['day','panel_day'] and s['q']!=.75:continue
     for rep in range(len(pp)):
      threshold=float(np.quantile(base[1-rep,:,j],1-burden)) if site=='development' else cvthreshold[m][str(burden)];alertrows.append({'site':site,'model':m,'burden_target':burden,'scenario':s['name'],'kind':s['kind'],'q':s['q'],'mask_rep':s['rep'],'cv_repeat':rep,**alert(y,pp[rep,si,:,j],base[rep,:,j],threshold)})
  save(RESULT/'主要结果摘要.json',summary);print(json.dumps({'summary_done':site,'elapsed':round(time.time()-t)}),flush=True)
 # All raw masks and folds stay available, but are not independent observations.
 tab=pd.DataFrame(allrows);tab.to_csv(RESULT/'Table_all_scenario_metrics.csv',index=False,encoding='utf-8-sig');pd.DataFrame(natural).to_csv(RESULT/'Table_E1_natural_models.csv',index=False,encoding='utf-8-sig');pd.DataFrame(pairsrows).to_csv(RESULT/'Table_paired_patient_bootstrap.csv',index=False,encoding='utf-8-sig');pd.DataFrame(pairsrows).query("estimate_type == 'model_interval'").rename(columns={'comparison':'model','difference':'estimate'}).to_csv(RESULT/'Table_E1_model_confidence_intervals.csv',index=False,encoding='utf-8-sig');pd.DataFrame(subgroups).to_csv(RESULT/'Table_E2_availability_subgroups.csv',index=False,encoding='utf-8-sig');pd.DataFrame(calrows).to_csv(RESULT/'Table_E6_calibration_bins.csv',index=False,encoding='utf-8-sig');pd.DataFrame(alertrows).to_csv(RESULT/'Table_E7_alert_all_masks.csv',index=False,encoding='utf-8-sig');pd.DataFrame(stability).to_csv(RESULT/'Table_E5_retraining_drift.csv',index=False,encoding='utf-8-sig')
 keys=['site','kind','q','model'];grouped=tab.groupby(keys,dropna=False).mean(numeric_only=True).reset_index();grouped.to_csv(RESULT/'Table_E4_missingness_summary.csv',index=False,encoding='utf-8-sig');grouped[grouped.model.isin(['Plain','CleanClean','SparseOnly','Aug','StructuredAug'])].to_csv(RESULT/'Table_E3_ablation.csv',index=False,encoding='utf-8-sig');grouped[grouped.model.isin(['Plain','Aug','Shrink25','Shrink50','Shrink75','SourceConstant'])].to_csv(RESULT/'Table_E6_shrinkage_control.csv',index=False,encoding='utf-8-sig');ag=pd.DataFrame(alertrows).groupby(['site','model','burden_target','kind','q'],dropna=False).mean(numeric_only=True).reset_index();ag=ag.drop(columns=['sensitivity_wilson_low','sensitivity_wilson_high'],errors='ignore');ag.to_csv(RESULT/'Table_E7_alert_summary.csv',index=False,encoding='utf-8-sig');pd.DataFrame(alertrows).query('mask_rep in [-1,0]').to_csv(RESULT/'Table_E7_alert_fixed_mask_counts.csv',index=False,encoding='utf-8-sig')
 # Between-repeat comparison, patient bootstrap shared in both repeats.
 p,y,meta=preddata['development'];rows=[]
 for a,b in [('Aug','Plain'),('StructuredAug','Aug'),('AdaptiveFusion','Spline'),('AdaptiveFusion','FixedFusion')]:
  j=MODELS.index(a);k=MODELS.index(b);v=np.abs(p[0,0,:,j]-p[1,0,:,j])-np.abs(p[0,0,:,k]-p[1,0,:,k]);rows.append({'comparison':a+' - '+b,**mean_ci(v)})
 pd.DataFrame(rows).to_csv(RESULT/'Table_E5_retraining_drift_paired.csv',index=False,encoding='utf-8-sig');save(H/'汇总完成.json',{'complete':True,'elapsed_seconds':time.time()-t,'patient_bootstrap':2000,'stress_discrimination_CI':'prespecified panel-day75 mask0; mean over 30 masks point estimates in full scenario summary','calibration_curves':'one fixed stress mask, not mask-averaged risk'});print('SUMMARY_DONE',flush=True)
if __name__=='__main__':main()
