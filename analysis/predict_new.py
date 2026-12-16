from revision_common import *

def main():
 dev=c.load_data('development');aug={label:joblib.load(P/label/'summary_aug.joblib') for label in CONTEXTS};quality=[]
 for site in SITES:
  raw=c.raw_read(site);labels=CONTEXTS[:-1] if site=='development' else ['final'];indices={label:(split(label)['evaluation'] if site=='development' else np.arange(raw.n)) for label in labels};sinks={label:np.lib.format.open_memmap(P/f'{site}_{label}_aug_predictions.npy',mode='w+',dtype='float32',shape=(len(SC),len(indices[label]),2)) for label in labels};Ks=np.lib.format.open_memmap(P/f'{site}_K.npy',mode='w+',dtype='int8',shape=(len(SC),raw.n))
  for si,s in enumerate(SC):
   d=make_scenario(raw,s,dev['mask'],dev['demo'][:,0]);K=(d['mask'].sum(1)>0).sum(1);assert np.array_equal(K,np.isfinite(d['first'][:,2:]).sum(1));Ks[si]=K
   for label in labels:sinks[label][si]=predict_aug(aug[label],c.subset(d,indices[label]))
   if s['kind'] in ['natural','latency']:
    for band,mask in [('K0-3',K<4),('K4-5',(K>=4)&(K<6)),('K6-7',K>=6)]:quality.append({'site':site,'condition':s['name'],'band':band,'n':int(mask.sum()),'deaths':int(d['y'][mask].sum())})
   if si%30==0:print(json.dumps({'site':site,'scenario':si,'total':len(SC)}),flush=True)
  for z in sinks.values():z.flush()
  Ks.flush()
 pd.DataFrame(quality).to_csv(R/'Table_input_completeness.csv',index=False,encoding='utf-8-sig');save(H/'预测索引.json',{'models':MODELS,'new_models':NEW,'source_indices':SCIX,'scenarios':SC,'structured75_indices':STRESS});save(H/'新增预测完成.json',{'complete':True,'sites':SITES,'scenarios':len(SC)});print('NEW_PREDICT_DONE',flush=True)
if __name__=='__main__':main()
