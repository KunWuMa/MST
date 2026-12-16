from revision_common import *
from bootstrap_tools import *

def thresholds(site,policy,burden,n):
 rows=pd.read_csv(R/'Table_strict_source_thresholds.csv');a=np.empty((2 if site=='development' else 1,n,len(MODELS)))
 if policy=='legacy_oof':
  dev,_=load_site('development');p=dev[:,0].astype(float);fixed=np.quantile(p.mean(0),1-burden,axis=0)
  if site=='development':
   # Preserve the legacy other-repeat threshold only as a sensitivity, not independent validation.
   for rr in range(2):a[rr]=np.quantile(p[1-rr],1-burden,axis=0)
  else:a[0]=fixed
 else:
  labels=CONTEXTS[:-1] if site=='development' else ['final']
  for label in labels:
   z=rows[rows.context.eq(label)&rows.burden_target.eq(burden)].set_index('model').loc[MODELS,'threshold'].to_numpy();ix=split(label)['evaluation'] if site=='development' else np.arange(n);rr=int(label[6]) if site=='development' else 0;a[rr,ix,:]=z
 return a

def analyse_alerts():
 allrows=[];paired=[]
 for site in SITES:
  arr,y=load_site(site);n=len(y);w=resample_weights(n,20266203);events=w@y
  conditions=[('natural',[0]),('structured75',STRESS)]+[(f'latency{d}',[next(i for i,s in enumerate(SC) if s['kind']=='latency' and s['q']==d)]) for d in [1,2]]
  for policy in ['strict_calibration','legacy_oof']:
   for burden in [.1,.2]:
    th=thresholds(site,policy,burden,n);h0=arr[:,0]>=th;distributions={}
    for condition,indices in conditions:
     hi=arr[:,indices]>=th[:,None];alert=hi.mean((0,1));tp=alert*y[:,None];fp=alert*(1-y[:,None]);flip=(hi!=h0[:,None]).mean((0,1));D={'deaths_flagged':w@tp,'false_alerts':w@fp,'alert_rate':mean_stats(w,alert),'alert_flip_rate':mean_stats(w,flip)};D['death_sensitivity']=np.divide(D['deaths_flagged'],events[:,None],out=np.full_like(D['deaths_flagged'],np.nan),where=events[:,None]>0);distributions[condition]=D
     mask_tp=(hi*y[None,None,:,None]).sum(2).mean(0)
     for j,m in enumerate(MODELS):
      row={'site':site,'policy':policy,'burden_target':burden,'condition':condition,'model':m,'n':n,'deaths':int(y.sum()),'mask_mean_deaths_min':float(mask_tp[:,j].min()),'mask_mean_deaths_max':float(mask_tp[:,j].max())}
      for metric,z in D.items():
       q=interval(z[:,j]);row.update({metric:q['estimate'],metric+'_low':q['low'],metric+'_high':q['high']})
      allrows.append(row)
     for aa,bb in selected_comparisons():
      for metric,z in D.items():paired.append({'site':site,'policy':policy,'burden_target':burden,'condition':condition,'comparison':aa+' - '+bb,'metric':metric,**interval(z[:,MODELS.index(aa)]-z[:,MODELS.index(bb)])})
    for condition,_ in conditions[1:]:
     for j,m in enumerate(MODELS):
      for metric in ['deaths_flagged','false_alerts','death_sensitivity','alert_rate']:paired.append({'site':site,'policy':policy,'burden_target':burden,'condition':condition,'comparison':m+' stress - natural','metric':metric,**interval(distributions[condition][metric][:,j]-distributions['natural'][metric][:,j])})
  print('ALERTS '+site,flush=True)
 pd.DataFrame(allrows).to_csv(R/'Table_frozen_alerts.csv',index=False,encoding='utf-8-sig');pd.DataFrame(paired).to_csv(R/'Table_frozen_alerts_paired.csv',index=False,encoding='utf-8-sig')

def analyse_subgroups():
 rows=[];paired=[]
 for site in SITES:
  arr,y=load_site(site);native=c.availability(c.load_data(site));groups=[('R=0',native==0),('0<R<=0.5',(native>0)&(native<=.5)),('R>0.5',native>.5)]
  for group,mask in groups:
   if not mask.any():continue
   for label,indices in [('natural',[0]),('structured75',STRESS)]:
    err=((arr[:,indices][:,:,mask].astype(float)-y[None,None,mask,None])**2).mean((0,1))
    for j,m in enumerate(MODELS):
     q=ci_mean(err[:,j]) if site!='hospital' else {'estimate':float(err[:,j].mean()),'low':np.nan,'high':np.nan,'bootstrap':0}
     rows.append({'site':site,'group':group,'condition':label,'model':m,'n':int(mask.sum()),'deaths':int(y[mask].sum()),'Brier':q['estimate'],'Brier_low':q['low'],'Brier_high':q['high']})
    comp=[(m,'Spline') for m in MODELS if m!='Spline']+[('AdaptiveFusion','FixedFusion')]
    for aa,bb in comp:
     diff=err[:,MODELS.index(aa)]-err[:,MODELS.index(bb)];q=ci_mean(diff) if site!='hospital' else {'estimate':float(diff.mean()),'low':np.nan,'high':np.nan,'bootstrap':0};paired.append({'site':site,'group':group,'condition':label,'comparison':aa+' - '+bb,'n':int(mask.sum()),'deaths':int(y[mask].sum()),**q})
 pd.DataFrame(rows).to_csv(R/'Table_native_R_stratified.csv',index=False,encoding='utf-8-sig');pd.DataFrame(paired).to_csv(R/'Table_native_R_paired.csv',index=False,encoding='utf-8-sig')

