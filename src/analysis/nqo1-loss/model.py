"""Mass-conserving, linear pulse model. Rates illustrative, time dimensionless."""
from dataclasses import dataclass,replace,asdict
import argparse,json,csv,pathlib
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
NAMES=['DOQ','LEUCO','AC','RAD','DOQ_SINK','GST_CONJ','OTHER_AC_SINK','LEUCO_EXIT','RAD_EXIT','DOQ_GST_CONJ']
Q,L,A,R,D,G,P,B,X,Y=range(10)
@dataclass(frozen=True)
class Rates:
    cycl:float=1.; doq_other:float=.35; ox:float=.45; nqo1:float=.8
    one_e:float=.25; rad_back:float=.15; rad_exit:float=.18
    gstm2:float=.35; ac_other:float=.2; leuco_exit:float=.25
    gstm2_doq:float=.15; leuco_rad:float=0.
def edges(p):
    return [(Q,L,p.cycl),(Q,D,p.doq_other),(Q,Y,p.gstm2_doq),(L,A,p.ox),(L,R,p.leuco_rad),(A,L,p.nqo1),
            (A,R,p.one_e),(R,A,p.rad_back),(R,X,p.rad_exit),(A,G,p.gstm2),
            (A,P,p.ac_other),(L,B,p.leuco_exit)]
def matrix(p):
    M=np.zeros((10,10))
    for i,j,k in edges(p):
        if k<0 or not np.isfinite(k):raise ValueError('rates must be finite and nonnegative')
        M[i,i]-=k; M[j,i]+=k
    return M
def init(pulse):
    if pulse<0:raise ValueError('nonnegative pulse')
    x=np.zeros(10);x[Q]=pulse
    return x
def trajectory(p,t,pulse=1.):
    t=np.asarray(t,float);M=matrix(p);x=init(pulse)
    if len(t)==0 or np.any(t<0) or np.any(np.diff(t)<0):raise ValueError('ordered nonnegative times required')
    if t[-1]==0:return np.repeat(x[None,:],len(t),axis=0)
    return solve_ivp(lambda _,s:M@s,(0.,t[-1]),x,t_eval=t,rtol=2e-10,atol=2e-12,method='DOP853').y.T
def exposure(p,T,pulse=1.):
    """Exact finite-horizon integral using an augmented matrix exponential."""
    if T<0:raise ValueError('nonnegative horizon')
    M=matrix(p);F=np.zeros((14,14));F[:10,:10]=M;F[10:,:4]=np.eye(4)
    s=expm(F*T)@np.r_[init(pulse),np.zeros(4)]
    return s[:10],s[10:]
def analytic(p,pulse=1.):
    """Infinite horizon; require decaying transient subsystem."""
    m=matrix(p)[:4,:4]
    if max(np.linalg.eigvals(m).real)>=-1e-12:raise ValueError('transients must decay')
    auc=np.linalg.solve(-m,init(pulse)[:4])
    alpha=p.gstm2+p.ac_other+p.one_e*p.rad_exit/(p.rad_back+p.rad_exit)
    beta=p.rad_exit+p.rad_back
    u=pulse*p.cycl/(p.cycl+p.doq_other+p.gstm2_doq)
    delta=p.ox+p.leuco_rad*p.rad_back/beta; j=p.ox+p.leuco_rad+p.leuco_exit
    a=u*delta/(j*alpha+p.nqo1*(j-delta))
    fractions=np.array([p.doq_other*auc[Q],p.gstm2*auc[A],p.ac_other*auc[A],
                        p.leuco_exit*auc[L],p.rad_exit*auc[R],p.gstm2_doq*auc[Q]])
    return {'auc':auc,'absorption':fractions,'upstream_leuco':u,'Ac_AUC_formula':a}
def write_csv(path,header,rows):
    with open(path,'w',newline='') as f:
        w=csv.writer(f);w.writerow(header);w.writerows(rows)
