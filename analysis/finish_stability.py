import run_stability as r,torch,pickle,joblib
P=r.P
def load_bundle(label='final'):
 folder=P/label
 with open(folder/'preprocessing.pkl','rb') as f:pre=pickle.load(f)
 z=joblib.load(folder/'sklearn_models.joblib');nets={}
 for variant,oldname in r.VARIANTS.items():
  nets[variant]=[]
  for seed in r.SEEDS:
   ckpt=torch.load(folder/f'{variant}_{seed}.pt',map_location='cpu',weights_only=False);net=r.a.make(oldname,ckpt['configuration'],seed);net.load_state_dict(ckpt['state_dict']);net.eval();nets[variant].append(net)
 return pre,nets,z['calibrators'],z['spline'],z['spline_calibrator']

