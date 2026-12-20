from collections import Counter
from pathlib import Path
import csv, hashlib, json, math
root=Path("pbe")
candidates=["MeSH","MeSSH","H2S","H2S2","H2S3","CysSSH","DHLA","GSH","GSSH"]
targets=[("DA_SQ","DA","DOQ"),("LEUCO_SQ","LEUCO","AC")]
rows=[]
def rowmodel(model,key):
    p=root/model/(key+".json")
    if not p.is_file():return None
    try:r=json.loads(p.read_text())
    except ValueError:return None
    if r.get("converged") is not True:return None
    data=(root/r["geometry"]).read_bytes()
    if model=="dft":
        assert r["method"]=="PBE/6-31+G DF-J ddCOSMO water grid0 Lebedev-7 lmax3"
        assert hashlib.sha256(data).hexdigest()==r["sha256"]
        spin=r["spin"]/2
        if abs(r["S2"]-spin*(spin+1))>.23:return None
    else: assert r["method"]=="spin-polarized GFN2-xTB ALPB water"
    a=data.decode().splitlines();c=Counter(q.split()[0] for q in a[2:2+int(a[0])])
    meta=json.loads((root/"geom"/(key+".json")).read_text())
    assert meta["charge"]==r["charge"] and meta["spin"]==r["spin"]
    chosen=meta.get("chosen")
    if isinstance(chosen,dict) and any(chosen.get(k) is False for k in ("converged","same_connectivity","matches_SMILES_graph")):return None
    return (r["E_Eh"] if model=="dft" else r["E_eV"],c,r["charge"],r["spin"],hashlib.sha256(data).hexdigest())
for model,label,conv in [("dft","PBE/6-31+G DF-J/ddCOSMO water",627.509474),("xtb","GFN2-xTB/ALPB water",23.0605478)]:
    for d in candidates:
        for qh,qh2,q in targets:
            r=d+"_rad"
            cases=[("H donation; radical relocated",[d,qh],[r,qh2]),("H abstraction by sulfur radical; quinone regenerated",[r,qh],[d,q])]
            if q=="AC":cases.append(("C4 coupling; closed-shell conjugate",[r,qh],[d+"_adduct"]))
            for mechanism,l,p in cases:
                x=[rowmodel(model,t) for t in l+p]
                result="";status="missing or failed: "+";".join(t for t,y in zip(l+p,x) if y is None)
                if all(z is not None for z in x):
                    a,b=x[:len(l)],x[len(l):]
                    formula=lambda u:sum((z[1] for z in u),Counter())
                    charge=lambda u:sum(z[2] for z in u)
                    assert formula(a)==formula(b) and charge(a)==charge(b),(d,qh,l,p)
                    if mechanism.startswith("H donation"):assert sorted(z[3] for z in a)==sorted(z[3] for z in b)==[0,1]
                    else: assert [z[3] for z in a]==[1,1] and all(z[3]==0 for z in b)
                    result=conv*(math.fsum(z[0] for z in b)-math.fsum(z[0] for z in a));status="accepted"
                rows.append(dict(model=label,sulfur=d,target=qh,mechanism=mechanism,reactants=" + ".join(l),products=" + ".join(p),delta_E_kcalmol=result,status=status,geometry_hashes=";".join(z[4] if z else "" for z in x)))
with open("radical_quench_comparison.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
for r in rows:
    if r["status"]=="accepted":
        print(r["model"].split("/")[0],r["sulfur"],r["target"],r["mechanism"].split(";")[0],round(r["delta_E_kcalmol"],2))
