"""No-spend fixed-geometry chemical-state preflight, not optimized BDE or a rate."""
import json,time,hashlib,os
from pathlib import Path
from rdkit import Chem
from rdkit.Chem import AllChem
import numpy as np
from pyscf import gto,dft,solvent
D=json.load(open('donor-screen.json'))
# Stable atom order follows canonical structures in donor-screen.json.
# Proposed individual microstates, not populations. H site and deprotonation choices are explicit.
tasks=[("Ascorbic acid",9,11,"ascorbate anion; enediol OH"),
("Sesamol",None,0,"neutral phenolic OH"),
("Hydroxytyrosol",None,9,"neutral catechol OH (one site only)"),
("Tyrosol",None,7,"neutral monophenol OH"),
("L-Ergothioneine",None,8,"zwitterionic thione N-H, not a thiol mechanism"),
("Uric acid",9,6,"hypothetical monoanion N-deprotonation and N-H loss; no microstate population implied"),
("Dihydrolipoic acid",2,11,"carboxylate, terminal thiol; unspecified stereochemistry from source")]
manifest=[]
for name,deprot,site,note in tasks:
 r=next(x for x in D['records'] if x['name']==name);m=Chem.MolFromSmiles(r['smiles'])
 if deprot is not None:
  a=m.GetAtomWithIdx(deprot);assert a.GetTotalNumHs()==1
  a.SetFormalCharge(-1);a.SetNumExplicitHs(0);a.SetNoImplicit(True);Chem.SanitizeMol(m)
 assert m.GetAtomWithIdx(site).GetTotalNumHs()==1
 micro=Chem.MolToSmiles(m,canonical=False)
 m=Chem.AddHs(m)
 assert Chem.GetFormalCharge(m) in [-1,0]
 params=AllChem.ETKDGv3();params.randomSeed=79021;params.numThreads=1
 ids=list(AllChem.EmbedMultipleConfs(m,numConfs=4,params=params))
 if not ids: raise RuntimeError(name+' embedding failed')
 if AllChem.MMFFHasAllMoleculeParams(m):
  opt=AllChem.MMFFOptimizeMoleculeConfs(m,numThreads=1,maxIters=500,mmffVariant='MMFF94s');method='MMFF94s'
 else:
  opt=AllChem.UFFOptimizeMoleculeConfs(m,numThreads=1,maxIters=500);method='UFF'
 elig=[(float(e),int(i)) for i,(status,e) in zip(ids,opt) if status==0]
 if not elig: raise RuntimeError(name+' no converged initial conformer')
 _,ci=min(elig);conf=m.GetConformer(ci);hidx=next(n.GetIdx() for n in m.GetAtomWithIdx(site).GetNeighbors() if n.GetAtomicNum()==1)
 atoms=[(a.GetSymbol(),*[float(x) for x in conf.GetAtomPosition(a.GetIdx())]) for a in m.GetAtoms()]
 q=Chem.GetFormalCharge(m); rec={'name':name,'microstate_smiles':micro,'source_cid':r['cid'],'deprotonation_atom':deprot,'donor_atom':site,'removed_h_atom':hidx,'note':note,'seed':79021,'conformers_attempted':4,'converged_conformers':len(elig),'geometry_method':method,'selected_energy_kcalmol':min(elig)[0],'roles':[]}
 for role,aa,spin in [('parent',atoms,0),('radical',[a for i,a in enumerate(atoms) if i!=hidx],1)]:
  xyz=str(len(aa))+'\n'+role+' fixed coordinate; atom order preserved except removed H\n'+''.join(f'{a[0]} {a[1]:.9f} {a[2]:.9f} {a[3]:.9f}\n' for a in aa)
  rec['roles'].append({'role':role,'xyz':xyz,'charge':q,'multiplicity':spin+1,'sha256':hashlib.sha256(xyz.encode()).hexdigest()})
 manifest.append(rec)
Path('pilot-inputs.json').write_text(json.dumps(manifest,indent=2))
basis='def2-SVPD';gto.basis.load(basis,'C');gto.basis.load(basis,'S')
start=time.monotonic()
for i,rec in enumerate(manifest):
 for x in rec['roles']:
  if time.monotonic()-start>3600: raise SystemExit('bounded pilot reached one-hour between-point cap')
  path=Path(f'pilot-{i:02d}-{x["role"]}.json')
  if path.exists():continue
  try:
   mol=gto.M(atom='\n'.join(x['xyz'].splitlines()[2:]),basis=basis,charge=x['charge'],spin=x['multiplicity']-1,unit='Angstrom',verbose=0,max_memory=1800)
   mf=(dft.UKS(mol) if mol.spin else dft.RKS(mol)).density_fit();mf.xc='PBE0';mf.grids.level=2;mf.conv_tol=1e-8;mf.max_cycle=100;mf=solvent.ddCOSMO(mf);mf.with_solvent.eps=78.4
   t=time.monotonic();e=mf.kernel();ss=float(mf.spin_square()[0]) if mol.spin and mf.converged else None
   result={'name':rec['name'],'role':x['role'],'source_sha256':x['sha256'],'energy_Eh':float(e),'converged':bool(mf.converged),'S2':ss,'wall_s':round(time.monotonic()-t,2),'method':'PBE0/def2-SVPD density-fit ddCOSMO eps78.4; grid2; fixed coordinates, no nuclear relaxation','charge':x['charge'],'multiplicity':x['multiplicity']}
  except Exception as exc:result={'name':rec['name'],'role':x['role'],'converged':False,'error':str(exc),'source_sha256':x['sha256']}
  path.write_text(json.dumps(result,indent=2));print(json.dumps(result),flush=True)
