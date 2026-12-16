from core import *
from torch.nn import functional as TF

def sparse_pool(pack,pool,ix,pre,rng):
 view=rng.integers(0,len(pool['values']),len(ix));d={k:pool[k][view,ix] for k in ['values','mask','delta']};q=dict(pack);q={k:v[ix] for k,v in q.items()};x=pre.scale_x(d['values']);q['x']=torch.tensor(np.nan_to_num(x,nan=0).astype('float32'));q['m']=torch.tensor(d['mask']);q['delta']=torch.tensor(d['delta']);return q

def fit_extra(name,cfg,seed,pack0,tr,val=None,epochs=160,pool=None,pre=None):
 net=a.make('A1_GRUD_control',cfg,seed);opt=torch.optim.AdamW(net.parameters(),lr=cfg['lr'],weight_decay=.001);rng=np.random.default_rng(seed);best=np.inf;wait=0;state=None;history=[];bestepoch=epochs
 if val is not None:views=[a.sparse_view(pack0,20261121+i,q) for i,q in enumerate([.25,.5,.75])]
 for epoch in range(1,epochs+1):
  net.train();order=rng.permutation(tr)
  for start in range(0,len(order),256):
   ix=order[start:start+256]
   if name=='StructuredAug':sp=sparse_pool(pack0,pool,ix,pre,rng)
   else:sp=a.sparse_view({k:v[ix] for k,v in pack0.items()},seed+epoch*100003+start)
   if name=='SparseOnly':loss=TF.binary_cross_entropy_with_logits(a.forward(net,sp,np.arange(len(ix))),pack0['y'][ix])
   else:
    clean=a.forward(net,pack0,ix);ce=TF.binary_cross_entropy_with_logits(clean,pack0['y'][ix])
    # Two independent dropout draws, same optimizer updates; unlike duplicating identical scalar loss.
    second=a.forward(net,pack0,ix) if name=='CleanClean' else a.forward(net,sp,np.arange(len(ix)))
    loss=.5*(ce+TF.binary_cross_entropy_with_logits(second,pack0['y'][ix]))
   opt.zero_grad();loss.backward();torch.nn.utils.clip_grad_norm_(net.parameters(),5);opt.step()
  if val is not None:
   net.eval()
   with torch.no_grad():crit=.5*float(TF.binary_cross_entropy_with_logits(a.forward(net,pack0,val),pack0['y'][val]))+.5*np.mean([float(TF.binary_cross_entropy_with_logits(a.forward(net,z,val),pack0['y'][val])) for z in views])
   history.append(float(crit))
   if crit<best-1e-5:best=float(crit);state=copy.deepcopy(net.state_dict());bestepoch=epoch;wait=0
   else:wait+=1
   if wait>=20:break
 if val is not None:net.load_state_dict(state)
 return net,{'configuration':cfg,'epochs':bestepoch,'criterion':best if val is not None else None,'history':history}

