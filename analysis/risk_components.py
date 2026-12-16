import os
os.environ['OMP_NUM_THREADS']='2'
os.environ['LOKY_MAX_CPU_COUNT']='2'
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator,TransformerMixin
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler,SplineTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier

from sklearn.preprocessing import RobustScaler
SKEW={'creatinine','wbc','platelets','glucose'}
def fit_prep(x,features,clip=True):
 imputer=SimpleImputer(strategy='median');a=imputer.fit_transform(x[features]);lo=np.quantile(a,.01,axis=0);hi=np.quantile(a,.99,axis=0)
 if clip:a=np.clip(a,lo,hi)
 idx=[i for i,f in enumerate(features) if f in SKEW];a[:,idx]=np.log1p(a[:,idx]);scaler=RobustScaler().fit(a)
 return {'features':features,'imputer':imputer,'lo':lo,'hi':hi,'clip':clip,'log_indices':idx,'scaler':scaler}
def transform(x,p):
 a=p['imputer'].transform(x[p['features']])
 clipped=((a<p['lo'])|(a>p['hi'])).mean()
 if p['clip']:a=np.clip(a,p['lo'],p['hi'])
 a[:,p['log_indices']]=np.log1p(a[:,p['log_indices']]);return p['scaler'].transform(a),float(clipped)
FEATURES=['creatinine','hemoglobin','wbc','platelets','sodium','potassium','glucose']
SIMPLE=['creatinine','hemoglobin','glucose']
SEED=20261111


class RiskEncoder(BaseEstimator,TransformerMixin):
 def fit(self,X,y=None):
  self.demographic_imputer_=SimpleImputer(strategy='median').fit(X[['age','male']])
  self.prep_=fit_prep(X,FEATURES)
  z,_=transform(X,self.prep_)
  self.spline_=SplineTransformer(n_knots=3,degree=2,knots='quantile',include_bias=False,extrapolation='constant').fit(z)
  self.scaler_=StandardScaler().fit(self._unscaled(X))
  return self
 def _unscaled(self,X):
  z,_=transform(X,self.prep_)
  return np.hstack([self.demographic_imputer_.transform(X[['age','male']]),self.spline_.transform(z)])
 def transform(self,X):return self.scaler_.transform(self._unscaled(X))

def make_model(name):
 assert name=='M2_seven_splines'
 return Pipeline([('encoder',RiskEncoder()),('classifier',LogisticRegression(C=1.,penalty='l2',max_iter=2000,random_state=SEED))])
