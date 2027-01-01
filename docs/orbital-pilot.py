import json,hashlib,time,os
from pathlib import Path
from pyscf import gto,dft,solvent,lib
from rdkit import Chem
from rdkit.Chem import AllChem
import numpy as np
lib.num_threads(2)
records=[]
for a in json.load(open('../round9/pilot-inputs.json'))+json.load(open('sulfur-donors.json')):
 if a['name'] in [r['name'] for r in records]:continue
 role=next(r for r in a['roles'] if r['role']=='parent')
 records.append(dict(name=a['name'],microstate=a['microstate_smiles'],**role))
iso=json.load(open('../round7/isolated-inputs.json'))
for label,name in [('iso-caffeate-D0','Caffeate'),('iso-gallate_central-D0','Gallate'),('iso-CGA-D0','Chlorogenate'),('iso-catechin_4prime-D0','Catechin'),('iso-EGCG_Bring-D0','EGCG')]:
 a=next(r for r in iso if r['label']==label);assert a['multiplicity']==1
 records.append(dict(name=name,xyz=a['xyz'],charge=a['charge'],multiplicity=1,microstate=label,sha256=hashlib.sha256(a['xyz'].encode()).hexdigest(),role='parent'))
m=Chem.AddHs(Chem.MolFromSmiles('Cn1c(=O)c2c(ncn2C)n(C)c1=O'));p=AllChem.ETKDGv3();p.randomSeed=79021
assert AllChem.EmbedMolecule(m,p)==0 and AllChem.MMFFOptimizeMolecule(m,maxIters=500)==0
c=m.GetConformer();xyz=str(m.GetNumAtoms())+'\nCaffeine neutral MMFF94\n'+''.join(f'{a.GetSymbol()} {c.GetAtomPosition(a.GetIdx()).x:.9f} {c.GetAtomPosition(a.GetIdx()).y:.9f} {c.GetAtomPosition(a.GetIdx()).z:.9f}\n' for a in m.GetAtoms())
records.append(dict(name='Caffeine (negative structural control)',xyz=xyz,charge=0,multiplicity=1,microstate='neutral methylxanthine',sha256=hashlib.sha256(xyz.encode()).hexdigest(),role='parent'))
assert len(records)==16 and all(r['multiplicity']==1 for r in records)
# Start with recently requested comparators, then finish the previously screened leads.
order=['Caffeate','Caffeine (negative structural control)','N-Acetyl-L-cysteine','N-Acetyl-L-cysteine ethyl ester','Allyl mercaptan','Ascorbic acid','Gallate','Hydroxytyrosol','Dihydrolipoic acid','Uric acid','Sesamol','Tyrosol','L-Ergothioneine','Chlorogenate','Catechin','EGCG']
records.sort(key=lambda r:order.index(r['name']))
Path('orbital-inputs.json').write_text(json.dumps(records,indent=2))
start=time.monotonic()
for i,r in enumerate(records):
 if time.monotonic()-start>7200:break
 p=Path(f'orbital-{i:02d}.json')
 if p.exists():continue
 t=time.monotonic()
 try:
  assert hashlib.sha256(r['xyz'].encode()).hexdigest()==r['sha256']
  mol=gto.M(atom='\n'.join(r['xyz'].splitlines()[2:]),basis='def2-SVPD',charge=r['charge'],spin=0,unit='Angstrom',max_memory=1800,verbose=0)
  mf=dft.RKS(mol).density_fit();mf.xc='PBE0';mf.grids.level=2;mf.conv_tol=1e-8;mf.max_cycle=100;mf=solvent.ddCOSMO(mf);mf.with_solvent.eps=78.4;mf.chkfile=f'orbital-{i:02d}.chk'
  e=float(mf.kernel());occ=np.array(mf.mo_occ);eps=np.array(mf.mo_energy);h=float(eps[occ>0].max()*27.211386245988);l=float(eps[occ==0].min()*27.211386245988)
  out={'name':r['name'],'charge':r['charge'],'geometry_sha256':r['sha256'],'converged':bool(mf.converged),'method':'PBE0/def2-SVPD density fit RKS ddCOSMO eps78.4 grid2; fixed archived conformer','energy_Eh':e,'homo_eV':h,'lumo_eV':l,'gap_eV':l-h,'wall_s':time.monotonic()-t,'n_basis':mol.nao_nr(),'occupied_orbital_energies_Eh':eps[occ>0].tolist(),'virtual_orbital_energies_Eh':eps[occ==0].tolist()}
 except Exception as exc:out={'name':r['name'],'converged':False,'error_type':type(exc).__name__,'geometry_sha256':r['sha256']}
 p.write_text(json.dumps(out,indent=2));print({k:v for k,v in out.items() if not isinstance(v,list)},flush=True)
