"""Prospective, synthetic measurement design; no biological fits."""
from dataclasses import replace
from pathlib import Path
import csv,json, os
import numpy as np
from scipy.optimize import least_squares
from scipy.linalg import expm
from model import Rates,matrix,edges,Q,L,A,R,G,Y

families={'storage':(), 'exit':('leuco_exit',), 'two_routes':('leuco_exit','leuco_rad')}
common=('ox','gstm2','gstm2_doq','one_e')
panels={'aminochrome_only':(A,), 'aminochrome_plus_leuco':(A,L), 'core_plus_radical':(A,L,R),'core_plus_both_GST_products':(A,L,R,G,Y)}
times=np.array([.5,1.,2.,4.,8.,12.]); nqo=(.8,.04)
base=Rates()
noise_scale=float(os.environ.get("DESIGN_NOISE","1"))
sigma_floor=.004
def write(p,rows):
 with open(p,'w',newline='') as f:
  w=csv.DictWriter(f,list(rows[0]));w.writeheader();w.writerows(rows)
def curve(p,src,t=times):
 M=matrix(p)
 S=M[:4,:4]; x=np.eye(4)[:,src]
 eig,vec=np.linalg.eig(S)
 try:
  if np.linalg.cond(vec)>1e7:raise ArithmeticError()
  vecx=np.linalg.solve(vec,x)
  y=(np.exp(t[:,None]*eig[None,:])*vecx)@vec.T
  if np.max(abs(y.imag))>1e-8:raise ArithmeticError()
  y=y.real
 except (ArithmeticError,np.linalg.LinAlgError):
  y=np.array([expm(S*s)@x for s in t])
 arc=np.linalg.solve(S,(y-x).T).T
 return np.c_[y,arc@M[4:,:4].T]
def dataset(p,src,t=times):
 return np.stack([curve(replace(p,nqo1=n),src,t) for n in nqo])
def truth(f,rng):
 p=replace(base,leuco_exit=0. if f=='storage' else .25,leuco_rad=.25 if f=='two_routes' else 0.)
 selected=common+families[f]
 return replace(p,**{k:getattr(p,k)*float(np.exp(rng.normal(0,.14))) for k in selected})
def observe(y):
 return noise_scale*(sigma_floor+.05*np.clip(y,0,None))
def fit(f,col,yy,s):
 keys=common+families[f]
 b=replace(base,leuco_exit=0.,leuco_rad=0.)
 n=np.asarray([getattr(base,k) if getattr(base,k)>0 else .2 for k in keys]);n0=np.log(n)
 def obj(z):
  p=replace(b,**dict(zip(keys,np.exp(z))))
  v=dataset(p,Q)[:,:,col]
  return ((v-yy[:,:,col])/s[:,:,col]).ravel()
 cand=[least_squares(obj,n0+d,bounds=(np.log(.008),np.log(2.0)),max_nfev=130,ftol=4e-7,xtol=4e-7) for d in [-.32,.34]]
 out=min(cand,key=lambda v:v.cost)
 p=replace(b,**dict(zip(keys,np.exp(out.x))))
 return p,float(2*out.cost+len(keys)*np.log(out.fun.size)),int(out.success)
def main():
 out=Path(os.environ.get('DESIGN_OUT','results'));out.mkdir(exist_ok=True)
 rng=np.random.default_rng(187215)
 # Regression: analytical transient propagation and sink integrals vs full expm.
 for src in (Q,A):
  p=replace(base,leuco_rad=.24); x=np.eye(10)[:,src]
  np.testing.assert_allclose(curve(p,src),[expm(matrix(p)*t)@x for t in times],atol=2e-12)
 rows=[]
 reps=int(os.environ.get("DESIGN_REPS","16"))
 for f in families:
  for rep in range(reps):
   true=truth(f,rng);train=dataset(true,Q);held=dataset(true,A)
   st=observe(train); obs=train+rng.normal(size=train.shape)*st
   # Holdout uses independent directly challenged trajectories; the score uses
   # latent simulator truth over the same five readouts for every training panel.
   yh=held[:,:,(A,L,R,G,Y)]
   for label,col in panels.items():
    allfit={name:fit(name,col,obs,st) for name in families}
    ranked=sorted(allfit,key=lambda k:allfit[k][1]); chosen=ranked[0];p,bic,ok=allfit[chosen]
    pred=dataset(p,A)[:,:,(A,L,R,G,Y)]
    err=np.sqrt(np.mean((pred-yh)**2));scaled=np.sqrt(np.mean(((pred-yh)/observe(yh))**2))
    rows.append(dict(truth=f,rep=rep,panel=label,selected=chosen,converged=ok,correct=int(chosen==f),
         delta_BIC=allfit[ranked[1]][1]-bic, holdout_rmse=float(err), holdout_noise_scaled_rmse=float(scaled),
         radical_holdout_rmse=float(np.sqrt(np.mean((pred[:,:,2]-yh[:,:,2])**2))),
         true_early_gst=true.gstm2_doq,fit_early_gst=p.gstm2_doq,
         true_late_gst=true.gstm2,fit_late_gst=p.gstm2))
 write(out/'design_trials.csv',rows)
 report={}
 for label in panels:
  r=[x for x in rows if x['panel']==label]
  report[label]=dict(trials=len(r),correct=sum(x['correct'] for x in r),converged=sum(x['converged'] for x in r),
    median_holdout_rmse=float(np.median([x['holdout_rmse'] for x in r])),
    median_holdout_radical_rmse=float(np.median([x['radical_holdout_rmse'] for x in r])),
    correct_by_truth={f:sum(x['correct'] for x in r if x['truth']==f) for f in families},
    median_early_gst_abs_error=float(np.median([abs(x['fit_early_gst']-x['true_early_gst']) for x in r])),
    median_late_gst_abs_error=float(np.median([abs(x['fit_late_gst']-x['true_late_gst']) for x in r])))
 (out/'design_summary.json').write_text(json.dumps(report,indent=2)+'\n')
 assert len(rows)==reps*len(families)*len(panels) and all(np.isfinite(x['holdout_rmse']) for x in rows)
 print(json.dumps(report,indent=2))
if __name__=='__main__':main()

