import json,os,subprocess,sys,time
from pathlib import Path
orca=sys.argv[1]
pilot="AC AA_tail2 AA_AC2_O5 AC_vertical_semianion AA_tail2_vertical_radical".split()
# Existing pilot is a separate serial lane; let it exit before starting a new one.
until=time.monotonic()+1250
ok=lambda o:o.is_file() and "ORCA TERMINATED NORMALLY" in o.read_text(errors="replace")
while time.monotonic()<until:
    states=[Path("allyl_capture")/t/"monitor.json" for t in pilot]
    stopped=False
    for f in states:
        if not f.is_file():continue
        try:stop=json.loads(f.read_text()).get("status") in ("stopped_resource_guard","not_started_resource_guard","time_cap_reached")
        except ValueError:continue
        stopped=stopped or stop
    if stopped:sys.exit("Existing pilot stopped; review resource or timing guard before starting another lane.")
    if all(ok(Path("allyl_capture")/t/"job.out") for t in pilot):break
    time.sleep(10)
else:sys.exit("Existing allyl pilot did not finish in the wait window.")
for s in Path("lowdisk_runlist.txt").read_text().splitlines():
    p=Path(s)
    if ok(p/"job.out"):continue
    # Never overwrite a previous failed output silently.
    if (p/"job.out").exists():
        if not (p/"monitor.json").exists():
            continue
        label=str(int(time.time()))
        (p/"job.out").rename(p/f"attempt-{label}.out")
        (p/"monitor.json").rename(p/f"attempt-{label}.json")
    p0=subprocess.run([sys.executable,"t0-pilot/watchdog.py",orca,s])
    z=json.loads((p/"monitor.json").read_text()) if (p/"monitor.json").exists() else {}
    with open("lowdisk_status.jsonl","a") as f:
        f.write(json.dumps(dict(job=s,**z))+"\n")
    # Only this newly created job's disposable scratch, after subprocess exit.
    for x in p.glob("job.*.tmp*"):
        if x.is_file() and not x.is_symlink():x.unlink()
    if z.get("status") in ("stopped_resource_guard","not_started_resource_guard"):
        break