def train_context(label,d,pool):
 folder=P/label;folder.mkdir(exist_ok=True);s=np.load(ROOT/'base/private'/label/'split.npz');inner=s['inner_train'];valid=s['inner_validation'];core=s['core'];cal=s['calibration']
 pre=pickle.load(open(ROOT/'base/private'/label/'preprocessing.pkl','rb'));ipre=pickle.load(open(ROOT/'base/private'/label/'inner_preprocessing.pkl','rb'));p=pack(pre,d);ip=pack(ipre,d);validate=[d]+[seq_sparse(d,20261121+i,q) for i,q in enumerate([.25,.5,.75])];models={};logs={}
 for name in SIMPLE:
  cfgs=[{'depth':2,'reg':10},{'depth':3,'reg':10},{'depth':2,'reg':50}] if name=='Summary_XGB' else [{'C':q} for q in [.1,1,10]]
  runs=[]
  for cfg in cfgs:
   model=simple_model(name,cfg).fit(features(d,name)[inner],d['y'][inner]);loss=[log_loss(d['y'][valid],model.predict_proba(features(z,name)[valid])[:,1],labels=[0,1]) for z in validate];crit=.5*loss[0]+.5*np.mean(loss[1:]);runs.append({'configuration':cfg,'criterion':crit})
  selected=min(runs,key=lambda x:x['criterion']);model=simple_model(name,selected['configuration']).fit(features(d,name)[core],d['y'][core]);calibrator=calfit(d['y'][cal],model.predict_proba(features(d,name)[cal])[:,1]);models[name]={'model':model,'cal':calibrator};logs[name]={'selected':selected,'candidates':runs}
  print(json.dumps({'context':label,'model':name,'selected':selected}),flush=True)
 joblib.dump(models,folder/'simple.joblib');extra={'cals':{},'pi':float(d['y'][core].mean())}
 for name in ABLATIONS:
  choices=[]
  for cfg in a.CONFIGS:
   _,rec=fit_extra(name,cfg,20261111,ip,inner,valid,pool=pool,pre=ipre);choices.append(rec)
  selected=min(choices,key=lambda x:x['criterion']);cfg=selected['configuration'];epochs=selected['epochs'];logs[name]={'selected':selected,'candidates':choices};pred=[]
  for seed in SEEDS:
   net,_=fit_extra(name,cfg,seed,p,core,epochs=epochs,pool=pool,pre=pre);torch.save({'configuration':cfg,'state_dict':net.state_dict(),'epochs':epochs,'seed':seed},folder/f'{name}_{seed}.pt');pred.append(a.predict(net,p)[0])
  extra['cals'][name]=calfit(d['y'][cal],np.mean(pred,0)[cal]);print(json.dumps({'context':label,'model':name,'epochs':epochs,'selection_BCE':selected['criterion']}),flush=True)
 # Source-only hard-switch threshold: inner-trained base models, separately fitted source calibration, chosen on internal validation.
 rec=json.loads((ROOT/'base/private'/label/'training_record.json').read_text('utf8'))['selected']['Aug'];innerps=[]
 for seed in SEEDS:
  net,_=a.fit('A2_GRUD_aug',rec['configuration'],seed,ip,inner,epochs=rec['epochs']);innerps.append([a.predict(net,pack(ipre,z))[0] for z in validate])
 pp=np.mean(innerps,axis=0);ical=calfit(d['y'][cal],pp[0,cal]);pp=np.array([cpred(ical,z) for z in pp]);static=make_model('M2_seven_splines').fit(frame(d).iloc[inner],d['y'][inner]);ps=static.predict_proba(frame(d))[:,1];scal=calfit(d['y'][cal],ps[cal]);ps=cpred(scal,ps);rr=[availability(z) for z in validate];choices=[]
 for threshold in [0,.25,.5,.75,1,1.01]:
  loss=[log_loss(d['y'][valid],np.where(R>=threshold,pv,ps)[valid],labels=[0,1]) for R,pv in zip(rr,pp)];choices.append({'threshold':threshold,'criterion':.5*loss[0]+.5*np.mean(loss[1:])})
 extra['hard_threshold']=min(choices,key=lambda z:(z['criterion'],-z['threshold']))['threshold'];logs['HardSwitch']={'candidates':choices,'selected':extra['hard_threshold'],'selection_set':'inner validation only; inner base calibrators fit source calibration only'}
 joblib.dump(extra,folder/'extra.joblib');save(folder/'training_record.json',logs)
 return logs

def seq_sparse(d,seed,q):
 rng=np.random.default_rng(seed);m=d['mask'];first=(m>0)&(m.cumsum(1)==1);keep=(rng.random(m.shape)>=q)|first;mm=m*keep;v=d['values'].copy();v[mm==0]=np.nan;delta=np.ones_like(mm)
 for t in range(1,3):delta[:,t]=1+(1-mm[:,t-1])*delta[:,t-1]
 return {**d,'values':v,'mask':mm,'delta':delta}

def main():
 start=time.time();d=load_data('development');pool=dict(np.load(P/'structured_training_pool.npz'));records=[]
 for label in CONTEXTS:
  if (P/label/'extra.joblib').exists():print('RESUME_SKIP '+label,flush=True);continue
  records.append({'context':label,'record':train_context(label,d,pool)});save(H/'训练进度.json',{'completed':[z for z in CONTEXTS if (P/z/'extra.joblib').exists()],'elapsed_seconds':time.time()-start})
 save(H/'新增训练完成.json',{'complete':True,'contexts':CONTEXTS,'extra_checkpoints':63,'elapsed_seconds':time.time()-start,'xgboost':__import__('xgboost').__version__});print('TRAIN_DONE',flush=True)
if __name__=='__main__':main()
