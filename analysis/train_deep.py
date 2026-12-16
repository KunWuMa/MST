import os
os.environ['OMP_NUM_THREADS']='2'
os.environ['MKL_NUM_THREADS']='2'
os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8'
import json,copy,sys,time,hashlib
from pathlib import Path
import numpy as np,pandas as pd
import torch
from torch import nn
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score,average_precision_score
from scipy.special import expit,logit
from scipy.optimize import brentq
from sklearn.linear_model import LogisticRegression

from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/'work'
HERE=ROOT/'base';SHARED=ROOT/'inputs';SITES=['development','test','hospital']
SEEDS=[20261111,20261112,20261113];FEATURES=['creatinine','hemoglobin','wbc','platelets','sodium','potassium','glucose']
torch.set_num_threads(2);DEVICE=torch.device('cpu')

def write(name,data):
 (HERE/name).write_text(json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False,default=lambda x:x.item() if isinstance(x,np.generic) else str(x)),encoding='utf8')

def load(site):
 d=dict(np.load(SHARED/(site+'_sequence.npz'),allow_pickle=False))
 f=pd.read_csv(SHARED/(site+'_first.csv.gz'),dtype={'case_id':str,'patient_id':str})
 d['first']=f[['age','male']+FEATURES].to_numpy(float)
 return d

class Preprocess:
 def fit(self,d,ix):
  x=d['values'][ix].copy();self.lo=np.nanpercentile(x,[1],axis=(0,1))[0];self.hi=np.nanpercentile(x,[99],axis=(0,1))[0]
  z=self.raw(x);self.mean=np.nanmean(z,axis=(0,1));self.scale=np.nanstd(z,axis=(0,1));self.scale[self.scale<1e-6]=1
  demo=d['demo'][ix].copy();self.dmed=np.nanmedian(demo,axis=0);demo=np.where(np.isfinite(demo),demo,self.dmed);self.dmean=demo.mean(0);self.dscale=demo.std(0);self.dscale[self.dscale<1e-6]=1
  f=d['first'][ix,2:].copy();self.fmed=np.nanmedian(f,axis=0)
  z=self.scale_x(f);self.fmean=np.nanmean(z,axis=0);self.fscale=np.nanstd(z,axis=0);self.fscale[self.fscale<1e-6]=1
  return self
 def raw(self,x):
  x=np.clip(x,self.lo,self.hi).copy()
  for j in [0,2,3,6]:x[...,j]=np.log1p(np.maximum(x[...,j],0))
  return x
 def scale_x(self,x):return (self.raw(x)-self.mean)/self.scale
 def transform(self,d):
  x=self.scale_x(d['values']);mask=d['mask'].astype('float32');x=np.nan_to_num(x,nan=0.).astype('float32')
  demo=(np.where(np.isfinite(d['demo']),d['demo'],self.dmed)-self.dmean)/self.dscale
  first=(self.scale_x(np.where(np.isfinite(d['first'][:,2:]),d['first'][:,2:],self.fmed))-self.fmean)/self.fscale
  return {'x':torch.tensor(x),'m':torch.tensor(mask),'delta':torch.tensor(d['delta'].astype('float32')),'demo':torch.tensor(demo.astype('float32')),'static':torch.tensor(np.c_[demo,first].astype('float32')),'y':torch.tensor(d['y'].astype('float32'))}

class GRUD(nn.Module):
 def __init__(self,h=16,dropout=.1,mode='grud'):
  super().__init__();self.mode=mode;self.h=h
  self.wx=nn.Parameter(torch.ones(7)*.1);self.bx=nn.Parameter(torch.zeros(7));self.dh=nn.Linear(7,h)
  self.gate=nn.Linear(7+h+(0 if mode=='no_mask' else 7),2*h)
  self.cand=nn.Linear(7+h+(0 if mode=='no_mask' else 7),h)
  self.head=nn.Sequential(nn.Dropout(dropout),nn.Linear(h+2,1));self.decoder=nn.Linear(h,7)
 def forward(self,x,m,delta,demo,reconstruction=False):
  batch=x.shape[0];h=x.new_zeros(batch,self.h);last=x.new_zeros(batch,7);states=[]
  for t in range(x.shape[1]):
   mt=m[:,t];dt=delta[:,t]
   if self.mode=='no_decay':gx=torch.ones_like(mt);gh=torch.ones_like(h)
   else:gx=torch.exp(-torch.relu(dt*self.wx+self.bx));gh=torch.exp(-torch.relu(self.dh(dt)))
   xx=mt*x[:,t]+(1-mt)*gx*last;hh=h*gh
   parts=[xx,hh]+([] if self.mode=='no_mask' else [mt]);r,z=torch.sigmoid(self.gate(torch.cat(parts,1))).chunk(2,1)
   c=torch.tanh(self.cand(torch.cat([xx,r*hh]+([] if self.mode=='no_mask' else [mt]),1)))
   h=(1-z)*hh+z*c;last=mt*x[:,t]+(1-mt)*last;states.append(h)
  if reconstruction:return self.decoder(torch.stack(states,1))
  return self.head(torch.cat([h,demo],1)).squeeze(1)

def metrics(y,p,cal=True):
 y=np.asarray(y);p=np.asarray(p);b=float(np.mean((y-p)**2));n=len(y);e=int(y.sum());d={'n':n,'events':e,'AUROC':float(roc_auc_score(y,p)) if 0<e<n else None,'AUPRC':float(average_precision_score(y,p)) if e else None,'Brier':b,'mean_risk':float(p.mean()),'event_fraction':float(y.mean())}
 if cal and 0<e<n:
  lp=logit(np.clip(p,1e-6,1-1e-6));cil=brentq(lambda a:np.sum(expit(lp+a))-e,-40,40);lr=LogisticRegression(penalty=None,max_iter=2000).fit(lp[:,None],y)
  d.update(calibration_in_the_large=float(cil),calibration_intercept=float(lr.intercept_[0]),calibration_slope=float(lr.coef_[0,0]),observed_expected=float(e/p.sum()))
 return d

