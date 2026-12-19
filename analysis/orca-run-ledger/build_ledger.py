"""Read ORCA decks and logs without editing them; label unknowns explicitly."""
import csv, hashlib, json, re, sys
from pathlib import Path
from datetime import datetime, timezone
root=Path(sys.argv[1] if len(sys.argv)>1 else ".").resolve()
out=Path(sys.argv[2] if len(sys.argv)>2 else "orca-ledger");out.mkdir(parents=True,exist_ok=True)
N="not recorded"
def last(r,s):
    m=re.findall(r,s,re.I|re.M)
    return m[-1] if m else N
def unique(s):
    return list(dict.fromkeys(s))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest() if p is not None and p.is_file() else N
def inventory():
    for root_name, group in [("orca_rss","RSS triple-zeta"),("orca_rss_svp","RSS compact"),("allyl_capture","allyl capture"),("s4jobs/decks","S4 validation"),("s4jobs/decks_svp","S4 compact"),("t0-pilot","coupled-cluster feasibility"),("orca-smoke-clean","installer smoke test"),("orca-ledger-smoke","instrumentation smoke test")]:
        for p in sorted((root/root_name).rglob("*.inp")):
            yield group,p,p.with_suffix(".out")
    hist=root/"historical-orca"
    for p in sorted(hist.rglob("*.out")):yield "archived ORCA",p.with_suffix(".inp"),p
    for p in sorted(hist.rglob("*.inp")):
        if not p.with_suffix(".out").is_file():yield "archived ORCA input only",p,p.with_suffix(".out")
def grid_counts(log):
    state="unlabeled";ret={}
    for line in log.splitlines():
        t=line.strip()
        if re.fullmatch("DFT GRID GENERATION",t,re.I):state="XC"
        elif re.fullmatch("COSX GRID GENERATION",t,re.I):state="COSX"
        elif re.fullmatch("NL GRID GENERATION",t,re.I):state="NL"
        else:
            x=re.fullmatch(r"GRIDX\s+([123])",t,re.I)
            if x:state="COSX"+x[1]
        m=re.search(r"Total number of grid points\s*\.{2,}\s*([\d,]+)",t,re.I)
        if m:
            n=int(m[1].replace(",",""))
            if state not in ret:ret[state]=[]
            if n not in ret[state]:ret[state].append(n)
    return {k:";".join(map(str,v)) for k,v in ret.items()}
