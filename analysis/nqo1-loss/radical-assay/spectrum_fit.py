"""Exploratory EPR mixture fit. It cannot chemically identify a radical."""
import argparse,json
import numpy as np
from scipy.optimize import nnls

def fit(field, y, T, target=0):
    x=np.asarray(field,float); y=np.asarray(y,float); T=np.asarray(T,float)
    if x.ndim!=1 or y.shape!=x.shape or T.ndim!=2 or T.shape[0]!=len(x) or T.shape[1]<2 or len(x)<32 or not 0<=target<T.shape[1]:
        raise ValueError("Need aligned field, signal, target and at least one distractor (32+ points).")
    if not all(np.isfinite(v).all() for v in (x,y,T)) or not np.all(np.diff(x)>0):
        raise ValueError("Field must be finite and strictly increasing; traces must be finite.")
    d=np.diff(x)
    if not np.allclose(d,d.mean(),rtol=.01,atol=1e-12):
        raise ValueError("Use a calibrated uniform field grid; no interpolation is done here.")
    q=(x-x.mean())/max(np.ptp(x),1e-15)
    B=np.column_stack((np.ones_like(q),q,q*q))
    Q=np.linalg.qr(B)[0]
    residualize=lambda z: z-Q@(Q.T@z)
    u=residualize(T); v=residualize(y)
    norms=np.linalg.norm(u,axis=0)
    if not np.all(norms>1e-10*np.maximum(1,np.linalg.norm(T,axis=0))):
        raise ValueError("A template is only polynomial baseline or zero.")
    U=u/norms
    alt=np.delete(U,target,axis=1)
    coef,r=nnls(U,v); _,rn=nnls(alt,v)
    nuisance=np.linalg.lstsq(alt,U[:,target],rcond=None)[0]
    unique=float(np.linalg.norm(U[:,target]-alt@nuisance))
    red=max(0., float(rn**2-r**2))
    vals=(coef/norms).tolist()
    if unique<1e-7:
        verdict="unresolved: target template is in interferent span"
        vals=None
    else:
        verdict="unvalidated fit; no identity or concentration call"
    return {'verdict':verdict,'target_unique_fraction_of_shape_norm':unique,
        'coefficients_in_input_template_units':vals,
        'residual_norm_full':float(r),'residual_norm_without_target':float(rn),
        'residual_sum_of_squares_improvement':red}

def read_csv(p, names):
    z=np.genfromtxt(p,delimiter=',',names=True)
    if z.dtype.names is None or not all(n in z.dtype.names for n in names):raise ValueError('missing required CSV header')
    return z
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('templates',help='CSV with field_mT,target and one or more named interferent columns')
    p.add_argument('sample',help='CSV with field_mT,signal, aligned and phase-matched to templates')
    a=p.parse_args();t=read_csv(a.templates,('field_mT','target'));s=read_csv(a.sample,('field_mT','signal'))
    keys=[k for k in t.dtype.names if k!='field_mT']
    if len(t)!=len(s) or not np.allclose(t['field_mT'],s['field_mT'],atol=1e-7,rtol=0):raise ValueError('field grid mismatch; no implicit alignment')
    out=fit(t['field_mT'],s['signal'],np.column_stack([t[k] for k in keys]),keys.index('target'))
    print(json.dumps(dict(templates=keys,**out),indent=2))

