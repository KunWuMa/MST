from revision_common import *

def resample_weights(n,seed=20266201):
 rng=np.random.default_rng(seed);w=np.ones((B+1,n),np.int16)
 for i in range(1,B+1):w[i]=np.bincount(rng.integers(0,n,n),minlength=n)
 return w

def tie_order(site):
 case=c.load_data(site)['case_id'];h=[int(hashlib.sha256((str(x)+'|20266202').encode()).hexdigest()[:15],16) for x in case]
 return np.argsort(np.argsort(h))

def ranked_stats(y,p,w,tie,budgets=None,batch=256):
 order=np.lexsort((tie,-p));ys=y[order];ps=p[order];ends=np.r_[np.flatnonzero(np.diff(ps)),len(ps)-1];n=len(y);out=np.full((len(w),2+(len(budgets) if budgets else 0)),np.nan)
 for start in range(0,len(w),batch):
  ww=w[start:start+batch][:,order];tp=np.cumsum(ww*ys,axis=1,dtype=np.int32);cw=np.cumsum(ww,axis=1,dtype=np.int32);E=tp[:,-1];N=cw[:,-1];tp0=tp[:,ends];fp0=cw[:,ends]-tp0;prev_tp=np.c_[np.zeros(len(ww)),tp0[:,:-1]];prev_fp=np.c_[np.zeros(len(ww)),fp0[:,:-1]]
  with np.errstate(divide='ignore',invalid='ignore'):
   out[start:start+len(ww),0]=np.sum((tp0+prev_tp)*(fp0-prev_fp)/2,axis=1)/(E*(N-E))
   precision=np.divide(tp0,cw[:,ends],out=np.zeros_like(tp0,dtype=float),where=cw[:,ends]>0)
   out[start:start+len(ww),1]=np.sum((tp0-prev_tp)*precision,axis=1)/E
  if budgets:
   row=np.arange(len(ww))
   for j,k in enumerate(budgets):
    at=(cw>=k).argmax(1);before=np.maximum(at-1,0);prevw=np.where(at>0,cw[row,before],0);prevtp=np.where(at>0,tp[row,before],0);out[start:start+len(ww),2+j]=prevtp+ys[at]*(k-prevw)
 return out

def interval(z):
 z=np.asarray(z,float);v=z[1:];return {'estimate':float(z[0]),'low':float(np.nanquantile(v,.025)),'high':float(np.nanquantile(v,.975)),'bootstrap':int(np.isfinite(v).sum())}

def mean_stats(w,v):
 return w@np.asarray(v,float)/len(v)
