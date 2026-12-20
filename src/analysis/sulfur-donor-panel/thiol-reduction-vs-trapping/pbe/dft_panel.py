import json,hashlib,time,traceback,os,resource
from pathlib import Path
import numpy as np
from ase.io import read
from pyscf import dft,gto,lib
P=Path('geom');R=Path('dft')
METHOD='PBE/6-31+G DF-J ddCOSMO water grid0 Lebedev-7 lmax3'
def do(k):
 if '@' in k:key,charge,spin=k.split('@');charge=int(charge);spin=int(spin)
 else:key=k;charge=spin=None
 p=P/f'{key}.xyz';j=P/f'{key}.json'
 for i in range(250):
  if j.exists():break
  time.sleep(2)
 f=R/f'{k}.json';o=dict(label=k,molecule=key,converged=False,method=METHOD)
 if not p.exists():
  o['error']='No validated xTB geometry';f.write_text(json.dumps(o,indent=2)+'\n');return
 a=read(p);meta=json.loads(j.read_text())
 if charge is None:charge=int(meta['charge']);spin=int(meta['spin'])
 now=time.monotonic()
 o.update(charge=charge,spin=spin,formula=a.get_chemical_formula(),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),geometry=str(p))
 try:
  m=gto.M(atom=list(zip(a.get_chemical_symbols(),a.positions)),basis='6-31+g',charge=charge,spin=spin,verbose=3,max_memory=380)
  mf=(dft.UKS(m) if spin else dft.RKS(m)).density_fit(auxbasis='def2-universal-jfit',only_dfj=True).ddCOSMO()
  mf.xc='pbe';assert mf.xc=='pbe'
  o['xc']=mf.xc
  mf.with_solvent.eps=78.3553;mf.with_solvent.lmax=3;mf.with_solvent.lebedev_order=7
  mf.grids.level=0;mf.conv_tol=3e-8;mf.conv_tol_grad=1e-4;mf.max_cycle=45;mf.chkfile=None
  e=mf.kernel()
  if not mf.converged:
   mf.max_cycle=24;mf.level_shift=.2;e=mf.kernel(dm0=mf.make_rdm1())
   if mf.converged:
    mf.level_shift=0.;mf.max_cycle=18;e=mf.kernel(dm0=mf.make_rdm1())
  o.update(E_Eh=float(e),converged=bool(mf.converged),S2=float(mf.spin_square()[0]) if spin else 0.,seconds=time.monotonic()-now,peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,configured_max_memory_mb=380,threads=lib.num_threads(),actual_xc_points=int(len(mf.grids.coords)) if mf.grids.coords is not None else None)
 except Exception as ex:o['error']=repr(ex);traceback.print_exc()
 f.write_text(json.dumps(o,indent=2)+'\n');print('RESULT',json.dumps(o),flush=True)
if __name__=='__main__':
 import sys;lib.num_threads(int(os.getenv('DFT_THREADS','1')))
 for k in sys.argv[1:]:
  if not Path('dft',k+'.json').exists():do(k)
