import json,hashlib,numpy as np
from pathlib import Path
from scipy.spatial.transform import Rotation
from collections import Counter
def sha(x):return hashlib.sha256(x.encode()).hexdigest()
def parse(x):
 a=[l.split() for l in x.splitlines()[2:2+int(x.splitlines()[0])]];return [l[0] for l in a],np.array([[float(v) for v in l[1:4]] for l in a])
def xyz(e,c):return str(len(e))+'\nRigid matched H-transfer path; charge/multiplicity separate\n'+''.join(f'{z} {x:.9f} {y:.9f} {w:.9f}\n' for z,(x,y,w) in zip(e,c))
def unit(x):return x/np.linalg.norm(x)
M=json.load(open('sulfur-donors.json'));M={r['name']:r for r in M};I=json.load(open('../round7/isolated-inputs.json'));I={r['label']:r for r in I}
A={}
for n,label,idx,delH in [('DASQ_deprot','iso-dopamine-SQ',9,20),('ACSQ_O10','iso-aminochrome-SQ',10,None),('DOPAL_SQ','iso-DOPAL-SQ',7,None)]:
 s=I[label];q=s['charge'];src=s['xyz']
 if n=='DOPAL_SQ':
  relax=json.load(open('../round7/iso-DOPAL-SQ-relax.json'))['result'];assert relax['converged'];src=relax['xyz']
 e,c=parse(src);source=sha(src)
 if delH is not None:
  assert e[delH]=='H' and np.linalg.norm(c[7]-c[delH])<1.15; e.pop(delH);c=np.delete(c,delH,axis=0);q-=1
 assert e[idx]=='O'
 A[n]={'xyz':xyz(e,c),'charge':q,'multiplicity':2,'acceptor':idx,'original_sha256':source,'removed_proton_index':delH}
pairs=[(d,t,'S-H transfer hypothesis; competing covalent capture and product stability remain separate') for d in ['N-Acetyl-L-cysteine','N-Acetyl-L-cysteine ethyl ester','Allyl mercaptan'] for t in ['ACSQ_O10','DOPAL_SQ']]+[('Dihydrolipoic acid','DOPAL_SQ','terminal-thiol direct transfer, not disulfide or covalent trapping'),('Dihydrolipoic acid','DASQ_deprot','terminal-thiol alternate substrate')]

rng=np.random.default_rng(12031);cases=[]
for donor,target,why in pairs:
 d=M[donor];r=d['roles'][0];assert r['role']=='parent'
 D,dc=parse(r['xyz']);o,h=d['donor_atom'],d['removed_h_atom'];assert D[h]=='H' and D[o] in ('N','O','S')
 t=A[target];E,ac=parse(t['xyz']);a=t['acceptor'];n=len(D);c0=min((i for i,z in enumerate(E) if z=='C'),key=lambda i:np.linalg.norm(ac[i]-ac[a]));outward=unit(ac[a]-ac[c0]);dh=np.array([i for i,z in enumerate(D) if z!='H']);ah=np.array([i for i,z in enumerate(E) if z!='H']);other=np.array([i for i in range(n) if i!=h]);Bond=float(np.linalg.norm(dc[h]-dc[o]));q=r['charge']+t['charge'];assert q in (-1,0,1)
 poses=[]; best=-999
 csub=min((i for i,z in enumerate(D) if z=="C"),key=lambda i:np.linalg.norm(dc[i]-dc[o]));sc=unit(dc[csub]-dc[o]);original=unit(dc[h]-dc[o]);
 for dhangle in range(0,360,60):
  sh_direction=Rotation.from_rotvec(sc*np.deg2rad(dhangle)).apply(original)
  for axis in [outward]+[unit(outward+float(rng.uniform(.25,1.8))*unit(np.cross(outward,rng.normal(size=3)))) for k in range(20)]:
   rot=Rotation.align_vectors([-axis],[sh_direction])[0];base=rot.apply(dc-dc[o])
   for deg in range(0,360,30):
    bc=Rotation.from_rotvec(axis*np.deg2rad(deg)).apply(base);frames=[];clear=999
    for u in np.linspace(0,1,7):
     R=(3.50 if D[o]=='S' else 3.35)-(.25 if D[o]=='S' else .25)*np.sin(np.pi*u)
     Hdist=(1-u)*(R-Bond)+u*.98
     z=bc+ac[a]+R*axis;z[h]=ac[a]+axis*Hdist;full=np.vstack([z,ac]);gap=min(np.linalg.norm(z[dh,None]-ac[ah][None],axis=2).min()-2.15,np.linalg.norm(z[other,None]-ac[None],axis=2).min()-1.1)
     clear=min(clear,gap);frames.append({'fraction':float(u),'heavy_distance_A':float(R),'donor_H_A':float(np.linalg.norm(z[o]-z[h])),'acceptor_H_A':float(Hdist),'xyz':xyz(D+E,full)})
    best=max(best,clear)
    if clear>0:poses.append((clear,deg,axis,frames,dhangle))
 poses.sort(key=lambda x:x[0],reverse=True);assert poses,(donor,target,best)
 p=poses[0];p2=next((x for x in poses if min((x[1]-p[1])%360,(p[1]-x[1])%360)>=90 and np.linalg.norm(x[2]-p[2])<.80 and x[4]==p[4]),None);assert p2,(donor,target,'no second pose')
 for i,(gap,deg,axis,frames,dhangle) in enumerate([p,p2]):
  for f in frames:f['sha256']=sha(f['xyz'])
  cases.append({'label':f'{len(cases):02d}','donor':donor,'target':target,'rationale':why,'pose':i,'angle_deg':deg,'initial_SH_torsional_rotation_deg':dhangle,'axis':axis.tolist(),'minimum_clearance_margin_A':float(gap),'charge':q,'multiplicity':2,'site_element':D[o],'donor_atom':o,'transferred_H':h,'acceptor_atom':n+a,'donor_microstate':d['microstate_smiles'],'donor_parent_sha256':r['sha256'],'acceptor_sha256':sha(t['xyz']),'formula':dict(Counter(D+E)),'frames':frames})
assert len(cases)==16 and all(len(c['frames'])==7 for c in cases)
Path('inputs.json').write_text(json.dumps({'schema':'rigid-h-transfer-v1','target_registry':A,'cases':cases,'caveat':'Gas-phase rigid 7-frame trajectory; no geometry optimization, no TS or IRC, no solvent, no enforced localized diabatic states. Protonation and donor site hypotheses explicit.'},indent=2))
print('prepared',len(cases),'paths',sum(len(c['frames']) for c in cases),'frames',min(c['minimum_clearance_margin_A'] for c in cases))
