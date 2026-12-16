import os
os.environ['OMP_NUM_THREADS']='2'
os.environ['MKL_NUM_THREADS']='2'
import sys,json,pickle,copy,time,hashlib
from pathlib import Path
import numpy as np,pandas as pd,torch,joblib
from scipy.special import logit,expit
from sklearn.linear_model import LogisticRegression
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import log_loss,roc_auc_score,average_precision_score
from xgboost import XGBClassifier
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/'work'
H=ROOT/'models';P=H/'private';RESULT=H/'results'
for folder in (P,RESULT):folder.mkdir(exist_ok=True,parents=True)
import run_stability as old
import run_adaptation as a
import train_deep as td
from finish_stability import load_bundle
from risk_components import make_model
F=td.FEATURES;SEEDS=old.SEEDS
CONTEXTS=[f'repeat{r}_fold{f}' for r in range(2) for f in range(3)]+['final']
SIMPLE=['Summary_LR','Summary_XGB','Mask_LR','AgeSex_LR']
ABLATIONS=['CleanClean','SparseOnly','StructuredAug']
BASE=['Spline','Plain','Aug']
DERIVED=['FixedFusion','AdaptiveFusion','HardSwitch','Shrink25','Shrink50','Shrink75','SourceConstant']
MODELS=BASE+SIMPLE+ABLATIONS+DERIVED

def save(p,obj):
 def conv(x):
  if isinstance(x,np.ndarray):return x.tolist()
  if isinstance(x,np.generic):return x.item()
  if isinstance(x,Path):return str(x)
  raise TypeError(str(type(x)))
 Path(p).write_text(json.dumps(obj,ensure_ascii=False,indent=2,default=conv,allow_nan=False),encoding='utf8')
def subset(d,ix):return {k:v[ix] for k,v in d.items()}
def frame(d):return pd.DataFrame(d['first'],columns=['age','male']+F)
def availability(d):
 n=d['mask'].sum(1);k=(n>0).sum(1);return np.divide(np.maximum(n-1,0).sum(1),2*k,out=np.zeros(len(k),float),where=k>0)
def features(d,kind):
 if kind=='AgeSex_LR':return d['demo'].astype(float)
 if kind=='Mask_LR':return np.c_[d['demo'],d['mask'].reshape(len(d['y']),-1)]
 v=d['values'];m=d['mask'].astype(bool);n=m.sum(1);first=np.take_along_axis(v,m.argmax(1)[:,None,:],axis=1)[:,0];last=np.take_along_axis(v,(2-m[:,::-1].argmax(1))[:,None,:],axis=1)[:,0];first[n==0]=np.nan;last[n==0]=np.nan;delta=np.where(n>=2,last-first,np.nan)
 return np.c_[d['demo'],first,last,delta,n]
def simple_model(kind,cfg):
 if kind=='Summary_XGB':return XGBClassifier(n_estimators=150,learning_rate=.04,max_depth=cfg['depth'],min_child_weight=20,reg_lambda=cfg['reg'],reg_alpha=.1,subsample=1,colsample_bytree=1,tree_method='hist',n_jobs=2,random_state=20261111,objective='binary:logistic',eval_metric='logloss')
 return make_pipeline(SimpleImputer(strategy='median',add_indicator=True,keep_empty_features=True),StandardScaler(),LogisticRegression(C=cfg['C'],max_iter=3000,random_state=20261111))
def calfit(y,p):return old.calfit(y,p)
def cpred(cal,p):return old.calpredict(cal,p)
def pack(pre,d):return old.packet(pre,d)
def predict_net(net,pre,d):return a.predict(net,pack(pre,d))[0]
def load_data(site):return td.load(site)
def raw_read(site):
 raw=pd.read_pickle(P/f'{site}_raw.pkl');raw.value=raw.l.value.to_numpy(float);return raw