def analyse_gate():
 coverage=[];performance=[];paired=[];bands=[]
 for site in SITES:
  arr,y=load_site(site);K=np.load(P/f'{site}_K.npy',mmap_mode='r');n=len(y);tie=tie_order(site)
  for si,s in enumerate(SC):
   if s['kind'] not in ['natural','latency']:continue
   condition=s['name'];kk=K[si]
   for group,mask in [('K0-3',kk<4),('K4-5',(kk>=4)&(kk<6)),('K6-7',kk>=6)]:
    for j,m in enumerate(MODELS):
     z=[score(y[mask],p[mask],.08,False) for p in arr[:,si,:,j]] if mask.any() else []
     bands.append({'site':site,'condition':condition,'band':group,'model':m,'n':int(mask.sum()),'deaths':int(y[mask].sum()),'Brier':np.mean([q['Brier'] for q in z]) if z else np.nan,'AUROC':np.mean([q['AUROC'] for q in z if q['AUROC'] is not None]) if z and 0<y[mask].sum()<mask.sum() else np.nan})
   for gate in [4,6]:
    mask=kk>=gate;nn=int(mask.sum());e=int(y[mask].sum());cover={'site':site,'condition':condition,'minimum_K':gate,'eligible_n':n,'eligible_deaths':int(y.sum()),'retained_n':nn,'retained_deaths':e,'prediction_coverage':nn/n,'abstention_rate':1-nn/n,'rejected_n':n-nn,'rejected_deaths':int(y.sum())-e,'rejected_event_fraction':(int(y.sum())-e)/int(y.sum()),'rejected_death_rate':float(y[~mask].mean()) if (~mask).any() else np.nan};coverage.append(cover)
    if not nn:continue
    ww=resample_weights(nn,20266204);br=((arr[:,si,mask,:].astype(float)-y[None,mask,None])**2).mean(0);bri=mean_stats(ww,br);auc=[]
    for j,m in enumerate(MODELS):
     rank=np.mean([ranked_stats(y[mask],arr[rr,si,mask,j],ww,tie[mask]) for rr in range(len(arr))],0) if 0<e<nn else np.full((len(ww),2),np.nan);auc.append(rank[:,0]);q=interval(bri[:,j]);qa=interval(rank[:,0]) if 0<e<nn else {'estimate':np.nan,'low':np.nan,'high':np.nan};performance.append({**cover,'model':m,'Brier':q['estimate'],'Brier_low':q['low'],'Brier_high':q['high'],'AUROC':qa['estimate'],'AUROC_low':qa['low'],'AUROC_high':qa['high']})
    auc=np.stack(auc,-1)
    for aa,bb in selected_comparisons():
     ia=MODELS.index(aa);ib=MODELS.index(bb)
     for metric,vals in [('Brier',bri[:,ia]-bri[:,ib]),('AUROC',auc[:,ia]-auc[:,ib])]:
      q=interval(vals) if np.isfinite(vals[0]) else {'estimate':np.nan,'low':np.nan,'high':np.nan,'bootstrap':0};paired.append({'site':site,'condition':condition,'minimum_K':gate,'n':nn,'deaths':e,'comparison':aa+' - '+bb,'metric':metric,**q})
   print('GATE '+site+' '+condition,flush=True)
 pd.DataFrame(coverage).to_csv(R/'Table_gate_coverage.csv',index=False,encoding='utf-8-sig');pd.DataFrame(performance).to_csv(R/'Table_gate_performance.csv',index=False,encoding='utf-8-sig');pd.DataFrame(paired).to_csv(R/'Table_gate_common_paired.csv',index=False,encoding='utf-8-sig');pd.DataFrame(bands).to_csv(R/'Table_quality_band_models.csv',index=False,encoding='utf-8-sig')

def main():
 analyse_alerts();analyse_subgroups();analyse_gate();save(H/'辅助分析完成.json',{'complete':True,'scope':['strict and legacy frozen alerts+pairedCI','fixed native R strata','K>=4 and K>=6 quality gates and rejected events','shared-patient paired comparisons within each gate'],'interpretation':'Conditional performance among retained patients cannot establish safety or account for excluded deaths.'});print('AUX_DONE',flush=True)
if __name__=='__main__':main()
