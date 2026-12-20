import json, time, resource
from pathlib import Path
import numpy as np
from pyscf import dft,gto,lib
lib.num_threads(2)
for path in sorted(Path('orca_decks').glob('LACA*carbonyl6_rot+000*.xyz')):
 if 'outward' in path.name: continue
 if __import__('os').environ.get('NEUTRAL_ONLY') and 'neutralRad' not in path.name: continue
 atoms=[(l[0],list(map(float,l[1:]))) for line in path.read_text().splitlines()[2:] if (l:=line.split())]
 radical=atoms[19:]; charge=0 if 'neutralRad' in path.name else -1
 m=gto.M(atom=radical, basis='6-31+g*', charge=charge, spin=1, max_memory=1500)
 mf=dft.UKS(m).density_fit().PCM()
 mf.with_solvent.eps=78.3553;mf.with_solvent.lebedev_order=11
 mf.xc='PBE0';mf.grids.level=0;mf.conv_tol=1e-8;mf.conv_tol_grad=1e-5;mf.max_cycle=85;mf.chkfile=None
 e=mf.kernel();s2=mf.spin_square()[0];d=mf.make_rdm1()
 dens=np.einsum('ij,ji->i',d[0]-d[1],mf.get_ovlp())
 spin=[round(float(dens[a:b].sum()),6) for _,_,a,b in m.aoslice_by_atom()]
 print('MONOMER',json.dumps(dict(name=path.name,charge=charge,nelec=m.nelec,converged=bool(mf.converged),s2=s2,e_Eh=e,spin=spin,peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)),flush=True)
