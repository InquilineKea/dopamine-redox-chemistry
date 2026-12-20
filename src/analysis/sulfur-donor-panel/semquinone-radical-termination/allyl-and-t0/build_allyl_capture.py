from pathlib import Path
from collections import Counter
import csv, hashlib,json
A=Path("allyl"); D=Path("allyl_capture"); D.mkdir(exist_ok=True)
m={}
def add(k,tag=None,charge=None,spin=None):
    if k in m:return
    tag=tag or k;p=A/"geom"/(tag+".xyz"); raw=p.read_bytes()
    j=json.loads(p.with_suffix(".json").read_text())
    x=raw.decode().splitlines();n=int(x[0]);atoms=[line.split()[:4] for line in x[2:2+n]]
    charge=j["charge"] if charge is None else charge
    spin=j["spin"] if spin is None else spin
    z={"C":6,"H":1,"N":7,"O":8,"S":16}
    assert (sum(z[r[0]] for r in atoms)-charge-spin)%2==0
    o=D/k;o.mkdir(exist_ok=True)
    s=f"! wB97M-V def2-SVP def2/J RIJCOSX TightSCF DEFGRID2 CPCM(Water) SP NoAutoStart\n%maxcore 750\n%pal nprocs 1 end\n* xyz {charge} {spin+1}\n"+"\n".join(" ".join(r) for r in atoms)+"\n*\n"
    p2=o/"job.inp";p2.write_text(s)
    m[k]=dict(formula=dict(Counter(r[0] for r in atoms)),charge=charge,spin=spin,source_geometry=tag,geometry_sha256=hashlib.sha256(raw).hexdigest(),input_sha256=hashlib.sha256(p2.read_bytes()).hexdigest())
add("AC")
add("AC_vertical_semianion","AC",-1,1)
cases=[]
for a in ("AA","PP"):
 for n in (1,2,3):
  tail=f"{a}_tail{n}"; radical=f"{tail}_vertical_radical"; 
  add(tail);add(radical,tail,0,1)
  for p in ("O5","O6"):
   tag=f"{a}_AC{n}_{p}";add(tag)
   for channel,l in (("thiolate capture of aminochrome",["AC",tail]),("radical-pair capture; vertical reactant geometries",["AC_vertical_semianion",radical])):
    r=[tag]; mass=lambda ts:sum((Counter(m[t]["formula"]) for t in ts),Counter()); q=lambda ts:sum(m[t]["charge"] for t in ts)
    assert mass(l)==mass(r) and q(l)==q(r),(tag,channel,l,r)
    cases.append(dict(scaffold=a,sulfur_n=n,phenolate=p,channel=channel,left=l,right=r))
(D/"manifest.json").write_text(json.dumps({"method":"ORCA 6.1.1/wB97M-V/def2-SVP/CPCM Water/DEFGRID2, frozen archive geometries","species":m,"channels":cases},indent=2)+"\n")
with open(A/"alkene_matched_endpoints.csv") as f: old=list(csv.DictReader(f))
i=[r for r in old if r["nucleophile"]=="aminochrome" and r["valid_xtb_endpoint"]=="True"]
with (D/"archived_xtb_c4_capture.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(i[0]));w.writeheader();w.writerows(i)
print("Balanced channels",len(cases),"archived xTB rows",len(i))