class Raw:
 def __init__(self,cohort,lab,exact=False):
  self.c=cohort.reset_index(drop=True);self.n=len(cohort);self.exact=exact
  l=lab.loc[lab.feature.isin(F),['case_id','feature','sample_time','available','value']].merge(self.c[['case_id','admit','landmark']],on='case_id');l=l[l.available.notna()&(l.sample_time>=l.admit)&(l.sample_time<l.landmark)&(l.available<l.landmark)&np.isfinite(l.value)];l=l[(l.value>0)|(l.feature.isin(['wbc','platelets'])&l.value.eq(0))]
  # Availability can differ across exact duplicate specimens; retain raw rows until each scenario filtering.
  self.l=l.sort_values(['case_id','feature','sample_time','available']).reset_index(drop=True)
  pos={c:i for i,c in enumerate(self.c.case_id)};self.i=self.l.case_id.map(pos).to_numpy(int);self.j=self.l.feature.map(dict(zip(F,range(7)))).to_numpy(int)
  self.time=self.l.sample_time.astype('int64').to_numpy();self.av=self.l.available.astype('int64').to_numpy();self.value=self.l.value.to_numpy(np.float32);self.start=(self.c.admit if exact else self.c.admit.dt.normalize()).astype('int64').to_numpy();self.lm=self.c.landmark.astype('int64').to_numpy();self.day_ns=86400*10**9
  self.key=self.i*7+self.j;first=np.full(self.n*7,np.iinfo(np.int64).max);np.minimum.at(first,self.key,self.time);self.first=self.time==first[self.key]
  # Collapse exact specimen duplicates before sorting; primary cache has all available duplicates median.
  self.keys=self.l[['case_id','feature','sample_time']].drop_duplicates().sort_values(['case_id','feature','sample_time']).reset_index(drop=True)
  self.rowkey=pd.MultiIndex.from_frame(self.keys).get_indexer(pd.MultiIndex.from_frame(self.l[['case_id','feature','sample_time']]))
  self.ki=self.keys.case_id.map(pos).to_numpy(int);self.kj=self.keys.feature.map(dict(zip(F,range(7)))).to_numpy(int);self.kt=self.keys.sample_time.astype('int64').to_numpy();self.kfirst=~self.keys.duplicated(['case_id','feature']).to_numpy();self.groups={}
  for mech in ['random_timestamp','day','panel_day']:
   g=pd.DataFrame({'i':self.ki,'day':self.kt//self.day_ns});cols=['i','day']
   if mech=='panel_day':g['panel']=np.isin(self.kj,[1,2,3]).astype(int);cols+=['panel']
   if mech=='random_timestamp':codes=np.arange(len(self.keys))
   else:codes=g.groupby(cols,sort=True).ngroup().to_numpy()
   self.groups[mech]=codes
 def data(self,keep=None,available=None):
  av=self.av if available is None else available
  keep=np.ones(len(self.l),bool) if keep is None else keep.copy();keep&=av<self.lm[self.i]
  node=(av-self.start[self.i])//self.day_ns;keep&=(node>=0)&(node<3)&(self.time<self.start[self.i]+(node+1)*self.day_ns)
  rows=np.flatnonzero(keep)
  # Median exact duplicates after availability filtering, then latest specimen in each reporting interval.
  z=pd.DataFrame({'i':self.i[rows],'j':self.j[rows],'t':self.time[rows],'node':node[rows],'v':self.value[rows]})
  z=z.groupby(['i','j','t','node'],sort=False,as_index=False).v.median().sort_values('t').drop_duplicates(['i','j','node'],keep='last')
  v=np.full((self.n,3,7),np.nan,np.float32);v[z.i.to_numpy(),z.node.to_numpy(),z.j.to_numpy()]=z.v.to_numpy()
  m=np.isfinite(v).astype(np.float32);delta=np.ones_like(v)
  for t in range(1,3):delta[:,t]=1+(1-m[:,t-1])*delta[:,t-1]
  # Snapshot uses earliest specimen available before landmark, independent of latest daily aggregation.
  zz=pd.DataFrame({'i':self.i[rows],'j':self.j[rows],'t':self.time[rows],'v':self.value[rows]}).groupby(['i','j','t'],sort=False,as_index=False).v.median().sort_values('t').drop_duplicates(['i','j'])
  fv=np.full((self.n,7),np.nan);fv[zz.i.to_numpy(),zz.j.to_numpy()]=zz.v.to_numpy()
  demo=self.c[['age','male']].to_numpy(np.float32)
  return {'values':v,'mask':m,'delta':delta,'demo':demo,'first':np.c_[demo,fv],'y':self.c.death.to_numpy(int),'case_id':self.c.case_id.to_numpy(str),'patient_id':self.c.patient_id.to_numpy(str)}
 def deletion(self,mechanism,q,rep,protect=True,available=None):
  codes=self.groups[mechanism];rng=np.random.default_rng(20261130+rep);gkeep=rng.random(int(codes.max()+1))>=q;keep=gkeep[codes]
  if protect:keep|=self.kfirst
  return self.data(keep[self.rowkey],available=available)

def base_predictions(bundle,d):
 pre,nets,cals,spline,splinecal=bundle;p=pack(pre,d);out={}
 for name,members in nets.items():out[name]=cpred(cals[name],np.mean([a.predict(net,p)[0] for net in members],0))
 out['Spline']=cpred(splinecal,spline.predict_proba(frame(d))[:,1]);return out

def derive(out,d,pi,threshold):
 R=availability(d);out=dict(out);out['FixedFusion']=.5*(out['Spline']+out['Aug']);out['AdaptiveFusion']=(1-R)*out['Spline']+R*out['Aug'];out['HardSwitch']=np.where(R>=threshold,out['Aug'],out['Spline'])
 for q in [.25,.5,.75]:out[f'Shrink{int(q*100)}']=(1-q)*out['Plain']+q*pi
 out['SourceConstant']=np.full(len(R),pi);return out

def reload(label):
 folder=P/label;models=joblib.load(folder/'simple.joblib');extra=joblib.load(folder/'extra.joblib');pre=pickle.load(open(ROOT/'base/private'/label/'preprocessing.pkl','rb'));nets={}
 for name in ABLATIONS:
  nets[name]=[]
  for seed in SEEDS:
   z=torch.load(folder/f'{name}_{seed}.pt',map_location='cpu',weights_only=False);net=a.make('A1_GRUD_control',z['configuration'],seed);net.load_state_dict(z['state_dict']);net.eval();nets[name].append(net)
 return load_bundle(label),models,extra,pre,nets

def all_predictions(b,d):
 base,models,extra,pre,nets=b;out=base_predictions(base,d)
 for name,z in models.items():out[name]=cpred(z['cal'],z['model'].predict_proba(features(d,name))[:,1])
 p=pack(pre,d)
 for name,members in nets.items():out[name]=cpred(extra['cals'][name],np.mean([a.predict(net,p)[0] for net in members],0))
 return derive(out,d,extra['pi'],extra['hard_threshold'])


def evaluation_deletion(raw,mechanism,q,rep,protect=True,available=None):
 # Match the original evaluation masks exactly for seeds 0,1,2; expand the same generator to 30 repeats.
 if mechanism=='random_timestamp':codes=np.arange(len(raw.keys));seedbase=20261111
 else:
  g=pd.DataFrame({'case_id':raw.keys.case_id,'sample_day':raw.keys.sample_time.dt.normalize()});cols=['case_id','sample_day']
  if mechanism=='panel_day':g['panel']=np.where(np.isin(raw.kj,[1,2,3]),'CBC','chemistry');cols+=['panel']
  codes=g.groupby(cols,sort=True).ngroup().to_numpy();seedbase=20261130
 keep=np.random.default_rng(seedbase+rep).random(int(codes.max()+1))>=q;keep=keep[codes]
 if protect:keep|=raw.kfirst
 return raw.data(keep[raw.rowkey],available=available)
