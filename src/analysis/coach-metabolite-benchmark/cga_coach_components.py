"""Evaluate COACH semilocal components on converged ROHF densities. Not self-consistent total COACH Hessian."""
from pathlib import Path
import json,sys,time,numpy as np
from pyscf import dft,scf,lib
import coach_pyscf as c
lib.num_threads(2)
root=Path('/workspace/cga_projected_hessian_20261218')
out=Path('results')
for label in ['m04','zero','p04']:
 m,r=scf.chkfile.load_scf(str(root/'resumed_sto-3g'/f'ROHF_{label}.chk'))
 m.verbose=2;m.max_memory=300
 coeff=r['mo_coeff'];occ=r['mo_occ'];oa=(occ>0).astype(float);ob=(occ==2).astype(float)
 for level in (1,2):
  dest=out/f'CGA_{label}_COACH_ROHF_components_grid{level}.json'
  if dest.exists():continue
  t=time.time();g=dft.gen_grid.Grids(m);g.level=level;g.build(with_non0tab=True);ni=dft.numint.NumInt();n=np.zeros(2);e=np.zeros(3)
  for ao,mask,w,coords in ni.block_loop(m,g,m.nao_nr(),1,max_memory=230):
   ra=ni.eval_rho2(m,ao,coeff,oa,mask,xctype='MGGA',with_lapl=False)
   rb=ni.eval_rho2(m,ao,coeff,ob,mask,xctype='MGGA',with_lapl=False)
   n += [np.dot(w,ra[0]),np.dot(w,rb[0])]
   xa,xb,sa,sb,os=c.evaluate_coach_terms(ra,rb)
   e += [np.dot(w,xa[0]+xb[0]),np.dot(w,sa[0]+sb[0]),np.dot(w,os[0])]
  p=dict(label=label,grid_level=level,grid_points=len(g.coords),electron_integral=n.tolist(),HF_Eh=float(r['e_tot']),semilocal_exchange_Eh=float(e[0]),same_spin_correlation_Eh=float(e[1]),opposite_spin_correlation_Eh=float(e[2]),D4_ATM_Eh=c.d4_atm_energy(m),wall_s=time.time()-t,density='DF-ROHF/STO-3G, gas phase, converged at each fixed displaced geometry',limit='Component energies only; excludes exact exchange and VV10, not a total COACH energy or Hessian')
  dest.write_text(json.dumps(p,indent=2)+'\n');print(json.dumps(p),flush=True)
