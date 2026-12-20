"""Frozen-frame electronic sensitivity pilot, not a saddle, solution pKa or KIE."""
import json, os, sys, time, resource
from pathlib import Path
import numpy as np
from pyscf import dft,gto,lib
lib.num_threads(2)
name, R, t = sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
p=Path('orca_decks')/(name+'.xyz')
lines=[l.split() for l in p.read_text().splitlines()[2:] if l.strip()]
labels=[l[0] for l in lines]
xyz=np.array([l[1:4] for l in lines],float)
charge=-1 if 'neutralRad' in name else -2
i,h,j=9,18,(25 if 'carbonyl6' in name else 27)
assert [labels[k] for k in (i,h,j)]==['O','H','O'] and len(xyz)==(38 if charge==-1 else 37)
ax=xyz[j]-xyz[i]; r=np.linalg.norm(ax); ax/=r
xyz[19:]+=(R-r)*ax
perp=xyz[h]-xyz[i]-np.dot(xyz[h]-xyz[i],ax)*ax
xyz[h]=xyz[i]+t*R*ax+perp
mol=gto.M(atom=list(zip(labels,xyz)), basis='sto-3g',charge=charge,spin=1,verbose=4,max_memory=1500)
mf=dft.UKS(mol).density_fit().PCM()
mf.with_solvent.eps=78.3553
mf.with_solvent.method='C-PCM'
mf.with_solvent.lebedev_order=11
mf.xc='PBE0'
mf.grids.level=0
mf.small_rho_cutoff=0
mf.conv_tol=1e-7
mf.conv_tol_grad=3e-5
mf.max_cycle=100
mf.chkfile=None
mf.init_guess="huckel"; mf.level_shift=.2
start=time.monotonic()
energy=mf.kernel()
dm=mf.make_rdm1(); spin=np.einsum('ij,ji->i',dm[0]-dm[1],mf.get_ovlp())
f=mol.aoslice_by_atom()[19,2]
s2, mult=mf.spin_square()
row=dict(name=name,charge=charge,distance_A=R,H_fraction=t,r_DH_A=float(np.linalg.norm(xyz[h]-xyz[i])),r_AH_A=float(np.linalg.norm(xyz[h]-xyz[j])),energy_Eh=energy,s2=s2,spin_donor=float(spin[:f].sum()),spin_acceptor=float(spin[f:].sum()),converged=bool(mf.converged),peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,elapsed_s=time.monotonic()-start)
print('RESULT '+json.dumps(row),flush=True)
