import csv,hashlib,json,math,re
from collections import Counter
from pathlib import Path
D=Path("thiol-controls"); B=D/"pbe"; expected="PBE/6-31+G DF-J ddCOSMO water grid0 Lebedev-7 lmax3"
accepted={};species=[]
for p in sorted((B/"dft").glob("*.json")):
 try:j=json.loads(p.read_text())
 except ValueError:continue
 k=p.stem; g=B/"geom"/(k+".xyz");raw=g.read_bytes(); a=raw.decode().splitlines()
 m=json.loads(g.with_suffix(".json").read_text())
 assert hashlib.sha256(raw).hexdigest()==m["pbe_xyz_sha256"]==j["sha256"]
 assert j["method"]==expected and j["spin"]==0 and j["charge"]==m["charge"]
 e=j.get("E_Eh");ok=j.get("converged") is True and e is not None and math.isfinite(e) and abs(j["S2"])<.23
 counts=Counter(l.split()[0] for l in a[2:2+int(a[0])])
 if ok:accepted[k]=(e,counts,j["charge"])
 l=p.with_suffix(".log")
 grids=list(dict.fromkeys(re.findall(r"tot grids\s*=\s*(\d+)",l.read_text(errors="replace")))) if l.exists() else []
 species.append(dict(species=k,accepted=ok,method=expected,xc_grid="PySCF grid level 0",xc_points=j.get("actual_xc_points") or ";".join(grids) or "not recorded",process_threads=j.get("threads",""),configured_max_memory_MB=j.get("configured_max_memory_mb",""),wall_seconds=j.get("seconds",""),peak_rss_MiB=round(j["peak_rss_kib"]/1024,2) if "peak_rss_kib" in j else "",energy_Eh=e,S2=j.get("S2",""),input_sha256=j["sha256"]))
rows=[]
for r in csv.DictReader((D/"thiol_control_comparison.csv").open()):
 a,b=[r[k].split(" + ") for k in ("left","right")];todo=[k for k in a+b if k not in accepted]
 out={k:r[k] for k in ("donor","endpoint","left","right")};out.update(method=expected,delta_E_kcalmol="",status=("missing or rejected: "+"; ".join(todo)) if todo else "accepted")
 if not todo:
    def f(ks):return sum((accepted[k][1] for k in ks),Counter())
    def c(ks):return sum(accepted[k][2] for k in ks)
    assert f(a)==f(b) and c(a)==c(b)
    out["delta_E_kcalmol"]=round(627.509474*(math.fsum(accepted[k][0] for k in b)-math.fsum(accepted[k][0] for k in a)),4)
 rows.append(out)
for name,x in [("prelim_dft_comparison.csv",rows),("prelim_dft_species.csv",species)]:
 if x:
    with (D/name).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(x[0]));w.writeheader();w.writerows(x)
print(len(accepted), "accepted species; complete reactions:",sum(x["status"]=="accepted" for x in rows))
for x in rows:
 if x["status"]=="accepted":print(x["donor"],x["endpoint"],x["delta_E_kcalmol"])
