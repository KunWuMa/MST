from core import *
from evaluate import calstats

def main():
 rows=[];rng=np.random.default_rng(20264555)
 for site in ['test','hospital']:
  meta=json.loads((P/f'{site}_final_metadata.json').read_text('utf8'));pp=np.load(P/f'{site}_final_predictions.npy',mmap_mode='r');y=np.array(meta['y']);sc=meta['scenarios'];pi=meta['source_pi'];conditions=[('natural',0)]+[(f'panel_day{int(q*100)}_mask0',next(i for i,s in enumerate(sc) if s['kind']=='panel_day' and s['q']==q and s['rep']==0)) for q in [.5,.75]]
  for condition,si in conditions:
   for m in ['Spline','Plain','Aug','Summary_XGB','AdaptiveFusion']:
    p=pp[si,:,MODELS.index(m)];metrics=['calibration_in_the_large','calibration_slope','observed_expected','BSS'];dist={k:[] for k in metrics};point=calstats(y,p);point['observed_expected']=float(y.sum()/p.sum());point['BSS']=float(1-np.mean((p-y)**2)/np.mean((pi-y)**2))
    for b in range(2000):
     ix=rng.integers(0,len(y),len(y));yy=y[ix];pv=p[ix]
     if not 0<yy.sum()<len(yy):continue
     z=calstats(yy,pv);z['observed_expected']=float(yy.sum()/pv.sum());z['BSS']=float(1-np.mean((pv-yy)**2)/np.mean((pi-yy)**2))
     for k in metrics:
      if z[k] is not None and np.isfinite(z[k]):dist[k].append(z[k])
    for k in metrics:rows.append({'site':site,'condition':condition,'model':m,'metric':k,'point':point[k],'low':float(np.quantile(dist[k],.025)),'high':float(np.quantile(dist[k],.975)),'valid_bootstrap':len(dist[k]),'attempted':2000})
   print('CALIBRATION_BOOT_DONE '+site+' '+condition,flush=True)
 pd.DataFrame(rows).to_csv(RESULT/'Table_E6_calibration_uncertainty.csv',index=False,encoding='utf-8-sig');save(H/'校准区间完成.json',{'complete':True,'scope':'fixed prediction ordinary patient bootstrap; source constant held fixed; sparse outcomes and calibration separation can yield unstable slopes; fixed stress mask0 only'});print('CALIBRATION_DONE',flush=True)
if __name__=='__main__':main()
