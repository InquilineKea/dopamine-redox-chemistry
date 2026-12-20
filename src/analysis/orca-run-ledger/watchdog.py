import json,os,shutil,signal,subprocess,sys,time,resource
from pathlib import Path
exe=Path(sys.argv[1]).resolve()
job=Path(sys.argv[2]).resolve()
def metrics():
    m={a.split(":")[0]:int(a.split()[1]) for a in Path("/proc/meminfo").read_text().splitlines() if a.startswith(("MemAvailable:","MemTotal:"))}
    return {"available_mib":round(m["MemAvailable"]/1024),"free_disk_mib":round(shutil.disk_usage(job).free/1048576)}
def sample_job(pgid):
    rss=0; seen=False
    for proc in Path("/proc").glob("[0-9]*"):
        try:
            fields=(proc/"stat").read_text().rsplit(")",1)[1].split()
            if int(fields[2])!=pgid: continue
            for line in (proc/"status").read_text().splitlines():
                if line.startswith("VmRSS:"):
                    rss+=int(line.split()[1]);seen=True;break
        except (OSError,ValueError,IndexError):continue
    scratch=0
    for x in job.iterdir():
        try:
            if x.is_file() and x.name not in ("job.inp","job.out","monitor.json") and not x.name.startswith("attempt-"):
                scratch+=x.stat().st_blocks*512
        except OSError:pass
    return (rss/1024 if seen else None,scratch/1048576)
def can_run(m):return m["available_mib"]>=1800 and m["free_disk_mib"]>=1200
log=job/"monitor.json"
env=dict(os.environ,OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1",MKL_NUM_THREADS="1",PATH=f"{exe.parent}:{os.environ.get('PATH','')}",LD_LIBRARY_PATH=f"{exe.parent}:{os.environ.get('LD_LIBRARY_PATH','')}")
initial=metrics();final={"start":initial}
if not can_run(initial):
    final["status"]="not_started_resource_guard";log.write_text(json.dumps(final));raise SystemExit(2)
t=time.monotonic()
usage0=resource.getrusage(resource.RUSAGE_CHILDREN)
mmin=initial.copy()
peak_rss=None;peak_scratch=0.
with (job/"job.out").open("wb") as out:
    p=subprocess.Popen([str(exe),"job.inp"],cwd=job,env=env,stdout=out,stderr=subprocess.STDOUT,start_new_session=True)
    while p.poll() is None:
        m=metrics()
        resident,scratch=sample_job(p.pid)
        if resident is not None:peak_rss=max(peak_rss or 0.,resident)
        peak_scratch=max(peak_scratch,scratch)
        mmin={k:min(v,m[k]) for k,v in mmin.items()}
        if not can_run(m) or time.monotonic()-t>420:
            final["status"]="stopped_resource_guard" if not can_run(m) else "time_cap_reached"
            os.killpg(p.pid,signal.SIGTERM)
            try:p.wait(timeout=8)
            except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);p.wait()
            break
        time.sleep(1)
usage1=resource.getrusage(resource.RUSAGE_CHILDREN)
final.update(wall_seconds=time.monotonic()-t,lowest_observed_headroom=mmin,exit_code=p.returncode,
             peak_process_rss_mib=round(peak_rss,2) if peak_rss is not None else None,
             peak_job_scratch_mib=round(peak_scratch,2),
             cpu_seconds=round(usage1.ru_utime+usage1.ru_stime-usage0.ru_utime-usage0.ru_stime,3),
             resource_sampling_notes="1-second samples; peak_process_rss_mib is the sampled sum of this job process group's RSS and can count shared pages more than once; peak_job_scratch_mib measures allocated output-directory scratch blocks")
s=(job/"job.out").read_text(errors="replace")
final.setdefault("status","terminated_normally" if "ORCA TERMINATED NORMALLY" in s and "FINAL SINGLE POINT ENERGY" in s else "not_accepted")
log.write_text(json.dumps(final,indent=2)+"\n")
print(final,flush=True)
