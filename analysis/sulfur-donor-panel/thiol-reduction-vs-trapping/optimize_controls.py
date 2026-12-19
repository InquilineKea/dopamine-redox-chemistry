"""Deterministic ETKDG conformer seeds, followed by serial GFN2-xTB/ALPB optimization."""
from collections import Counter
from pathlib import Path
import csv,hashlib,json,math,os,re,shutil,subprocess,sys,tempfile,time
import numpy as np
import rdkit
from rdkit import Chem
from rdkit.Chem import AllChem
R=Path("thiol-controls/geom"); D=Path("thiol-controls/samples"); D.mkdir(exist_ok=True)
xtb=Path(sys.argv[1]).resolve(); assert xtb.is_file()
names=sorted(p.stem for p in R.glob("*.json"))
extra={}
ENV=dict(os.environ,OMP_NUM_THREADS="1",MKL_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1",OMP_STACKSIZE="64M",XTBPATH=str(xtb.parent.parent/"share/xtb"))
if not Path(ENV["XTBPATH"]).is_dir():ENV.pop("XTBPATH")
def xyz(p,sy,coords,title):
    p.write_text(f"{len(sy)}\n{title}\n"+"\n".join(f"{s} {a:.9f} {b:.9f} {c:.9f}" for s,(a,b,c) in zip(sy,coords))+"\n")
def read(p):
    l=p.read_text().splitlines();n=int(l[0]); a=[s.split()[:4] for s in l[2:2+n]]
    return [z[0] for z in a],np.array([[float(x) for x in z[1:]] for z in a]),l[1]
def rms(A,B,keep):
    A=A[keep]-A[keep].mean(0);B=B[keep]-B[keep].mean(0)
    u,s,v=np.linalg.svd(A.T@B);c=np.eye(3);c[-1,-1]=np.linalg.det(u@v)
    return np.sqrt(np.mean(np.sum((A@u@c@v-B)**2,axis=1)))
def graph_qc(m,pos):
    p=Chem.GetPeriodicTable()
    edges={tuple(sorted((b.GetBeginAtomIdx(),b.GetEndAtomIdx()))) for b in m.GetBonds()}
    broken=[]; new=[]
    for i,a in enumerate(m.GetAtoms()):
        for j in range(i+1,m.GetNumAtoms()):
            b=m.GetAtomWithIdx(j)
            cutoff=p.GetRcovalent(a.GetAtomicNum())+p.GetRcovalent(b.GetAtomicNum())
            dij=float(np.linalg.norm(pos[i]-pos[j]))
            if (i,j) in edges and dij>1.32*cutoff:broken.append((i,j,round(dij,3)))
            if (i,j) not in edges and dij<1.14*cutoff:new.append((i,j,round(dij,3)))
    exp={a.GetIdx():a.GetProp("_CIPCode") for a in m.GetAtoms() if a.HasProp("_CIPCode")}
    bad=[]
    if exp:
        m2=Chem.Mol(m);m2.RemoveAllConformers()
        c=Chem.Conformer(m2.GetNumAtoms());c.Set3D(True)
        for i,v in enumerate(pos):c.SetAtomPosition(i,tuple(map(float,v)))
        m2.AddConformer(c)
        for a in m2.GetAtoms():
            if a.HasProp("_CIPCode"):a.ClearProp("_CIPCode")
        Chem.AssignAtomChiralTagsFromStructure(m2,confId=0,replaceExistingTags=True)
        Chem.AssignStereochemistry(m2,cleanIt=True,force=True)
        got={a.GetIdx():a.GetProp("_CIPCode") for a in m2.GetAtoms() if a.HasProp("_CIPCode")}
        bad=[(i,cip,got.get(i)) for i,cip in exp.items() if got.get(i)!=cip]
    return broken,new,bad
rows=[];meta={}
for tag in names+list(extra):
    if shutil.disk_usage(D).free<1200*1048576:
        print("Disk guard stopped new conformer launches",flush=True);break
    if tag in extra: smiles=extra[tag];q=0;u=0;source="separate neutral protonation control"
    else:
        j=json.loads((R/(tag+".json")).read_text());smiles=j["SMILES"];q=j["charge"];u=j["spin"];source="explicit charge-balanced structure hypothesis"
    m=Chem.AddHs(Chem.MolFromSmiles(smiles));assert sum(a.GetFormalCharge() for a in m.GetAtoms())==q
    Chem.AssignStereochemistry(m,cleanIt=True,force=True)
    sy=[a.GetSymbol() for a in m.GetAtoms()];keep=np.array([s!="H" for s in sy]); params=AllChem.ETKDGv3();params.randomSeed=317029;params.numThreads=1;params.pruneRmsThresh=.35;params.enforceChirality=True
    ids=list(AllChem.EmbedMultipleConfs(m,numConfs=18,params=params))
    d=D/tag;d.mkdir(exist_ok=True)
    meta[tag]=dict(smiles=smiles,charge=q,spin=u,source=source,etkdg_embedded=len(ids),requested_seeds=18,attempt_cap=6)
    chosen=[]
    for cid in ids[:6]:
        if shutil.disk_usage(D).free<1200*1048576:break
        seed=d/f"seed_{cid}.xyz";xyz(seed,sy,m.GetConformer(cid).GetPositions(),f"{tag} RDKit ETKDGv3 seed {cid}")
        start=time.monotonic(); logfile=d/f"seed_{cid}.log";out=d/f"opt_{cid}.xyz"
        cmd=[str(xtb),"seed.xyz","--gfn","2","--alpb","water","--chrg",str(q),"--uhf",str(u),"--opt","loose","--cycles","150","--parallel","1"]
        with tempfile.TemporaryDirectory(dir="/tmp") as w:
            w=Path(w);shutil.copy(seed,w/"seed.xyz")
            with logfile.open("w") as f:
                try:p=subprocess.run(cmd,cwd=w,env=ENV,stdout=f,stderr=subprocess.STDOUT,timeout=100);rc=p.returncode
                except subprocess.TimeoutExpired:rc=124
            log=logfile.read_text(errors="replace")
            valid=(rc==0 and "GEOMETRY OPTIMIZATION CONVERGED" in log.upper() and (w/"xtbopt.xyz").is_file())
            if valid:shutil.copy(w/"xtbopt.xyz",out)
        row=dict(species=tag,seed=cid,charge=q,spin=u,status="optimization_failed",energy_Eh="",min_RMSD_to_lower_A="",peak_rss_mib="not measured",wall_s=round(time.monotonic()-start,3),stdout=str(logfile.relative_to(D)),path="",geometry_sha256="",issues="")
        if valid:
            a,pos,title=read(out);assert a==sy
            energy=re.search(r"energy:\s*([-+\d.EDed]+)",title,re.I)
            if energy:
                e=float(energy[1].replace("D","E").replace("d","e"));broken,new,bad=graph_qc(m,pos)
                row.update(energy_Eh=e,status="accepted_candidate" if not (broken or new or bad) else "graph_or_stereo_changed",path=str(out.relative_to(D)),geometry_sha256=hashlib.sha256(out.read_bytes()).hexdigest(),issues=json.dumps([broken,new,bad]))
                if row["status"]=="accepted_candidate":chosen.append((e,pos,row))
        rows.append(row)
    low=[]; e0=None
    for e,p,row in sorted(chosen,key=lambda z:z[0]):
        if e0 is None:e0=e
        sep=min([rms(p,j,keep) for j in low],default=math.inf) if low else float("inf")
        if sep<.28:row["status"]="duplicate_minimum";row["min_RMSD_to_lower_A"]=round(sep,4)
        else:
            low.append(p);row["status"]="distinct_minimum";row["min_RMSD_to_lower_A"]=round(sep,4) if low and sep!=float("inf") else ""
        row["relative_kcalmol"]=round((e-e0)*627.509474,4)
    meta[tag]["distinct_minima"]=len(low)
    print(tag,meta[tag],flush=True)
    cols=list(rows[0])+([] if "relative_kcalmol" in rows[0] else ["relative_kcalmol"]) if rows else []
    if rows:
        with (D/"conformers.csv").open("w",newline="") as f:w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
    (D/"inventory.json").write_text(json.dumps(dict(method="xTB 6.8.0 GFN2-xTB/ALPB water; loose optimization; OMP/MKL/OpenBLAS 1; xTB default numerical quadrature; no user grid override",rdkit=rdkit.__version__,species=meta),indent=2)+"\n")
