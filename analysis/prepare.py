from core import *

def main():
 t=time.time();sources=[]
 def labs(site):
  return pd.read_csv(ROOT/'inputs'/f'{site}_labs.csv.gz',dtype={'case_id':str},parse_dates=['sample_time','available'])
 ml=labs('mimic');hl=labs('hospital')
 ml.to_pickle(P/'mimic_all_labs.pkl');hl.to_pickle(P/'hospital_all_labs.pkl');meta={}
 for site,lab in [('development',ml),('test',ml),('hospital',hl)]:
  c=pd.read_csv(ROOT/f'inputs/{site}_day3_cohort.csv.gz',dtype={'case_id':str,'patient_id':str},parse_dates=['admit','landmark']);raw=Raw(c,lab);d=raw.data();olddata=load_data(site)
  for key in ['values','mask','delta','first']:assert np.allclose(d[key],olddata[key],equal_nan=True,atol=1e-6),(site,key)
  pd.to_pickle(raw,P/f'{site}_raw.pkl');R=availability(d);meta[site]={'n':len(c),'events':int(c.death.sum()),'raw_rows':len(raw.l),'reconstructed_cache_matches':True,'R_zero':int((R==0).sum()),'R_median':float(np.median(R)),'cell_availability':float(d['mask'].mean())}
  if site=='development':
   pool=[]
   for mech in ['random_timestamp','day','panel_day']:
    for q in [.25,.5,.75]:
     for rep in [1000,1001,1002]:pool.append(raw.deletion(mech,q,rep))
   np.savez_compressed(P/'structured_training_pool.npz',values=np.stack([x['values'] for x in pool]),mask=np.stack([x['mask'] for x in pool]),delta=np.stack([x['delta'] for x in pool]))
  print(json.dumps({'prepared':site,**meta[site]}),flush=True)
 save(H/'数据与输入核验.json',{'sites':meta,'elapsed_seconds':time.time()-t,'structured_training_pool_views':27,'original_files':len(sources)})
if __name__=='__main__':main()
