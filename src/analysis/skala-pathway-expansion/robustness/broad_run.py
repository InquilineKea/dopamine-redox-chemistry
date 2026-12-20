import sys,time,json,hashlib
from pathlib import Path
from importlib.metadata import version
import torch
from pyscf import gto,lib,dft
from skala.pyscf import SkalaKS
torch.set_num_threads(1)
torch.set_num_interop_threads(1)
lib.num_threads(1)
tag=sys.argv[1]
mode=sys.argv[2] if len(sys.argv)>2 else "water"
gridopt=sys.argv[3] if len(sys.argv)>3 else "matched"
work=Path("broad/results")
work.mkdir(exist_ok=True)
model="skala-1.1-rev1"
r=next(d for d in json.loads(Path("broad/manifest.json").read_text()) if d["tag"]==tag)
f=Path(r["xyz"]); raw=f.read_bytes(); sha=hashlib.sha256(raw).hexdigest(); assert sha==r["sha256"]
structure="\n".join(" ".join(line.split()[:4]) for line in raw.decode().splitlines()[2:2+r["n"]])
basis="6-31+G"; charge=r["q"]; spin=r["spin"]
mol=gto.M(atom=structure,basis=basis,charge=charge,spin=spin,verbose=4,max_memory=700)
ks=SkalaKS(mol,xc=model,with_density_fit=(tag!="H2"))
if gridopt=="matched":
    ks.grids.atom_grid=(55,194)
    ks.grids.prune=None
elif gridopt=="medium":
    ks.grids.atom_grid=(40,146)
    ks.grids.prune=None
elif gridopt=="compact":
    ks.grids.atom_grid=(30,110)
    ks.grids.prune=None
eps=78.3553
if mode=="water":
    ks=ks.ddCOSMO()
    ks.with_solvent.eps=eps
    ks.with_solvent.lebedev_order=17
    ks.with_solvent.lmax=6
ks.conv_tol=2e-8
ks.chkfile=None
ks.max_cycle=50
start=time.monotonic()
seed=(dft.UKS(mol,xc="pbe") if spin else dft.RKS(mol,xc="pbe")).density_fit()
seed.verbose=0
seed.grids.level=0
seed.max_cycle=35
seed.conv_tol=1e-7
seed.chkfile=None
seed.kernel()
e=ks.kernel(dm0=seed.make_rdm1() if seed.converged else None)
report=dict(tag=tag,model=model,package=version("skala"),pyscf=version("pyscf"),torch=str(torch.__version__),df=(tag!="H2"),starting_density=("PBE gas" if seed.converged else "minao"),basis=basis,charge=charge,mult=spin+1,formula=mol.atom_charges().tolist(),S2=float(ks.spin_square()[0]) if spin else 0.0,mode=mode,eps=eps if mode=="water" else None,gridopt=gridopt,xc_atom_grid=ks.grids.atom_grid,prune=str(ks.grids.prune),converged=bool(ks.converged),total_Eh=float(e),dispersion_Eh=ks.scf_summary.get("dispersion"),time_s=time.monotonic()-start,source_sha256=sha)
print(json.dumps(report,default=str,indent=2),flush=True)
(work/f"{tag}_{mode}_{gridopt}.json").write_text(json.dumps(report,default=str,indent=2))
if not ks.converged: sys.exit(3)
