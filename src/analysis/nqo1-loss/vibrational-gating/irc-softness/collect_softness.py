from pathlib import Path
from collections import defaultdict
import hashlib,json,math,re,sys
D=Path(sys.argv[1] if len(sys.argv)>1 else "decks")
meta=json.loads((D/"manifest.json").read_text())
groups=defaultdict(dict); out=[]
def last(rx,s):
    a=re.findall(rx,s,re.I)
    return a[-1] if a else None
for j in meta:
    f=D/j["path"];assert hashlib.sha256(f.read_bytes()).hexdigest()==j["deck_hash"]
    p=f.with_name("job.out")
    if not p.is_file():continue
    s=p.read_text(errors="replace")
    raw=last(r"FINAL SINGLE POINT ENERGY\s+([-+.\dEeDd]+)",s)
    s2=last(r"Expectation value of\s*<S\*\*2>\s*:?\s*([-+.\d]+)",s)
    m=j["multiplicity"];spin=(m-1)/2
    spin_ok=(m==1 and s2 is None) or (s2 is not None and abs(float(s2)-spin*(spin+1))<.23)
    ok=bool(raw and spin_ok and "ORCA TERMINATED NORMALLY" in s and re.search(r"SCF CONVERGED AFTER\s+\d+\s+CYCLES",s,re.I) and "SCF NOT CONVERGED" not in s)
    e=float(raw.replace("D","E").replace("d","e")) if raw else None
    rec=dict(frame=j["frame"],method=j["method"],charge=j["charge"],multiplicity=m,accepted=ok,energy_Eh=e,S2=float(s2) if s2 else (0.0 if m==1 else None),input_sha256=j["deck_hash"],wall=last(r"TOTAL RUN TIME:\s*(.+)",s))
    out.append(rec)
    if ok and math.isfinite(e):groups[j["frame"],j["method"]][j["charge"],m]=e
rows=[]
for f,m in dict.fromkeys((j["frame"],j["method"]) for j in meta):
    a=groups[f,m];k=(0,2)
    # Both singlet and triplet are checked before assigning the lower tested root.
    required=[k,(1,1),(1,3),(-1,1),(-1,3)]
    j=next(x for x in meta if x["frame"]==f and x["method"]==m)
    row=dict(frame=f,method=m,q_A=j["q_A"],OO_A=j["OO_A"],missing=[x for x in required if x not in a],softness_per_eV=None)
    if all(x in a for x in required):
        c=min((a[1,t],t) for t in (1,3));an=min((a[-1,t],t) for t in (1,3))
        I=27.211386245988*(c[0]-a[k]);A=27.211386245988*(a[k]-an[0]);gap=I-A
        row.update(I_eV=I,A_eV=A,finite_difference_gap_eV=gap,softness_per_eV=(1/gap if gap>0 else None),cation_multiplicity=c[1],anion_multiplicity=an[1])
    rows.append(row)
(D/"softness_results.json").write_text(json.dumps(dict(energy_records=out,softness=rows),indent=2)+"\n")
print("Accepted energies",sum(r["accepted"] for r in out),"completed softness points",sum(r["softness_per_eV"] is not None for r in rows))
