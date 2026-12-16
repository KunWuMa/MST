from revision_common import *
from bootstrap_tools import *
from sklearn.metrics import roc_auc_score,average_precision_score

def main():
 start=time.time();natural=[];stress=[];paired=[];discrim=[];matched=[];matchpaired=[];curves=[];points=[]
 for site in SITES:
  arr,y=load_site(site);n=len(y);w=resample_weights(n);E=w@y;tie=tie_order(site);ks=[int(np.floor(n*b+.5)) for b in [.05,.10,.15,.20,.25,.30]];budgets=[.05,.1,.15,.2,.25,.3];joint=np.zeros((2,len(MODELS),len(w),2+len(ks)));errs=[]
  for cond,indices in enumerate([[0],STRESS]):
   for j,model in enumerate(MODELS):
    totals=np.zeros((len(w),2+len(ks)))
    for rr in range(len(arr)):
     for si in indices:
      zz=ranked_stats(y,arr[rr,si,:,j],w,tie,ks);totals+=zz/(len(arr)*len(indices));points.append({'site':site,'repeat':rr,'scenario':SC[si]['name'],'model':model,'AUROC':zz[0,0],'AUPRC':zz[0,1],**{f'TP_at_{int(b*100)}pct':zz[0,2+jj] for jj,b in enumerate(budgets)}})
      if rr==0 and si in [0,STRESS[0]]:
       assert abs(zz[0,0]-roc_auc_score(y,arr[rr,si,:,j]))<1e-12
       assert abs(zz[0,1]-average_precision_score(y,arr[rr,si,:,j]))<1e-12
    joint[cond,j]=totals
    print(json.dumps({'site':site,'condition':['natural','structured75'][cond],'model':model,'elapsed':round(time.time()-start)}),flush=True)
   err=((arr[:,indices].astype(float)-y[None,None,:,None])**2).mean((0,1));errs.append(mean_stats(w,err))
  np.savez_compressed(P/f'{site}_joint_bootstrap.npz',ranking=joint,Brier=np.stack(errs),events=E,models=MODELS)
  for cond,label in enumerate(['natural','structured75']):
   for j,model in enumerate(MODELS):
    rec={'site':site,'condition':label,'model':model,'n':n,'deaths':int(y.sum())}
    for metric,z in [('AUROC',joint[cond,j,:,0]),('AUPRC',joint[cond,j,:,1]),('Brier',errs[cond][:,j])]:
     q=interval(z);rec.update({metric:q['estimate'],metric+'_low':q['low'],metric+'_high':q['high'],'bootstrap':q['bootstrap']})
    if cond==0:
     zz=[score(y,p,0.08,True) for p in arr[:,0,:,j]]
     for m in ['calibration_slope','calibration_in_the_large','observed_expected','mean_risk']:rec[m]=np.mean([q[m] for q in zz])
     natural.append(rec)
    else:stress.append(rec)
    for k,b in enumerate(budgets):
     tp=joint[cond,j,:,2+k];tpr=np.divide(tp,E,out=np.full(len(E),np.nan),where=E>0);fp=ks[k]-tp;rr={'site':site,'condition':label,'model':model,'nominal_burden':b,'alerts':ks[k],'actual_burden':ks[k]/n,'n':n,'deaths':int(y.sum())}
     for key,z in [('deaths_flagged',tp),('death_sensitivity',tpr),('false_alerts',fp)]:
      q=interval(z);rr.update({key:q['estimate'],key+'_low':q['low'],key+'_high':q['high']})
     matched.append(rr)
   for aa,bb in selected_comparisons():
    a=MODELS.index(aa);b=MODELS.index(bb)
    for metric,z in [('AUROC',joint[cond,a,:,0]-joint[cond,b,:,0]),('AUPRC',joint[cond,a,:,1]-joint[cond,b,:,1]),('Brier',errs[cond][:,a]-errs[cond][:,b])]:
     rr={'site':site,'condition':label,'comparison':aa+' - '+bb,'metric':metric,**interval(z)};paired.append(rr)
     if metric in ['AUROC','AUPRC']:discrim.append(rr)
    for k,burden in enumerate(budgets):
     dt=joint[cond,a,:,2+k]-joint[cond,b,:,2+k];sen=np.divide(dt,E,out=np.full(len(E),np.nan),where=E>0)
     for metric,z in [('deaths_flagged',dt),('death_sensitivity',sen)]:matchpaired.append({'site':site,'condition':label,'burden':burden,'comparison':aa+' - '+bb,'metric':metric,**interval(z)})
  for aa,bb in selected_comparisons():
   ia=MODELS.index(aa);ib=MODELS.index(bb);z=(errs[1][:,ia]-errs[0][:,ia])-(errs[1][:,ib]-errs[0][:,ib]);paired.append({'site':site,'condition':'structured75','comparison':aa+' - '+bb,'metric':'Brier_degradation',**interval(z)})
  for j,m in enumerate(MODELS):
   for kind,q in [('natural',0)]+[(kk,qq) for kk in ['day','panel_day'] for qq in [.25,.5,.75]]:
    ix=[i for i,s in enumerate(SC) if s['kind']==kind and s['q']==q];b=float(np.mean((arr[:,ix,:,j]-y[None,None])**2));b0=float(np.mean((arr[:,0,:,j]-y[None])**2));curves.append({'site':site,'kind':kind,'q':q,'model':m,'Brier':b,'Brier_degradation':b-b0})
  for name,rows in [('Table_model_natural.csv',natural),('Table_model_stress.csv',stress),('Table_augmented_and_fusion_paired.csv',paired),('Table_allmask_discrimination.csv',discrim),('Table_matched_burden.csv',matched),('Table_matched_burden_paired.csv',matchpaired),('Table_error_curves.csv',curves),('Table_per_mask_ranking.csv',points)]:pd.DataFrame(rows).to_csv(R/name,index=False,encoding='utf-8-sig')
 save(H/'联合统计完成.json',{'complete':True,'patient_bootstrap':B,'stress_masks':60,'rank_estimand':'Average of within-mask and within-OOF-repeat AUROC/AP, not AUROC/AP of averaged risks','alert_burden':'Exact same nearest-integer topK in each bootstrap draw; rank refreshed within every mask/repeat; case hash breaks risk ties without labels','elapsed_seconds':time.time()-start});print('JOINT_DONE',flush=True)
if __name__=='__main__':main()
