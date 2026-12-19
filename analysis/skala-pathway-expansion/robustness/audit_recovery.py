from pathlib import Path
from collections import Counter
import csv,hashlib,json,math,re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
b=Path("broad"); d=b/"results"; o=Path("exports");o.mkdir(exist_ok=True)
m={r['tag']:r for r in json.loads((b/"manifest.json").read_text())}
for r in m.values():
    raw=Path(r["xyz"]).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==r["sha256"]
    r["formula"]=Counter(line.split()[0] for line in raw.decode().splitlines()[2:2+r["n"]])
methods={"compact":"Skala 1.1 rev1+D3 compact (30×110)","medium":"Skala 1.1 rev1+D3 medium (40×146)","matched_hybrid":"ωB97M-V (55×194; VV10 level 3)"}
scores={k:{} for k in methods}
ledger=[]
for tag,r in m.items():
    for k,label in methods.items():
        p=d/f"{tag}_water_{k}.json"
        if not p.is_file():
            continue
        try:
            v=json.loads(p.read_text())
        except (json.JSONDecodeError,ValueError):
            continue
        assert r["sha256"]==v["source_sha256"] and r["q"]==v["charge"] and r["spin"]+1==v["mult"]
        s=r["spin"]/2
        valid=v["converged"] and math.isfinite(v["total_Eh"]) and abs(v["S2"]-s*(s+1))<.23
        ledger.append(dict(tag=tag,model=label,basis=v["basis"],solvent="ddCOSMO water",accepted=valid,converged=v["converged"],charge=v["charge"],multiplicity=v["mult"],S2=v["S2"],energy_Eh=v["total_Eh"],seconds=v["time_s"],geometry_sha256=r["sha256"]))
        if valid: scores[k][tag]=v["total_Eh"]
def emit(fname,cols,rows):
    with (o/fname).open("w") as f:
        w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
emit("verified_energies.csv","tag model basis solvent accepted converged charge multiplicity S2 energy_Eh seconds geometry_sha256".split(),ledger)
edges=[]
def add(name,left,right):
    if not all(t in m for t in left+right): return
    atoms=lambda ts: sum((m[t]["formula"] for t in ts),Counter())
    q=lambda ts: sum(m[t]["q"] for t in ts)
    if atoms(left)!=atoms(right) or q(left)!=q(right): return
    for k,ee in scores.items():
        if all(t in ee for t in left+right):
            edges.append(dict(contrast=name,model=methods[k],left=" + ".join(left),right=" + ".join(right),delta_E_kcalmol=627.509474*(math.fsum(ee[t] for t in right)-math.fsum(ee[t] for t in left))))
for name,start,end in [
    ("Closure candidate vs relaxed DOQ","DOQ","CLOSE_XTB"),
    ("Closure candidate vs open descent","OPEN_DESCENT","CLOSE_XTB"),
    ("Closed adduct vs relaxed DOQ","DOQ","CLOSED_ADDUCT"),
    ("Leukoaminochrome vs relaxed DOQ","DOQ","LEUCO"),
    ("Two-water interior image vs start","RELAY_START","RELAY_INTERIOR_PEAK"),
    ("Two-water end vs start","RELAY_START","RELAY_END"),
    ("S8 radical relaxation (same charge)","S8_radical_at_neutral_water","S8_radical_water"),
    ("S8 dianion triplet vs singlet (same geometry)","S8_dianion_spin0_at_radical_geometry_water","S8_dianion_spin2_at_radical_geometry_water")]:
    add(name,[start],[end])
add("S8 ring/MeS− formal addition",["S8_neutral_water","MeS_anion"],["MeS9_anion"])
with open("reference/allyl_propyl_prior_endpoints.csv") as f:
    prior=list(csv.DictReader(f))
for r in prior:
    if r["valid_xtb_endpoint"]=="True":
        add(f'{r["scaffold"]} S{r["n_sulfur"]} {r["nucleophile"]} {r["branch"]}',r["reactants"].split(" + "),r["products"].split(" + "))
for scaffold in ("AA","PP"):
    for s in (2,3,4):
        add(f"{scaffold} S{s} methylthiolate: carbon minus terminal-S products",[f"{scaffold}_Me2",f"{scaffold}_tail{s-1}"],[f"{scaffold}_Me1",f"{scaffold}_tail{s}"])
with open("reference/sulfur_donor_prior_reactions.csv") as f:
    for r in csv.DictReader(f):
        if r["mass_charge_verified"]!="True": continue
        tr=lambda side: [t if t in m else "DON_"+t for t in r[side].split(" + ")]
        add(f'{r["donor_display"]}: {r["reaction"]} to {r["target"]}',tr("left"),tr("right"))
emit("balanced_contrasts.csv",["contrast","model","left","right","delta_E_kcalmol"],edges)
focus=[r for r in edges if r["contrast"].startswith(("Closure","Closed adduct","Leukoaminochrome","Two-water","S8")) or "minus terminal-S products" in r["contrast"]]
if focus:
    fig,ax=plt.subplots(figsize=(11,1.8+0.56*len({r["contrast"] for r in focus})))
    names=list(dict.fromkeys(r["contrast"] for r in focus))
    for j,(key,label) in enumerate(methods.items()):
        rr=[r for r in focus if r["model"]==label]
        ax.scatter([r["delta_E_kcalmol"] for r in rr],[names.index(r["contrast"])+(j-1)*.16 for r in rr],label=label,s=46,c=["#198f98","#8359af","#ec755a"][j])
    ax.set_yticks(range(len(names)),names);ax.invert_yaxis();ax.axvline(0,color="#66778a",lw=1);ax.grid(axis="x",alpha=.2)
    ax.set_xlabel("Electronic energy difference (kcal/mol); not an activation free energy")
    ax.set_title("Frozen-geometry robustness checks\n6-31+G/ddCOSMO water on archived GFN2-xTB/ALPB geometries",loc="left")
    ax.legend(loc="upper center",bbox_to_anchor=(.5,-.19),frameon=False,fontsize=8,ncol=2)
    fig.savefig(o/"robustness.png",dpi=170,bbox_inches="tight")
print({k:len(v) for k,v in scores.items()},len(edges))
for r in focus: print(r["contrast"],r["model"],round(r["delta_E_kcalmol"],3))
