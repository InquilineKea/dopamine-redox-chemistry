from pathlib import Path
from collections import Counter
import csv,hashlib,json
p=Path("thiol-controls")
ref=json.loads((p/"ref/results.json").read_text()) if (p/"ref/results.json").is_file() else {}
runs=defaultdict=dict()
for r in csv.DictReader((p/"samples/conformers.csv").open()):
    if r["status"]=="distinct_minimum":
        runs.setdefault(r["species"],[]).append(r)
def read(x):
    if x in ref and ref[x]["status"]=="accepted":
        j=ref[x];f=p/"ref"/(x+".xyz")
        assert hashlib.sha256(f.read_bytes()).hexdigest()==j["geometry_sha256"]
        return [(float(j["E_Eh"]),Counter(j["formula"]),j["charge"],str(f),j["geometry_sha256"])]
    out=[]
    for r in runs.get(x,[]):
        f=p/"samples"/r["path"];raw=f.read_bytes()
        assert hashlib.sha256(raw).hexdigest()==r["geometry_sha256"]
        l=raw.decode().splitlines();se=Counter(t.split()[0] for t in l[2:2+int(l[0])])
        out.append((float(r["energy_Eh"]),se,int(r["charge"]),str(f),r["geometry_sha256"]))
    return sorted(out)
cases=[]
for sp in ("Cys","NAC"):
    cases += [(sp,"DAQ 5-S addition",[sp+"_SH","DOQ"],[sp+"_DAQ5"]),
    (sp,"AC C4 addition",[sp+"_SH","AC"],[sp+"_AC4"]),
    (sp,"AC C4 thiolate addition, O5 phenolate",[sp+"_Sminus","AC"],[sp+"_AC4_O5"]),
    (sp,"AC C4 thiolate addition, O6 phenolate",[sp+"_Sminus","AC"],[sp+"_AC4_O6"]),
    (sp,"DAQ-adduct two-H oxidation exchange vs DAQ",[sp+"_DAQ5","DOQ"],[sp+"_DAQ5_oxidized","DA"])]
cases += [("GSH","AC C4 addition, enzyme-free",["GSH","AC"],["GSH_adduct"]),("GSH","AC-adduct two-H oxidation exchange vs AC",["GSH_adduct","AC"],["GSH_oxadduct","LEUCO"]),("DHLA","net two-H reduction of AC",["DHLA","AC"],["lipoate","LEUCO"]),("DHLA","net two-H reduction of DAQ",["DHLA","DOQ"],["lipoate","DA"])]
rows=[]
for donor,endpoint,l,r in cases:
    vals=[read(t) for t in l+r]
    result=dict(donor=donor,endpoint=endpoint,left=" + ".join(l),right=" + ".join(r),delta_E_kcalmol="",sample_min_kcalmol="",sample_max_kcalmol="",status="missing or failed: "+"; ".join(k for k,v in zip(l+r,vals) if not v),hashes="")
    if all(vals):
        lo=[a[0] for a in vals]; m=len(l)
        def f(x):return sum((t[1] for t in x),Counter())
        def q(x):return sum(t[2] for t in x)
        assert f(lo[:m])==f(lo[m:]) and q(lo[:m])==q(lo[m:]),(donor,endpoint,f(lo[:m]),f(lo[m:]))
        d=lambda a,b:627.509474*(a-b)
        result.update(delta_E_kcalmol=round(d(sum(t[0] for t in lo[m:]),sum(t[0] for t in lo[:m])),3),sample_min_kcalmol=round(d(sum(v[0][0] for v in vals[m:]),sum(v[-1][0] for v in vals[:m])),3),sample_max_kcalmol=round(d(sum(v[-1][0] for v in vals[m:]),sum(v[0][0] for v in vals[:m])),3),status="accepted",hashes=";".join(t[4] for t in lo))
    rows.append(result)
with (p/"thiol_control_comparison.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
for r in rows: print(r["donor"],r["endpoint"],r["delta_E_kcalmol"],r["status"])
