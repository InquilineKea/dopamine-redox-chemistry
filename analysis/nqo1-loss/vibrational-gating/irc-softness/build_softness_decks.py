import csv,hashlib,json,math,re
from pathlib import Path
import numpy as np
P=Path("cga");D=Path("decks");D.mkdir(exist_ok=True)
for line in Path("INPUT_SHA256SUMS").read_text().splitlines():
 h,f=line.strip().split(maxsplit=1)
 if f.startswith("cga/") and hashlib.sha256(Path(f).read_bytes()).hexdigest()!=h:raise ValueError("Archive hash mismatch")
def frame_xyz(path,side):
    ls=path.read_text().splitlines();k=0;z=[]
    while k<len(ls):
        n=int(ls[k]);tag=ls[k+1];a=[p.split() for p in ls[k+2:k+2+n]]
        z.append((side,len(z)+1,[b[0] for b in a],np.array([list(map(float,b[1:4])) for b in a]),float(tag.split()[-1])))
        k+=n+2
    return z
a=(P/"dft_saddle_final_freq.hess").read_text().split("$atoms",1)[1].strip().splitlines()
n=int(a[0]);ts=a[1:n+1];bohr=0.529177210903
target_s=[l.split()[0] for l in ts];target=np.array([list(map(float,l.split()[2:5])) for l in ts])*bohr
ff=frame_xyz(P/"dft_irc_forward_IRC_F_trj.xyz","forward")
bb=frame_xyz(P/"dft_irc_backward_IRC_B_trj.xyz","backward")
def q(x):return float(np.linalg.norm(x[38]-x[21])-np.linalg.norm(x[38]-x[51]))
def R(x):return float(np.linalg.norm(x[21]-x[51]))
assert len(ff)==30 and len(bb)==19 and all(s==target_s for b,i,s,x,e in ff+bb) and len(target)==64
frames=[(k,i,s,x,e) for k,i,s,x,e in bb[::-1]]+[("saddle",0,target_s,target,None)]+ff
rows=[]
for side,j,s,x,e in frames:
    rows.append(dict(frame=f"{side}_{j:02d}",branch=side,index=j,q_Hdistance_difference_A=q(x),q_relative_to_saddle_A=q(x)-q(target),OO_distance_A=R(x),archived_r2SCAN3c_E_Eh=e))
with Path("irc_frame_index.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
# Start at the actual saddle and one approximately equidistant sample on each side.
picks=[("saddle",0,target_s,target,None)]
for pool in (bb,ff):
    far=pool[-1];span=abs(q(far[3])-q(target));offset=min(.23,.55*span)
    picks.append(min(pool,key=lambda row:abs(abs(q(row[3])-q(target))-offset)))
    picks.append(far)
meta=[]
for v,frame in enumerate(picks):
    side,i,el,coords,e=frame;name=f"{side}_{i:02d}"
    xy="\n".join(f"{t}  "+" ".join(f"{i:.10f}" for i in d) for t,d in zip(el,coords))+"\n"
    p=D/f"{name}.xyz";p.write_text(f"64\n{side} frame {i}; q={q(coords):.9f} angstrom\n"+xy)
    for method in ("r2SCAN","wB97M-V"):
        for charge,mult in ((0,2),(1,1),(-1,1),(1,3),(-1,3)):
            root=D/name/method/f"q{charge:+d}_m{mult}";root.mkdir(parents=True,exist_ok=True)
            inp=root/"job.inp"
            inp.write_text(f"! {method} def2-SVPD def2/J RIJCOSX TightSCF DEFGRID3 CPCM(Water) SP NoAutoStart\n%maxcore 950\n%pal nprocs 1 end\n* xyz {charge} {mult}\n"+xy+"*\n")
            meta.append(dict(frame=name,order=v,method=method,basis="def2-SVPD",engine="ORCA",charge=charge,multiplicity=mult,q_A=q(coords),OO_A=R(coords),geometry_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),deck_hash=hashlib.sha256(inp.read_bytes()).hexdigest(),path=str(inp.relative_to(D)),priority="three-geometry pilot" if v in (0,1,3) else "outer-geometry extensions"))
(D/"manifest.json").write_text(json.dumps(meta,indent=2)+"\n")
print(f"{len(frames)} verified geometries, {len(picks)} selected geometries, {len(meta)} staged charge/spin/method decks.")
for x in picks:print(x[0],x[1],round(q(x[3]),4),round(R(x[3]),4))
