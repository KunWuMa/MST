from revision_common import *
from sklearn.metrics import log_loss

def augmented_training(d,ix):
 # Equal preprocessing and objective mass:three identical clean rows plus three sparse rows.
 # Total sample weight1 for each original patient; all descendants remain in the same training split.
 views=[d]+[seq_sparse(d,20266100+j,q) for j,q in enumerate([.25,.5,.75])]
 out={}
 for name in NEW:
  clean=frame_features(d,name)[ix];x=np.concatenate([clean,clean,clean]+[frame_features(z,name)[ix] for z in views[1:]],0)
  out[name]=x
 return out,np.tile(d['y'][ix],6),np.full(6*len(ix),1/6)

def fit(name,cfg,x,y,w):
 model=c.simple_model(name.replace('_Aug',''),cfg)
 kw={'sample_weight':w} if 'XGB' in name else {'logisticregression__sample_weight':w}
 return model.fit(x,y,**kw)

def main():
 d=c.load_data('development');validation=[d]+[seq_sparse(d,20261121+j,q) for j,q in enumerate([.25,.5,.75])];allrec=[]
 for label in CONTEXTS:
  folder=P/label;folder.mkdir(exist_ok=True)
  if (folder/'summary_aug.joblib').exists():print('SKIP '+label,flush=True);continue
  ss=split(label);inner=ss['inner_train'];valid=ss['inner_validation'];core=ss['core'];cal=ss['calibration'];ev=ss['evaluation']
  assert set(np.r_[core,cal]).isdisjoint(set(ev));assert set(core).isdisjoint(set(cal));assert set(inner).isdisjoint(set(valid))
  xi,yi,wi=augmented_training(d,inner);xc,yc,wc=augmented_training(d,core)
  assert np.allclose(wi.reshape(6,-1).sum(0),1) and np.allclose(wc.reshape(6,-1).sum(0),1)
  models={};rec={}
  for name in NEW:
   cfgs=[{'depth':2,'reg':10},{'depth':3,'reg':10},{'depth':2,'reg':50}] if 'XGB' in name else [{'C':q} for q in [.1,1,10]]
   choices=[]
   for cfg in cfgs:
    model=fit(name,cfg,xi[name],yi,wi);loss=[log_loss(d['y'][valid],model.predict_proba(frame_features(z,name)[valid])[:,1],labels=[0,1]) for z in validation];criterion=.5*loss[0]+.5*np.mean(loss[1:]);choices.append({'configuration':cfg,'criterion':float(criterion)})
   chosen=min(choices,key=lambda z:z['criterion']);model=fit(name,chosen['configuration'],xc[name],yc,wc);p=model.predict_proba(frame_features(d,name)[cal])[:,1];calibrator=c.calfit(d['y'][cal],p);models[name]={'model':model,'cal':calibrator};rec[name]={'selected':chosen,'candidates':choices,'training_patient_n':len(core),'training_augmented_rows':len(yc),'total_training_weight':float(wc.sum()),'calibration_patient_n':len(cal),'outer_evaluation_n':len(ev),'source_only':True}
   print(json.dumps({'context':label,'model':name,'selected':chosen}),flush=True)
  joblib.dump(models,folder/'summary_aug.joblib');save(folder/'training_record.json',rec);allrec.append({'context':label,'models':rec})
 save(H/'E9_E10训练完成.json',{'complete':True,'contexts':CONTEXTS,'new_final_fits':14,'selection_fits':42,'rule':'6 equally weighted rows per patient:3clean+3sparse; no outer-evaluation or target fitting','records':allrec});print('TRAIN_AUG_DONE',flush=True)
if __name__=='__main__':main()
