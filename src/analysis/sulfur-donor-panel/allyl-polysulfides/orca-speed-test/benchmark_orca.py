"""Run the same single-threaded ORCA input in three fresh directories."""
import argparse, hashlib, json, os, platform, re, shutil, statistics, subprocess, time
from pathlib import Path
parser=argparse.ArgumentParser()
parser.add_argument("--orca",required=True,help="Full path to an already licensed ORCA executable.")
parser.add_argument("--label",required=True,help="Host label such as windows-pc or dot-vm")
parser.add_argument("--repeat",type=int,default=3)
a=parser.parse_args()
if not re.fullmatch(r"[A-Za-z0-9_-]+",a.label) or a.repeat<2:parser.error("Use a simple host label and at least two repeats.")
src=Path(__file__).resolve().parent/"diallyl_s4.inp"
local=Path(a.orca).expanduser().resolve()
if not local.is_file():local=Path(shutil.which(a.orca) or a.orca).resolve()
if not local.is_file():parser.error("ORCA executable not found")
loc=Path.cwd()/f"orca-benchmark-{a.label}-{time.strftime('%Y%m%d-%H%M%S')}"
loc.mkdir()
env=dict(os.environ,OMP_NUM_THREADS="1",MKL_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1",BLIS_NUM_THREADS="1",OMP_DYNAMIC="FALSE",MKL_DYNAMIC="FALSE")
data={"label":a.label,"input_sha256":hashlib.sha256(src.read_bytes()).hexdigest(),"platform":platform.platform(),"processor":platform.processor(),"logical_cpus":os.cpu_count(),"orca_processes":1,"runs":[]}
energy=r"FINAL SINGLE POINT ENERGY\s+([-+0-9.EDed]+)"
version=r"Program Version\s+([\d.]+)"
cycles=r"SCF CONVERGED AFTER\s+(\d+)\s+CYCLES"
def get_last(regex,t):
    m=re.findall(regex,t,re.I);return m[-1] if m else None
for k in range(1,a.repeat+1):
    outdir=loc/f"run{k}";outdir.mkdir();shutil.copyfile(src,outdir/src.name)
    with (outdir/"orca.out").open("wb") as out:
        t0=time.perf_counter()
        r=subprocess.run([str(local),src.name],cwd=outdir,env=env,stdout=out,stderr=subprocess.STDOUT,check=False)
        dt=time.perf_counter()-t0
    s=(outdir/"orca.out").read_text(errors="replace")
    x=get_last(energy,s); v=get_last(version,s); c=get_last(cycles,s)
    ok=(r.returncode==0 and "ORCA TERMINATED NORMALLY" in s and x is not None and v is not None and c is not None and "SCF NOT CONVERGED" not in s)
    data["runs"].append(dict(repeat=k,returncode=r.returncode,pipeline_wall_seconds=dt,orca_version=v,final_energy_Eh=float(x.replace("D","E").replace("d","e")) if x else None,scf_cycles=int(c) if c else None,accepted=ok))
    (loc/"timing.json").write_text(json.dumps(data,indent=2)+"\n")
    if not ok: raise SystemExit(f"Run {k} not accepted. See {outdir/'orca.out'}")
E=[r["final_energy_Eh"] for r in data["runs"]]
if max(E)-min(E)>1e-6: raise SystemExit("Numerical repeats disagree; inspect outputs")
times=[r["pipeline_wall_seconds"] for r in data["runs"]]
data.update(median_seconds=statistics.median(times),range_seconds=[min(times),max(times)])
(loc/"timing.json").write_text(json.dumps(data,indent=2)+"\n")
print((loc/"timing.json").read_text())
