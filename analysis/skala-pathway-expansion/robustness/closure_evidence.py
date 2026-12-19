"""Plot archived GFN2-xTB stationary structures; no path interpolation."""
import json, re, hashlib
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
m={r["tag"]:r for r in json.loads(Path("broad/manifest.json").read_text())}
keys=["OPEN_DESCENT","CLOSE_XTB","CLOSED_ADDUCT"]
names=["Open optimized endpoint","xTB saddle candidate","Closed optimized adduct"]
xyz=[]; energies=[]
for key in keys:
    r=m[key]; raw=Path(r["xyz"]).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==r["sha256"]
    lines=raw.decode().splitlines()
    energies.append(float(re.search(r"\benergy=(-[\d.]+)",lines[1]).group(1)))
    records=[s.split() for s in lines[2:2+r["n"]]]
    xyz.append(np.array([[float(v) for v in s[1:4]] for s in records]))
    assert [records[i][0] for i in (0,10)]==["N","C"]
E=(np.array(energies)-energies[0])*23.0605478
fig=plt.figure(figsize=(13,6),facecolor="white",layout="constrained")
gs=fig.add_gridspec(2,3,height_ratios=[2.4,1])
ref=xyz[1][[3,4,5,7,9,10]]
for i,(sub,name,p) in enumerate(zip(keys,names,xyz)):
    a=fig.add_subplot(gs[0,i]); a.set_title(name,fontweight="bold")
    ring=p[[3,4,5,7,9,10]]; c=ring.mean(0); R=ref-ref.mean(0); u,s,v=np.linalg.svd((ring-c).T@R)
    fix=np.eye(3);fix[-1,-1]=np.linalg.det(u@v); q=(p-c)@u@fix@v
    for j in range(len(q)):
        for k in range(j+1,len(q)):
            if (j,k)==(0,10): continue
            dist=np.linalg.norm(p[j]-p[k])
            maxlen=1.22 if (j>=11 or k>=11) else 1.70
            if .65<dist<maxlen:
                a.plot(q[[j,k],0],q[[j,k],1],color="#abb5c4",zorder=1,lw=1.6)
    cols=["#53637c" if j<11 else "#d0d7e0" for j in range(len(p))]
    cols[0]="#2765be"; cols[6]=cols[8]="#d25d4e"; cols[10]="#0c8e79"
    a.plot(q[[0,10],0],q[[0,10],1],color="#0c8e79",lw=2.5,linestyle="-" if i==2 else "--",zorder=2)
    a.scatter(q[:,0],q[:,1],c=cols,s=[75 if j<11 else 21 for j in range(len(p))],zorder=3,edgecolor="white",linewidth=.5)
    for j,lab in [(0,"N"),(10,"C")]:
        a.annotate(lab,q[j,:2],xytext=(7,6),textcoords="offset points",weight="bold",color=cols[j])
    a.set_aspect("equal"); a.axis("off")
    a.text(.5,-.02,f"N···C = {np.linalg.norm(p[0]-p[10]):.2f} Å",transform=a.transAxes,ha="center")
a=fig.add_subplot(gs[1,:]);a.scatter(range(3),E,c=["#53637c","#d67e37","#0c8e79"],s=80,zorder=3)
for j,e in enumerate(E):
    a.annotate(f"{e:+.2f}",(j,e),xytext=(10,3),textcoords="offset points",weight="bold")
a.set_xticks(range(3),names);a.set_xlim(-.3,2.3);a.set_ylabel("ΔE (kcal/mol)");a.set_ylim(min(E)-3,max(E)+3);a.grid(axis="y",alpha=.2); a.spines[["top","right"]].set_visible(False)
fig.suptitle("Dopamine-o-quinone ring closure: what the archived saddle actually shows\nGFN2-xTB/ALPB water • three computed structures • not a traced IRC",fontsize=16,fontweight="bold")
Path("exports").mkdir(exist_ok=True);fig.savefig("exports/closure_archived_evidence.png",dpi=150)
print(list(zip(names,E)))
