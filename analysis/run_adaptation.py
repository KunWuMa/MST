# -*- coding: utf-8 -*-
"""Exploratory source-only sparse-sampling adaptation. No target-domain fitting."""
import os
os.environ['OMP_NUM_THREADS']='2'
os.environ['MKL_NUM_THREADS']='2'
import sys,json,time,copy,pickle,hashlib
from pathlib import Path
import numpy as np,pandas as pd,torch,joblib
from torch import nn
import torch.nn.functional as F
from scipy.special import logit
from sklearn.model_selection import train_test_split
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/'work'
HERE=ROOT/'base';SHARED=ROOT/'inputs'
import train_deep as td
from risk_components import make_model,FEATURES
CONFIGS=[{'h':16,'lr':.001,'dropout':.1},{'h':16,'lr':.003,'dropout':.1}]
MAX_EPOCHS=160;PATIENCE=20;CONSISTENCY=.5

def save(name,d):
 (HERE/name).write_text(json.dumps(d,ensure_ascii=False,indent=2,allow_nan=False,default=lambda x:x.item() if isinstance(x,np.generic) else str(x)),encoding='utf8')

def load(site):
 d=td.load(site);frame=pd.read_csv(SHARED/f'{site}_first.csv.gz',dtype={'case_id':str,'patient_id':str})
 return d,frame

class AdaptModel(nn.Module):
 def __init__(self,name,cfg):
  super().__init__();self.name=name
  self.dynamic=td.GRUD(h=cfg['h'],dropout=cfg['dropout'])
 def forward(self,x,m,delta,demo,base,return_gate=False):
  residual=self.dynamic(x,m,delta,demo)
  weight=torch.ones_like(base);out=residual
  return (out,weight) if return_gate else out

def make(name,cfg,seed):
 np.random.seed(seed);torch.manual_seed(seed);torch.use_deterministic_algorithms(True)
 return AdaptModel(name,cfg)

def sparse_view(pack,seed,rate=None):
 """Drop later sequence observations, retain earliest observed node per feature."""
 rng=np.random.default_rng(seed);m=pack['m'];observed=m.bool();first=observed&(m.cumsum(1)==1)
 if rate is None:rates=rng.choice([.25,.50,.75],size=(len(m),1,1))
 else:rates=np.full((len(m),1,1),rate)
 keep=torch.tensor(rng.random(m.shape)>=rates)|first
 mm=m*keep;delta=torch.ones_like(mm)
 for t in range(1,3):delta[:,t]=1+(1-mm[:,t-1])*delta[:,t-1]
 q=dict(pack);q['m']=mm;q['delta']=delta;q['x']=pack['x']*mm
 return q

def forward(net,pack,ix):
 return net(*[pack[k][ix] for k in ['x','m','delta','demo','base']])

def fit(name,cfg,seed,pack,tr,val=None,epochs=MAX_EPOCHS):
 net=make(name,cfg,seed);opt=torch.optim.AdamW(net.parameters(),lr=cfg['lr'],weight_decay=.001);rng=np.random.default_rng(seed)
 best=np.inf;state=None;wait=0;bestepoch=epochs;hist=[]
 if val is not None:
  vp=[sparse_view(pack,20261121+i,rate) for i,rate in enumerate([.25,.50,.75])]
 aug=('aug' in name)
 for epoch in range(1,epochs+1):
  net.train();total=0.;parts=np.zeros(3);order=rng.permutation(tr)
  for start in range(0,len(order),256):
   ix=order[start:start+256];clean=forward(net,pack,ix);ce=F.binary_cross_entropy_with_logits(clean,pack['y'][ix]);ac=ce*0;kl=ce*0
   if aug:
    batch={k:v[ix] for k,v in pack.items()};sp=sparse_view(batch,seed+epoch*100003+start)
    out=forward(net,sp,np.arange(len(ix)));ac=F.binary_cross_entropy_with_logits(out,pack['y'][ix]);loss=.5*(ce+ac)
   else:loss=ce
   opt.zero_grad();loss.backward();torch.nn.utils.clip_grad_norm_(net.parameters(),5);opt.step();total+=float(loss)*len(ix);parts+=np.array([float(ce),float(ac),float(kl)])*len(ix)
  if val is not None:
   net.eval()
   with torch.no_grad():
    clean_bce=float(F.binary_cross_entropy_with_logits(forward(net,pack,val),pack['y'][val]));sparse_bce=[float(F.binary_cross_entropy_with_logits(forward(net,p,val),pack['y'][val])) for p in vp]
   criterion=.5*clean_bce+.5*np.mean(sparse_bce)
   hist.append({'epoch':epoch,'training_objective':total/len(tr),'clean_CE':parts[0]/len(tr),'aug_CE':parts[1]/len(tr),'KL':parts[2]/len(tr),'validation_clean_BCE':clean_bce,'validation_sparse_BCE':sparse_bce,'validation_selection_BCE':float(criterion)})
   if criterion<best-1e-5:best=float(criterion);state=copy.deepcopy(net.state_dict());bestepoch=epoch;wait=0
   else:wait+=1
   if wait>=PATIENCE:break
 if val is not None:net.load_state_dict(state)
 return net,{'seed':seed,'best_epoch':bestepoch,'best_validation_criterion':best if val is not None else None,'history':hist}

def predict(net,pack):
 net.eval()
 with torch.no_grad():
  p,g=net(*[pack[k] for k in ['x','m','delta','demo','base']],return_gate=True)
 return torch.sigmoid(p).numpy().astype(float),g.numpy().astype(float)

def packet(pre,d,base):
 p=pre.transform(d);p['base']=torch.tensor(logit(np.clip(base,1e-6,1-1e-6)).astype('float32'));return p

