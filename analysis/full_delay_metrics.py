from revision_common import *
rows=[]
for site in SITES:
 p,y=load_site(site);si=next(i for i,s in enumerate(SC) if s['kind']=='latency' and s['q']==2)
 for j,m in enumerate(MODELS):
  sc=[score(y,p[rr,si,:,j],.08) for rr in range(len(p))];rows.append({'site':site,'model':m,'condition':'latency_2d','Brier':np.mean([z['Brier'] for z in sc]),'AUROC':np.mean([z['AUROC'] for z in sc])})
pd.DataFrame(rows).to_csv(R/'Table_full_delay_models.csv',index=False,encoding='utf-8-sig');print('FULL_DELAY_DONE')
