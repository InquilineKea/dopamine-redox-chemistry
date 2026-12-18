"""Bounded CGA fixed-frame PBE0 pilot; intentionally not a constrained saddle scan."""
import json,sys,time,os,hashlib
from pathlib import Path
import numpy as np
from pyscf import gto,dft,scf,lib
lib.num_threads(2)
R,target,branch=sys.argv[1:]; R=float(R); dq=float(target)
d=Path(__file__).resolve().parent
ref=d/'ROHF_zero.chk'
m0,old=scf.chkfile.load_scf(str(ref)); x0=m0.atom_coords()*0.529177210903
x=x0.copy();D,H,A=21,38,51
u=x[A]-x[D];R0=float(np.linalg.norm(u));u/=R0
x[:42]-=(R-R0)*u/2;x[42:]+=(R-R0)*u/2
x[H]=x0[H]+dq*u/2
assert abs(np.linalg.norm(x[A]-x[D])-R)<1e-8
mol=gto.M(atom=[(m0.atom_symbol(i),x[i]) for i in range(len(x))],charge=0,spin=1,basis='sto-3g',unit='Angstrom',verbose=4,max_memory=500)
assert m0.nao_nr()==mol.nao_nr()
S=mol.intor_symmetric('int1e_ovlp'); C=np.asarray(old['mo_coeff'])
G=C.T@S@C
w,V=np.linalg.eigh(G); assert min(w)>1e-7
C=C@(V@(V.T/np.sqrt(w)[:,None]))
assert np.max(abs(C.T@S@C-np.eye(len(w))))<1e-6
ao=mol.aoslice_by_atom()[42,2]
occ=np.asarray(old['mo_occ']); occ_a=(occ>0).astype(float);occ_b=(occ==2).astype(float)
if branch=='acceptor':
 # Swap the beta hole into the best near-frontier occupied acceptor orbital.
 # This initial guess does not imply a stationary acceptor-localized solution exists.
 occ_idx=np.where(occ==2)[0][-12:]; Pop=np.sum(C[ao:,:]*(S@C)[ao:,:],axis=0)
 so=int(np.where(occ==1)[0][0]); alt=int(occ_idx[np.argmax(Pop[occ_idx])])
 occ_b[so]=1.;occ_b[alt]=0.
dm=np.array([(C*o)@C.T for o in (occ_a,occ_b)])
def spin(d):return float(np.diag((d[0]-d[1])@S)[:ao].sum())
mf=dft.UKS(mol).density_fit(auxbasis='def2-universal-jkfit')
mf.xc='PBE0'; mf.grids.level=0;mf.max_cycle=32;mf.conv_tol=5e-7;mf.diis_space=5
f=f'R{R:.2f}_dq{dq:+.2f}_{branch}'; mf.chkfile=str(d/'out'/f'{f}.chk')
t=time.time()
q=float(np.linalg.norm(x[H]-x[D])-np.linalg.norm(x[H]-x[A]))
z={'R_A':R,'q_A':q,'axis_H_step_A':dq/2,'seed':branch,'seed_mulliken_CGA':spin(dm),'method':'PBE0/STO-3G gas, fixed Cartesian cuts, UKS DF, grid 0','q_reference_A':float(np.linalg.norm(x0[H]-x0[D])-np.linalg.norm(x0[H]-x0[A]))}
(d/'out'/f'{f}.start.json').write_text(json.dumps(z,indent=2))
e=mf.kernel(dm0=dm)
z.update(E_Eh=float(e),converged=bool(mf.converged),seconds=time.time()-t,cycles=mf.cycles,
         spin_CGA=spin(mf.make_rdm1()),S2=float(mf.spin_square()[0]))
(d/'out'/f'{f}.json').write_text(json.dumps(z,indent=2));print(json.dumps(z),flush=True)
