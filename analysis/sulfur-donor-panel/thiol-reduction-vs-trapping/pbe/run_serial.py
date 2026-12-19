import json,os,shutil,signal,subprocess,sys,time
from pathlib import Path
work=Path(__file__).resolve().parent
os.chdir(work)
env=dict(os.environ,OMP_NUM_THREADS="1",MKL_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1",DFT_THREADS="1",TMPDIR="/tmp")
tags="AC Cys_SH Cys_AC4 NAC_SH NAC_AC4 DOQ Cys_DAQ5 NAC_DAQ5 DA Cys_DAQ5_oxidized NAC_DAQ5_oxidized DHLA lipoate LEUCO GSH GSH_adduct GSH_oxadduct Cys_Sminus Cys_AC4_O5 Cys_AC4_O6 NAC_Sminus NAC_AC4_O5 NAC_AC4_O6".split()
assert set(tags)=={p.stem for p in Path("geom").glob("*.xyz")}
def state():
 a=next(l for l in Path("/proc/meminfo").read_text().splitlines() if l.startswith("MemAvailable:")); return dict(work_free_MiB=shutil.disk_usage('.').free//1048576,ram_available_MiB=int(a.split()[1])//1024,tmp_free_MiB=shutil.disk_usage('/tmp').free//1048576)
def enough(x):return x['work_free_MiB']>=1200 and x['ram_available_MiB']>=2500 and x['tmp_free_MiB']>=1600
for tag in tags:
 out=Path(f"dft/{tag}.json")
 if out.is_file():continue
 a=state();t=time.monotonic()
 r=dict(tag=tag,start=a)
 if not enough(a):
  r["status"]="not_started_resource_guard"
 else:
  with Path(f"dft/{tag}.log").open("w") as f:
   proc=subprocess.Popen([sys.executable,"dft_panel.py",tag],env=env,stdout=f,stderr=subprocess.STDOUT,start_new_session=True)
   while proc.poll() is None:
    st=state()
    if not enough(st) or time.monotonic()-t>380:
       r.update(status="stopped_resource_guard" if not enough(st) else "time_cap_reached",at_stop=st)
       os.killpg(proc.pid,signal.SIGTERM)
       try:proc.wait(timeout=5)
       except subprocess.TimeoutExpired:os.killpg(proc.pid,signal.SIGKILL);proc.wait()
       break
    time.sleep(1)
   r.setdefault("status","finished_attempt")
   r["exit_code"]=proc.returncode
 r["wall_seconds"]=round(time.monotonic()-t,3)
 with open("run_status.jsonl","a") as f:f.write(json.dumps(r)+"\n")
 print(r,flush=True)
 if r["status"] in ("not_started_resource_guard","stopped_resource_guard"):break
