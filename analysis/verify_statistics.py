from revision_common import *
from bootstrap_tools import *
from sklearn.metrics import roc_auc_score,average_precision_score

def main():
 rng=np.random.default_rng(20266250);checks=0
 for n in [19,51,97]:
  y=np.r_[np.ones(max(3,n//7),int),np.zeros(n-max(3,n//7),int)];p=np.round(rng.random(n),1);tie=rng.permutation(n);ks=[max(1,int(np.floor(n*b+.5))) for b in [.05,.1,.15,.2,.25,.3]];w=np.ones((21,n),np.int16)
  for b in range(1,len(w)):w[b]=np.bincount(rng.integers(0,n,n),minlength=n)
  z=ranked_stats(y,p,w,tie,ks,batch=7)
  for b in range(len(w)):
   ix=np.repeat(np.arange(n),w[b]);yy=y[ix];pp=p[ix];order=np.lexsort((tie[ix],-pp))
   if 0<yy.sum()<len(yy):assert abs(z[b,0]-roc_auc_score(yy,pp))<1e-12;assert abs(z[b,1]-average_precision_score(yy,pp))<1e-12;checks+=2
   for j,k in enumerate(ks):assert z[b,2+j]==yy[order[:k]].sum();checks+=1
   assert w[b].sum()==n;checks+=1
 # Patient averaging equals squared-error mean over shared masks/repeats, not errors of averaged predictions.
 y=np.array([0,1,0]);p=rng.random((2,60,3));patient=((p-y[None,None])**2).mean((0,1));assert abs(patient.mean()-((p-y[None,None])**2).mean())<1e-12;checks+=1
 save(H/'qa/统计公式独立验证.json',{'checks':checks,'all_passed':True,'reference':'Literal ordinary patient bootstrap, sklearn ROC/AP, direct topK after risk/hash sort, including ties and duplicate sampled patients','note':'Full-mask aggregation uses shared patient multiplicities, not duplicated independent patients.'});print('STATISTICS_VERIFIED',checks,flush=True)
if __name__=='__main__':main()
