import os
os.environ['OMP_NUM_THREADS']='2';os.environ['MKL_NUM_THREADS']='2'
from pathlib import Path
import sys,json,hashlib,time
import numpy as np,pandas as pd,joblib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/'work'
H=ROOT/'evaluation';EXP=ROOT/'models';P=H/'private';R=H/'results'
for folder in (P,R,H/'qa'):folder.mkdir(exist_ok=True,parents=True)
import core as c
from evaluate import score,make_scenario
from train import seq_sparse
MODELS=['Spline','Summary_LR','Summary_XGB','Plain','Aug','FixedFusion','AdaptiveFusion','Summary_LR_Aug','Summary_XGB_Aug']
NEW=['Summary_LR_Aug','Summary_XGB_Aug'];SITES=['development','test','hospital'];B=2000
CONTEXTS=c.CONTEXTS

def save(p,obj):return c.save(p,obj)
def load(p):return json.loads(Path(p).read_text('utf8'))
def selected_scenarios():
 rows=load(c.P/'test_final_metadata.json')['scenarios']
 ix=[i for i,s in enumerate(rows) if s['kind']=='natural' or s['kind'] in ['day','panel_day'] or s['kind']=='latency']
 return ix,[rows[i] for i in ix]
SCIX,SC=selected_scenarios() if (c.P/'test_final_metadata.json').exists() else ([],[]);STRESS=[i for i,s in enumerate(SC) if s['kind'] in ['day','panel_day'] and s['q']==.75]
def split(label):return dict(np.load(ROOT/'base/private'/label/'split.npz'))
def frame_features(d,name):return c.features(d,name.replace('_Aug',''))
def predict_aug(models,d):return np.stack([c.cpred(models[m]['cal'],models[m]['model'].predict_proba(frame_features(d,m))[:,1]) for m in NEW],-1)
def load_site(site):
 y=c.load_data(site)['y'];n=len(y);rep=2 if site=='development' else 1
 arr=np.empty((rep,len(SC),n,len(MODELS)),np.float32)
 if site=='development':
  for label in CONTEXTS[:-1]:
   rr=int(label[6]);meta=load(c.P/f'development_{label}_metadata.json');ix=np.array(meta['index']);old=np.load(c.P/f'development_{label}_predictions.npy',mmap_mode='r');new=np.load(P/f'development_{label}_aug_predictions.npy',mmap_mode='r');arr[rr][:,ix,:7]=old[SCIX][:,:,[c.MODELS.index(m) for m in MODELS[:7]]];arr[rr][:,ix,7:]=new
 else:
  old=np.load(c.P/f'{site}_final_predictions.npy',mmap_mode='r');new=np.load(P/f'{site}_final_aug_predictions.npy',mmap_mode='r');arr[0,:,:,:7]=old[SCIX][:,:,[c.MODELS.index(m) for m in MODELS[:7]]];arr[0,:,:,7:]=new
 return arr,y

def ci_mean(v,seed=20266200):
 v=np.asarray(v,float);rng=np.random.default_rng(seed);dist=np.empty(B)
 for start in range(0,B,100):
  ix=rng.integers(0,len(v),(min(100,B-start),len(v)));dist[start:start+len(ix)]=v[ix].mean(1)
 return {'estimate':float(v.mean()),'low':float(np.quantile(dist,.025)),'high':float(np.quantile(dist,.975)),'bootstrap':B}
def selected_comparisons():return [('Aug','Plain'),('Summary_LR_Aug','Summary_LR'),('Summary_XGB_Aug','Summary_XGB'),('Summary_LR_Aug','Aug'),('Summary_XGB_Aug','Aug'),('Aug','Spline'),('AdaptiveFusion','Spline'),('AdaptiveFusion','FixedFusion')]
