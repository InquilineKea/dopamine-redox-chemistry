import hashlib,json,math,re,sys
from pathlib import Path
root=Path(sys.argv[1] if len(sys.argv)>1 else "orca_rss")
m=json.loads((root/"manifest.json").read_text())
data={};stat={}
def last(rx,t):
    a=re.findall(rx,t,re.I)
    return a[-1] if a else None
for tag,r in m["species"].items():
    f=root/tag/"job.inp"; assert hashlib.sha256(f.read_bytes()).hexdigest()==r["input_sha256"]
    p=f.with_name("job.out")
    if not p.exists():continue
    s=p.read_text(errors="replace")
    fit=r"([-+\d.EDed]+)"
    e=last(r"FINAL SINGLE POINT ENERGY\s+"+fit,s)
    version=last(r"Program Version\s+([\d.]+)",s)
    cycles=last(r"SCF CONVERGED AFTER\s+(\d+)\s+CYCLES",s)
    spin=last(r"Expectation value of\s*<S\*\*2>\s*:?\s*"+fit,s)
    expected=(r["spin"]/2)*(r["spin"]/2+1)
    s2=float(spin) if spin is not None else (0. if r["spin"]==0 else None)
    valid=bool(version=="6.1.1" and e is not None and cycles is not None and "ORCA TERMINATED NORMALLY" in s and "SCF NOT CONVERGED" not in s and s2 is not None and abs(s2-expected)<.23)
    fval=float(e.replace("D","E").replace("d","e")) if e else None
    if valid and math.isfinite(fval):data[tag]=fval
    stat[tag]=dict(accepted=valid,energy_Eh=fval,s2=s2,cycles=int(cycles) if cycles else None,version=version)
for c in m["channels"]:
    if all(t in data for t in c["left"]+c["right"]):
        c["delta_e_kcalmol"]=627.509474*(math.fsum(data[t] for t in c["right"])-math.fsum(data[t] for t in c["left"]))
        print(c.get("sulfur",c.get("scaffold")),c.get("target",c.get("sulfur_n")),c["channel"],round(c["delta_e_kcalmol"],2))
    else:c["delta_e_kcalmol"]=None
(root/"results.json").write_text(json.dumps(dict(calculations=stat,channels=m["channels"]),indent=2)+"\n")
print(f"Accepted {len(data)} of {len(stat)} attempted species")