rows=[]
for g,p,o in inventory():
    l=o.read_text(errors="replace") if o.is_file() else ""
    inp=p.read_text(errors="replace") if p.is_file() else "\n".join(re.findall(r"^\s*\|\s*\d+>\s?(.*)$",l,re.M))
    head=" ".join(s.strip()[1:].strip() for s in inp.splitlines() if s.strip().startswith("!"))
    methods=re.findall(r"\b(?:DLPNO-CCSD(?:\([Tt][01]?\))?|[ωw]B97[A-Z0-9-]+|r2SCAN(?:-3c)?|B97-3c|PBE0|HF|B3LYP)\b(?:\([Tt][01]?\))?",head,re.I)
    # Regex includes a lookahead alternative to avoid truncating parenthesized CC method names.
    cc=re.search(r"DLPNO-CCSD(?:\(T[01]?\))?",head,re.I)
    if cc:methods=[cc[0]]
    basis=last(r"(?:^|\s)(def2-[A-Za-z\d+]+)(?=\s|$)",head)
    if not p.is_file() and not head:basis=N
    if basis==N:
        basis=last(r"Your calculation utilizes the basis:\s*([A-Za-z0-9+().-]+)",l.split("AuxJ basis set information")[0])
    if basis==N and re.search(r"r2SCAN-3c",head,re.I):basis="composite method default; see output"
    sol=last(r"((?:CPCM|SMD)(?:\([^)]*\))?)",head)
    if sol==N and head and not re.search(r"solvent model|cpcm solvent|implicit solvent",l,re.I):sol="none specified"
    defgrid=last(r"\b(DEFGRID[123]|GRID\d|FINALGRID\d)\b",head)
    pal=last(r"\bNPROCS\s+(\d+)",inp)
    if pal==N:pal=last(r"\bPAL(\d+)\b",head)
    maxcore=last(r"%maxcore\s+(\d+)",inp)
    if maxcore==N:maxcore=last(r"NOTE: MaxCore=(\d+)",l)
    stages=unique(re.findall(r"\b(NumFreq|AnFreq|Freq|TightOpt|OptTS|Opt|IRC|SP)\b",head,re.I))
    geom=last(r"^\s*\*\s*xyz(?:file)?\s+([-+]?\d+\s+\d+)\b",inp)
    mon=o.with_name("monitor.json");m={}
    if p.name == "job.inp" and o.name == "job.out" and mon.is_file():
        # The watchdog launches job.inp and writes job.out; sibling decks are not that run.
        try:m=json.loads(mon.read_text())
        except ValueError:pass
    ret=grid_counts(l)
    elapsed=last(r"TOTAL RUN TIME:\s*(\d+) days?\s+(\d+) hours?\s+(\d+) minutes?\s+(\d+) seconds?\s+(\d+) msec",l)
    wall=N
    if elapsed!=N:
        d,h,i,s,ms=map(int,elapsed);wall=d*86400+h*3600+i*60+s+ms/1000
    normal="ORCA TERMINATED NORMALLY" in l
    energy=last(r"FINAL SINGLE POINT ENERGY\s+([-+\d.eEdD]+)",l) if normal else N
    status=("terminated normally" if normal else m.get("status") or ("no normal termination observed" if l else "not run in scope"))
    handle=p if p.is_file() else o
    src=str(handle.relative_to(root))
    if src.startswith("historical-orca/"):src=src.removeprefix("historical-orca/")
    row=dict(group=g,source=src,status=status,orca_version=last(r"Program Version\s+([\d.]+)",l),method=";".join(unique(methods)) or N,main_basis=basis,solvent=sol,configured_grid=defgrid,actual_XC_points=ret.get("XC",N),actual_COSX_grid1_points=ret.get("COSX1",N),actual_COSX_grid2_points=ret.get("COSX2",N),actual_COSX_grid3_points=ret.get("COSX3",N),actual_NL_points=ret.get("NL",N),unclassified_grid_points=ret.get("unlabeled",N),declared_job_type=";".join(stages) if stages else ("ORCA default single point" if head else N),charge_multiplicity=geom,configured_processes=pal,configured_maxcore_MB_per_process=maxcore,orca_reported_wall_seconds=wall,watchdog_wall_seconds=m.get("wall_seconds",N),watchdog_cpu_seconds=m.get("cpu_seconds",N),peak_process_RSS_MiB=m.get("peak_process_rss_mib",N),peak_job_scratch_MiB=m.get("peak_job_scratch_mib",N),watchdog_min_VM_available_RAM_MiB=m.get("lowest_observed_headroom",{}).get("available_mib",N),watchdog_min_workspace_free_disk_MiB=m.get("lowest_observed_headroom",{}).get("free_disk_mib",N),scf_cycles=last(r"SCF CONVERGED AFTER\s+(\d+)\s+CYCLES",l) if normal else N,final_E_Eh=energy,input_sha256=sha(p),output_sha256=sha(o) if normal or m else N)
    rows.append(row)
assert rows
with (out/"orca_run_ledger.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
stats={g:dict(entries=len(x),normal=sum(r["status"]=="terminated normally" for r in x)) for g in unique(r["group"] for r in rows) for x in [[r for r in rows if r["group"]==g]]}
(out/"summary.json").write_text(json.dumps(dict(checked_utc=datetime.now(timezone.utc).isoformat(),groups=stats),indent=2)+"\n")
print(json.dumps(stats,indent=2))
