import json,os,shutil,signal,subprocess,sys,time
from pathlib import Path
exe=Path(sys.argv[1]).resolve()
job=Path(sys.argv[2]).resolve()
def metrics():
    m={a.split(":")[0]:int(a.split()[1]) for a in Path("/proc/meminfo").read_text().splitlines() if a.startswith(("MemAvailable:","MemTotal:"))}
    return {"available_mib":round(m["MemAvailable"]/1024),"free_disk_mib":round(shutil.disk_usage(job).free/1048576)}
def can_run(m):return m["available_mib"]>=1800 and m["free_disk_mib"]>=1200
log=job/"monitor.json"
env=dict(os.environ,OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1",MKL_NUM_THREADS="1",PATH=f"{exe.parent}:{os.environ.get('PATH','')}",LD_LIBRARY_PATH=f"{exe.parent}:{os.environ.get('LD_LIBRARY_PATH','')}")
initial=metrics();final={"start":initial}
if not can_run(initial):
    final["status"]="not_started_resource_guard";log.write_text(json.dumps(final));raise SystemExit(2)
t=time.monotonic()
mmin=initial.copy()
with (job/"job.out").open("wb") as out:
    p=subprocess.Popen([str(exe),"job.inp"],cwd=job,env=env,stdout=out,stderr=subprocess.STDOUT,start_new_session=True)
    while p.poll() is None:
        m=metrics()
        mmin={k:min(v,m[k]) for k,v in mmin.items()}
        if not can_run(m) or time.monotonic()-t>420:
            final["status"]="stopped_resource_guard" if not can_run(m) else "time_cap_reached"
            os.killpg(p.pid,signal.SIGTERM)
            try:p.wait(timeout=8)
            except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);p.wait()
            break
        time.sleep(1)
final.update(wall_seconds=time.monotonic()-t,lowest_observed_headroom=mmin,exit_code=p.returncode)
s=(job/"job.out").read_text(errors="replace")
final.setdefault("status","terminated_normally" if "ORCA TERMINATED NORMALLY" in s and "FINAL SINGLE POINT ENERGY" in s else "not_accepted")
log.write_text(json.dumps(final,indent=2)+"\n")
print(final,flush=True)
