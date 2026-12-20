import json, resource,time
from pathlib import Path
import numpy as np
from ase.io import read
from ase.units import Hartree,Bohr
from pyscf.scf import chkfile
from scf_open import build
t=time.monotonic()
a=read('search/DA_SQ_04_stationary.xyz')
p=Path('resume/force.chk')
cm,d=chkfile.load_scf(str(p))
m=build(a,0,1,'resume/force_only_unused.chk',2)
assert cm.nao==m.mol.nao and cm.charge==m.mol.charge and cm.spin==m.mol.spin
assert np.array_equal(cm.atom_charges(),m.mol.atom_charges()) and np.allclose(cm.atom_coords(),m.mol.atom_coords(),atol=5e-7,rtol=0)
assert abs(d['e_tot']-(-1698.25077895263))<1e-9
for k in ('mo_energy','mo_occ','mo_coeff','e_tot'):setattr(m,k,d[k])
m.converged=True
sq=float(m.spin_square()[0])
assert abs(sq-.75340363)<1e-6
print('Verified converged orbitals',m.e_tot,sq,flush=True)
m.initialize_grids(m.mol,m.make_rdm1())
print('Grid initialized',len(m.grids.coords),flush=True)
gr=m.nuc_grad_method();gr.grid_response=True;g=gr.kernel()
assert np.isfinite(g).all() and g.shape==(len(a),3)
f=-g*Hartree/Bohr
rec=dict(model='PySCF 2.14.0 PBE/6-31+G DF-J/def2-universal-jfit ddCOSMO water XC grid 0',threads=2,configured_MB=1300,energy_Eh=float(m.e_tot),S2=sq,grid_points=len(m.grids.coords),fmax_eV_A=float(np.linalg.norm(f,axis=1).max()),net_force_eV_A=np.sum(f,axis=0).tolist(),forces_eV_A=f.tolist(),symbols=a.get_chemical_symbols(),wall_s=time.monotonic()-t,peak_RSS_MiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,grid_response=True,validated_DFT_saddle=False)
p=Path('resume/force_grid_response.json');tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(rec,indent=2)+'\n');tmp.replace(p)
print('SAVED FORCE',rec['fmax_eV_A'],flush=True)
