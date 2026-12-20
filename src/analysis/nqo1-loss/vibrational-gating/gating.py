from pathlib import Path
import numpy as np, json,csv,re,subprocess,os
import reweight as rw
T=310.15; K=627.509474; A=.529177210903; AU=5140.48714
systems={'CGA':('cga/reactant_freq.hess','cga/dft_saddle_final_freq.hess',(21,38,51),6.77,15.7,0),
         'SQA':('sqa/r2_re_freq.hess','sqa/r2_ts_freq.hess',(9,18,19),3.17,11.50,-2)}
def grad_dist(x,i,j):
 u=x[i]-x[j];u/=np.linalg.norm(u);g=np.zeros_like(x);g[i]=u;g[j]=-u;return g.ravel()
def modes(m,x,H):
 rr=x-np.average(x,axis=0,weights=m); r=np.sqrt(m[:,None]); u=np.eye(3)
 tr=[np.tile(v,(len(m),1))*r for v in u]; rot=[np.cross(v,rr)*r for v in u]
 Q=np.linalg.svd(np.stack(tr+rot).reshape(6,-1).T,full_matrices=True)[0][:,6:]
 a=np.repeat(1/np.sqrt(m),3); F=Q.T@(H*a[:,None]*a[None,:])@Q
 w,V=np.linalg.eigh(F); return w,(a[:,None]*(Q@V))
def calc(j,idx,D=False,station='min'):
 x=j['xyz'];m=j['masses'].copy();do,h,ac=idx
 if D:m[h]=2.01410177812
 fn,v=modes(m,x,j['h']); nus=np.sign(fn)*np.sqrt(abs(fn))*AU
 assert sum(nus<-25)==(station=='ts')
 # Absolute cutoff for signed curvature diagnosis; separate thermal cutoffs below.
 sel=abs(nus)>=15; G=np.column_stack([grad_dist(x,do,ac),grad_dist(x,do,h)-grad_dist(x,ac,h)])
 g=v.T@G
 C=g[sel].T@(g[sel]/fn[sel,None]); J=np.linalg.inv(C)
 r=np.linalg.norm(x[do]-x[ac])*A
 th={}
 if station=='min':
  for f in (15,25,50):
   keep=nus>=f; u=np.zeros(len(fn));u[keep]=3.166811563e-6*T/fn[keep]
   y=nus[keep]/(.69503476*T)/2; uq=u.copy();uq[keep]*=y/np.tanh(y)
   vc=g[:,0]**2*u;vq=g[:,0]**2*uq
   th[f]={'classical_A':float(np.sqrt(vc.sum())*A),'quantum_A':float(np.sqrt(vq.sum())*A),
          'dominant':[(float(nus[k]),float(vc[k]/vc.sum())) for k in np.argsort(vc)[-4:][::-1]]}
 qk=J[1,1]*K/A**2
 return {'R_A':float(r),'nu_imag_cm-1':float(nus[0]) if station=='ts' else None,
  'thermal':th,'R_k_kcal_A2':float(K/A**2/C[0,0]),
  'q_k_at_fixed_R_kcal_A2':float(qk),
  'q_width_A_1kcal_below_top':float(2*np.sqrt(2/-qk)) if qk<0 else None}
def dft_frames(name):
 z=Path('cga/dft_irc_'+name+'_IRC_'+{'forward':'F','backward':'B'}[name]+'_trj.xyz').read_text().splitlines()
 out=[];i=0
 while i<len(z):
  if not z[i].strip():i+=1;continue
  n=int(z[i]);e=float(z[i+1].split()[-1]);x=np.array([list(map(float,l.split()[1:4])) for l in z[i+2:i+n+2]])
  out.append((e,x));i+=n+2
 return out
def irc_widths(frames,idx,top,masses):
 D,H,L=idx
 xs=np.array([q[1] for q in frames]); E=(np.array([q[0] for q in frames])-top)*K
 q=np.linalg.norm(xs[:,D]-xs[:,H],axis=1)-np.linalg.norm(xs[:,L]-xs[:,H],axis=1)
 R=np.linalg.norm(xs[:,D]-xs[:,L],axis=1); ist=int(np.argmax(E))
 def find(side,d):
  ids=list(range(ist,len(E))) if side else list(range(ist,-1,-1))
  for i,j in zip(ids,ids[1:]):
   if E[i]>=-d>=E[j]:
    f=(-d-E[i])/(E[j]-E[i]);return (i+f*(j-i),q[i]+f*(q[j]-q[i]))
 def action(f0,f1,depth,iso):
  m=masses.copy()
  if iso:m[H]=2.01410177812
  # Use saved Cartesian IRC path; remove framewise center-of-mass drift.
  U=xs-np.average(xs,axis=1,weights=m)[:,None,:]
  s=np.r_[0,np.cumsum(np.sqrt(((np.diff(U,axis=0)**2)*m[None,:,None]).sum(axis=(1,2)))/A)]
  ss=np.linspace(np.interp(f0,np.arange(len(s)),s),np.interp(f1,np.arange(len(s)),s),1001)
  vv=np.interp(ss,s,E)/K+depth/K
  return float(2*np.sum(np.diff(ss)*.5*(np.sqrt(2*1822.888486*np.clip(vv,0,None))[1:]+np.sqrt(2*1822.888486*np.clip(vv,0,None))[:-1])))
 out=[]
 for dd in [.5,1.,2.,4.]:
  a=find(False,dd);b=find(True,dd)
  if a and b:out.append([dd,abs(b[1]-a[1]),action(a[0],b[0],dd,False),action(a[0],b[0],dd,True)])
 return out,np.c_[q,R,E]