def export(d):
    d=pathlib.Path(d);d.mkdir(exist_ok=True)
    baseline=Rates(); residual=[0.,.01,.05,.1,.25,.5,1.]
    sinks=[0.,.02,.05,.1,.25,.5,1.]
    gs=[.0875,.175,.35,.7,1.4]
    runs=[]; alternatives=[]
    for le in sinks:
        for g in gs:
            wt=replace(baseline,leuco_exit=le,gstm2=g)
            wr=analytic(wt);wf,wi=exposure(wt,12.)
            for f in residual:
                p=replace(wt,nqo1=baseline.nqo1*f);v=analytic(p);end,finite=exposure(p,12.)
                runs.append([le,g,f,*v['auc'],*v['absorption'],v['upstream_leuco'],v['auc'][A]/wr['auc'][A],v['auc'][R]/wr['auc'][R],finite[A],finite[R],finite[A]/wi[A],finite[R]/wi[R],end[A],end[R]])
    write_csv(d/'sweep.csv',['leuco_exit','gstm2','nqo1_fraction',*['auc_'+x for x in NAMES[:4]],*['terminal_'+x for x in NAMES[4:]],'upstream_leuco','ac_ratio_to_matched_wt','rad_ratio_to_matched_wt','ac_auc_t12','rad_auc_t12','ac_ratio_t12','rad_ratio_t12','ac_at_t12','rad_at_t12'],runs)
    for le in np.linspace(0,0.6,31):
        for lr in np.linspace(0,0.6,31):
            wt=replace(baseline,leuco_exit=float(le),leuco_rad=float(lr))
            low=replace(wt,nqo1=.04)
            wv,lv=analytic(wt),analytic(low)
            alternatives.append([le,lr,lv['auc'][A]/wv['auc'][A],lv['auc'][R]/wv['auc'][R],
                lv['absorption'][4]-wv['absorption'][4]])
    write_csv(d/'radical_route_sweep.csv',['leuco_exit','leuco_radical','ac_ratio','rad_ratio','rad_terminal_fraction_change'],alternatives)
    variants={'WT':baseline,'Near-null scenario (5%)':replace(baseline,nqo1=.04),
              'Null scenario':replace(baseline,nqo1=0.),'Near-null + 2× GSTM2 scenario':replace(baseline,nqo1=.04,gstm2=.7),
              'WT, no leuco exit':replace(baseline,leuco_exit=0.),
              'Near-null, no leuco exit':replace(baseline,nqo1=.04,leuco_exit=0.),
              'WT, additional leuco-to-radical route':replace(baseline,leuco_rad=.25),
              'Near-null, additional leuco-to-radical route':replace(baseline,leuco_rad=.25,nqo1=.04),
              'Near-null + 2× upstream GSTM2 scenario':replace(baseline,nqo1=.04,gstm2_doq=.3)}
    t=np.linspace(0,36,361);rows=[];summary={}
    for n,p in variants.items():
        y=trajectory(p,t); rows.extend([[n,float(x),*z] for x,z in zip(t,y)])
        v=analytic(p);e,fi=exposure(p,12.)
        summary[n]={'rates':asdict(p),'upstream_leuco':v['upstream_leuco'],'auc':dict(zip(NAMES[:4],v['auc'].tolist())),
                    'terminal':dict(zip(NAMES[4:],v['absorption'].tolist())),
                    'ac_peak_sampled':float(y[:,A].max()),'rad_peak_sampled':float(y[:,R].max()),
                    'ac_auc_t12':float(fi[A]),'rad_auc_t12':float(fi[R])}
    write_csv(d/'trajectories.csv',['scenario','time',*NAMES],rows)
    (d/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    write_csv(d/'assumptions.csv',['parameter','value','units','status'],
              [[k,v,'per arbitrary time unit','illustrative, not fitted'] for k,v in asdict(baseline).items()])
    print(json.dumps(summary,indent=2))
if __name__=='__main__':
    pa=argparse.ArgumentParser();pa.add_argument('--out',default='results');export(pa.parse_args().out)

