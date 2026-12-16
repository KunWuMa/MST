"""Research quality gates fixed before analysis; clinical safety is not established."""
import numpy as np

def apply_quality_gate(probabilities,K,minimum_K=6):
 if minimum_K not in [4,6]:raise ValueError('Only the fixed K>=4 and K>=6 research policies are supported')
 p=np.asarray(probabilities,float);K=np.asarray(K)
 if p.shape[0]!=len(K) or K.ndim!=1:raise ValueError('Patient dimensions differ')
 if not np.all(np.isfinite(K)&(K>=0)&(K<=7)&(K==np.floor(K))):raise ValueError('K must be a known integer0..7')
 retained=K>=minimum_K;out=p.copy();out[~retained]=np.nan
 status=np.where(K<4,'abstain_insufficient',np.where(K<6,'low_completeness','primary_coverage'))
 status=np.where((K>=4)&~retained,'abstain_outside_primary',status)
 return {'risk':out,'retained':retained,'status':status}