def xtb(x,j,charge,key):
 p=Path('xtb')/key;p.mkdir(parents=True,exist_ok=True)
 n=len(x)
 (p/'calc.xyz').write_text(f'{n}\n{key}\n'+'\n'.join(f'{a} {b[0]:.9f} {b[1]:.9f} {b[2]:.9f}' for a,b in zip(j['labels'],x))+'\n')
 with (p/'out.txt').open('w') as f:
  v=subprocess.run(['xtb','calc.xyz','--sp','--gfn','2','--alpb','water','--chrg',str(charge),'--uhf','1','--parallel','1'],cwd=p,stdout=f,stderr=subprocess.STDOUT,timeout=14)
 s=(p/'out.txt').read_text();a=re.findall(r'TOTAL ENERGY\s+(-?\d+\.\d+)\s+Eh',s)
 if not a or v.returncode:raise ValueError(key)
 return float(a[-1])
def main():
 Path('results').mkdir(exist_ok=True); combined={};xt=[]
 for tag,(re_,ts_,ids,low,hy,q) in systems.items():
  j=rw.load(re_);k=rw.load(ts_); assert [j["labels"][i] for i in ids]==["O","H","O"]==[k["labels"][i] for i in ids]; rr=calc(j,ids); rd=calc(j,ids,True); t=calc(k,ids,False,"ts"); td=calc(k,ids,True,"ts")
  z={'reactant_H':rr,'reactant_D':rd,'saddle_H':t,'saddle_D':td,'archived_electronic_barrier_semilocal':low,'archived_fixed_geometry_hybrid':hy,'isotope_crossover_T_K':[abs(t['nu_imag_cm-1'])/(2*np.pi*.69503476),abs(td['nu_imag_cm-1'])/(2*np.pi*.69503476)],'hashes':[j['sha256'],k['sha256']]}
  # Local quadratic response at constrained R. A diagonal change is not a new optimized DFT scan.
  r0=rr['R_A']; st=t['R_A']; kr=rr['R_k_kcal_A2'];kt=t['R_k_kcal_A2']
  if min(kr,kt)>0 and t['q_k_at_fixed_R_kcal_A2']<0:
   kBT=3.166811563e-6*T*K
   R=np.linspace(min(st,r0)-.35,max(st,r0)+.35,1201)
   B=lambda x:low+.5*(kt*(x-st)**2-kr*(x-r0)**2)
   out=[]
   for ds in np.arange(-.20,.201,.025):
    R1=r0+float(ds);out.append([R1,float(ds),B(R1),hy+(B(R1)-low),float(.5*kr*ds*ds)])
   np.savetxt(f'results/{tag}_quadratic_distance.csv',out,delimiter=',',header='R_A,offset_reactant_A,conditional_semilocal_electronic_kcal,hybrid_height_offset_only_kcal,reactant_distortion_kcal',comments='')
   z['conditional_change_R_minus_0p1_kcal']=float(B(r0-.1)-B(r0))
   z['classical_flux_tail']={}
   # Only evaluate where both quadratic expansions stay within a shared radius.
   for win in (.125,.175,.225):
    keep=(abs(R-r0)<=win)&(abs(R-st)<=win)
    S=R[keep];zs={}
    if len(S)>3:
     for s in [rr['thermal'][25]['classical_A'],rr['thermal'][25]['quantum_A'],rd['thermal'][25]['quantum_A']]:
      ph=np.exp(-.5*((S-r0)/s)**2);fl=ph*np.exp(-(B(S)-np.min(B(S)))/kBT); tail=S<r0-2*s
      zt=float(fl[tail].sum()/fl.sum())
      zs[str(s)]={'R_minmax_A':[float(S[0]),float(S[-1])],'fraction_from_below_2sigma_in_window':zt,'pop_fraction_in_window':float(ph[tail].sum()/ph.sum()),'weighted_R_A':float(np.average(S,weights=fl))}
     z['classical_flux_tail'][win]=zs
  if tag=='CGA':
   fr=sorted(dft_frames('forward')+dft_frames('backward')+[(-1813.417538726829,k['xyz']*A)],key=lambda z:np.linalg.norm(z[1][ids[0]]-z[1][ids[1]])-np.linalg.norm(z[1][ids[2]]-z[1][ids[1]]))
   z['irc_width_action'], table=irc_widths(fr,ids,-1813.417538726829,k['masses'])
   np.savetxt('results/CGA_irc.csv',table,delimiter=',',header='q_A,R_A,V_relative_to_TS_kcal',comments='')
  for kk,jj in [('re',j),('ts',k)]:
   try: xt.append([tag,kk,xtb(jj['xyz']*A,jj,q,tag+'_'+kk)])
   except Exception as ex: xt.append([tag,kk,str(ex)])
  combined[tag]=z
 combined['xtb_single_point_energies_Eh']=xt
 Path('results/results.json').write_text(json.dumps(combined,indent=2)+'\n')
 print(json.dumps(combined,indent=2))
if __name__=='__main__':main()

