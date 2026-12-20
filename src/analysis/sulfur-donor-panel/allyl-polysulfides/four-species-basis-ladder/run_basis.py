import sys,json,hashlib,time,math,fcntl,resource,platform
from pathlib import Path
from pyscf import lib,dft,gto
lib.num_threads(1)
model,tag,b=sys.argv[1:]
past=Path("basis_ladder/results")/f"{tag}_{model}_{b}.json"
lock=past.with_suffix(".lock").open("w")
fcntl.flock(lock,fcntl.LOCK_EX)
if past.is_file() and json.loads(past.read_text()).get("converged"): sys.exit(0)
r=next(x for x in json.loads(Path("broad/manifest.json").read_text()) if x["tag"]==tag)
raw=Path(r["xyz"]).read_bytes()
assert hashlib.sha256(raw).hexdigest()==r["sha256"]
a="\n".join(" ".join(l.split()[:4]) for l in raw.decode().splitlines()[2:2+r["n"]])
xcg=(30,110);ng=(20,50)
assert b in ("6-31+G","def2-TZVPD");q=r["q"];s=r["spin"]
start=time.monotonic();d4=0.
if model=="COACH":
    from FunctionalCOACH.coach_pyscf import build_coach_mf,d4_atm_energy
    p=Path("basis_ladder/input")/f"{tag}_{model}_{b}.xyz"
    p.write_text(f'{r["n"]}\ncharge={q},multiplicity={s+1},basis={b},xc_grid={xcg[0]:06d}{xcg[1]:06d},max_cycle=70,conv_tol=2e-8\n'+a+"\n")
    _,mf=build_coach_mf(p,verbose=4,restricted=not s)
    mol=mf.mol
else:
    assert model=="wb97x-d4"
    mol=gto.M(atom=a,basis=b,charge=q,spin=s,verbose=4,max_memory=550)
    mf=dft.UKS(mol,xc="wb97x_v") if s else dft.RKS(mol,xc="wb97x_v")
    mf.nlc=False
    mf.disp="d4:wb97x"
mf=mf.density_fit().ddCOSMO()
mf.max_memory=650
mf.grids.atom_grid=xcg;mf.grids.prune=None
if model=="COACH":
    mf.nlcgrids.atom_grid=ng;mf.nlcgrids.prune=None
mf.with_solvent.eps=78.3553;mf.with_solvent.lebedev_order=17;mf.with_solvent.lmax=6
mf.conv_tol=2e-8;mf.max_cycle=50;mf.chkfile=None
seed=(dft.UKS(mol,xc="pbe") if s else dft.RKS(mol,xc="pbe")).density_fit()
seed.verbose=0;seed.grids.level=0;seed.max_cycle=35;seed.chkfile=None
seed.kernel()
e=mf.kernel(dm0=seed.make_rdm1() if seed.converged else None)
if model=="COACH": d4=float(d4_atm_energy(mol))
report=dict(peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,platform=platform.system(),threads=1,nbf=int(mol.nao_nr()),ncycles=int(mf.cycles),pyscf_version=__import__("pyscf").__version__,dispersion_convention=("VV10 plus ATM-only D4" if model=="COACH" else "wB97X-V semilocal and exchange terms, VV10 disabled, D4:wb97x"),model=model,tag=tag,basis=b,eps=78.3553,xc_grid=xcg,nlc_grid=ng if model=="COACH" else None,charge=q,spin=s,df=True,converged=bool(mf.converged),S2=float(mf.spin_square()[0]) if s else 0.,time_s=time.monotonic()-start,source_sha256=r["sha256"],COACH_source_commit="b9fbd8e5f2b34237e93e8581308f07a2b0927b7a" if model=="COACH" else None,scf_Eh=float(e),d4_atm_Eh=d4,native_dispersion_Eh=(float(mf.scf_summary["dispersion"]) if "dispersion" in mf.scf_summary else None),total_Eh=float(e)+d4)
past.write_text(json.dumps(report,indent=2))
if not mf.converged:sys.exit(3)
