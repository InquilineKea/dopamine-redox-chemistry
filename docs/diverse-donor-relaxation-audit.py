import json,hashlib,numpy as np
from pathlib import Path
from rdkit import Chem
pt=Chem.GetPeriodicTable()
def parse(s):
 l=s.splitlines();a=[v.split() for v in l[2:2+int(l[0])]];return [x[0] for x in a],np.array([[float(y) for y in x[1:4]] for x in a])
def hlink(e,x):return {i:min((j for j,z in enumerate(e) if z!='H'),key=lambda j:np.linalg.norm(x[i]-x[j])) for i,z in enumerate(e) if z=='H'}
def edges(e,x):return {(i,j) for i,a in enumerate(e) for j,b in enumerate(e) if i<j and a!='H' and b!='H' and np.linalg.norm(x[i]-x[j])<1.22*(pt.GetRcovalent(a)+pt.GetRcovalent(b))}
rows=[]
for p in sorted(Path('.').glob('*-relax.json')):
 a=json.load(open(p));c=a['input'];r=a.get('result',{});assert hashlib.sha256(c['xyz'].encode()).hexdigest()==c['initial_sha256'];audit={'valid':False,'converged':bool(r.get('converged'))}
 if r.get('xyz'):
  e,x=parse(c['xyz']);f,y=parse(r['xyz']);assert e==f;o,h,t=c['donor_atom'],c['H'],c['acceptor_atom'];A=hlink(e,x);B=hlink(e,y);bad=[(i,A[i],B[i]) for i in A if i!=h and A[i]!=B[i]];ed=sorted(edges(e,x)^edges(e,y));R=float(np.linalg.norm(y[o]-y[t]));q=float(np.linalg.norm(y[o]-y[h])-np.linalg.norm(y[t]-y[h]));other_ok=all(abs(float(np.linalg.norm(y[z['atoms'][0]]-y[z['atoms'][1]]))-z['value'])<.015 for z in c['constraints'][2:])
  valid=bool(r.get('converged') and not bad and not ed and abs(R-c['constraints'][0]['value'])<.015 and abs(q-c['target_q_A'])<.015 and other_ok and (c['role']=='mid' or (B[h]==(o if c['role']=='R' else t))))
  audit.update(valid=valid,other_H_relocation=bad,heavy_edge_change=ed,R_A=R,q_A=q,other_constraint_ok=other_ok,H_nearest_atom=B[h],optimized_sha256=hashlib.sha256(r['xyz'].encode()).hexdigest())
 a['audit']=audit;rows.append(a);print(c['label'],audit)
pairs=[]
for k in sorted({r['input']['path'] for r in rows}):
 a={r['input']['role']:r for r in rows if r['input']['path']==k};valid=len(a)==3 and all(r['audit']['valid'] for r in a.values());s={'path':k,'donor':a['R']['input']['donor'],'target':a['R']['input']['target'],'valid':valid,'point_status':{z:r['audit']['valid'] for z,r in a.items()}}
 if valid:s['mid_kcal_mol']=(a['mid']['result']['energy_ev']-a['R']['result']['energy_ev'])*23.060548;s['P_kcal_mol']=(a['P']['result']['energy_ev']-a['R']['result']['energy_ev'])*23.060548
 pairs.append(s);print(s)
out={'rows':rows,'comparisons':pairs,'usage':json.load(open('usage-summary.json')),'caveat':'Constrained model optimization, not independent DFT stationary-state validation. Geometric graph gate only, does not verify electronic localization.'}
Path('audit.json').write_text(json.dumps(out,indent=2))
