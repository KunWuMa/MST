from core import *
from evaluate import score
from summarize import mean_ci

def bundle_at(folder):
 pre=pickle.load(open(folder/'preprocessing.pkl','rb'));z=joblib.load(folder/'sklearn_models.joblib');nets={}
 for kind,oldname in old.VARIANTS.items():
  nets[kind]=[]
  for seed in SEEDS:
   cc=torch.load(folder/f'{kind}_{seed}.pt',map_location='cpu',weights_only=False);net=a.make(oldname,cc['configuration'],seed);net.load_state_dict(cc['state_dict']);net.eval();nets[kind].append(net)
 return pre,nets,z['calibrators'],z['spline'],z['spline_calibrator']

def main():
 rows=[];pairs=[];ml=pd.read_pickle(P/'mimic_all_labs.pkl');hl=pd.read_pickle(P/'hospital_all_labs.pkl')
 for name,sites in [('exact72',['test']),('relaxed4',['test','hospital'])]:
  folder=P/'sensitivity'/name/'refit';bundle=bundle_at(folder);sp=np.load(folder/'split.npz');devc=pd.read_csv(P/'sensitivity'/f'{name}_development_cohort.csv.gz');pi=float(devc.death.iloc[sp['core']].mean())
  for site in sites:
   c=pd.read_csv(P/'sensitivity'/f'{name}_{site}_cohort.csv.gz',dtype={'case_id':str,'patient_id':str},parse_dates=['admit','landmark']);raw=Raw(c,hl if site=='hospital' else ml,exact=name=='exact72');d=raw.data();y=d['y'];natural=base_predictions(bundle,d);saved=np.load(P/'sensitivity'/name/f'{site}_predictions.npz')
   for m in BASE:assert np.allclose(natural[m],saved[m],atol=1e-7)
   err={m:[] for m in BASE};outpred=[]
   for mech in ['day','panel_day']:
    for rep in range(30):
     dd=raw.deletion(mech,.75,rep);pp=base_predictions(bundle,dd);outpred.append(np.stack([pp[m] for m in BASE],1))
     for m,v in pp.items():err[m].append((v-y)**2);rows.append({'sensitivity':name,'site':site,'mechanism':mech,'q':.75,'mask_rep':rep,'model':m,**score(y,v,pi,False),'Brier_degradation':float(np.mean((v-y)**2-(natural[m]-y)**2))})
   np.savez_compressed(P/'sensitivity'/name/f'{site}_stress75_predictions.npz',predictions=np.array(outpred,np.float32),models=BASE,y=y)
   e={m:np.mean(z,0) for m,z in err.items()};de={m:z-(natural[m]-y)**2 for m,z in e.items()}
   for a,b in [('Aug','Plain'),('Aug','Spline')]:
    for metric,v in [('absolute_Brier',e[a]-e[b]),('degradation',de[a]-de[b])]:pairs.append({'sensitivity':name,'site':site,'comparison':a+' - '+b,'metric':metric,**mean_ci(v)})
   print('SENSITIVITY_STRESS_DONE '+name+' '+site,flush=True)
 pd.DataFrame(rows).to_csv(RESULT/'Table_E8_refit_stress.csv',index=False,encoding='utf-8-sig');pd.DataFrame(pairs).to_csv(RESULT/'Table_E8_refit_stress_paired.csv',index=False,encoding='utf-8-sig');save(H/'敏感性压力测试完成.json',{'complete':True,'masks':30,'mechanisms':['day','panel_day'],'rates':[.75]});print('SENSITIVITY_STRESS_ALL_DONE',flush=True)
if __name__=='__main__':main()
