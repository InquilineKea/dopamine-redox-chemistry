import csv,hashlib,json,math
from collections import Counter
from pathlib import Path
base=Path("basis_ladder")
m={r["tag"]:r for r in json.loads(Path("broad/manifest.json").read_text())}
left=["AA_Cys2","AA_tail3"]; right=["AA_Cys1","AA_tail4"]; tags=left+right
sets=[("COACH","6-31+G"),("COACH","def2-TZVPD"),("wb97x-d4","def2-TZVPD")]
form={}
for tag in tags:
    r=m[tag];raw=Path(r["xyz"]).read_bytes()
    assert r["sha256"]==hashlib.sha256(raw).hexdigest() and r["spin"]==0
    form[tag]=Counter(x.split()[0] for x in raw.decode().splitlines()[2:2+r["n"]])
assert sum((form[t] for t in left),Counter())==sum((form[t] for t in right),Counter())
assert sum(m[t]["q"] for t in left)==sum(m[t]["q"] for t in right)
out=[];comp=[]
for model,basis in sets:
    d={}
    for tag in tags:
        f=base/("input" if basis=="6-31+G" else "results")/(f"{tag}_COACH.json" if basis=="6-31+G" else f"{tag}_{model}_{basis}.json")
        if not f.exists():continue
        try:r=json.loads(f.read_text())
        except ValueError:continue
        assert r["basis"]==basis and r["model"]==model and r["source_sha256"]==m[tag]["sha256"] and r["charge"]==m[tag]["q"] and r["spin"]==m[tag]["spin"]
        assert r["xc_grid"]==[30,110] and abs(r["eps"]-78.3553)<1e-10 and r["df"]
        if model=="COACH":assert r["nlc_grid"]==[20,50] and r["COACH_source_commit"]=="b9fbd8e5f2b34237e93e8581308f07a2b0927b7a"
        else:assert r["nlc_grid"] is None and r["native_dispersion_Eh"] is not None
        ok=r["converged"] and math.isfinite(r["total_Eh"]) and abs(r["S2"])<0.23
        if ok:d[tag]=r["total_Eh"]
        out.append(dict(model=model,basis=basis,tag=tag,total_Eh=r["total_Eh"],accepted=ok,nbf=r.get("nbf",""),cycles=r.get("ncycles",""),seconds=r.get("time_s",""),peak_rss_kib=r.get("peak_rss_kib",""),geometry_sha256=r["source_sha256"]))
    value=627.509474*(math.fsum(d[t] for t in right)-math.fsum(d[t] for t in left)) if len(d)==4 else ""
    comp.append(dict(model=model,basis=basis,accepted_points=len(d),contrast_E_kcalmol=value))
for path,rows in [("species.csv",out),("ladder.csv",comp)]:
    with (base/path).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
for r in comp: print(r)
