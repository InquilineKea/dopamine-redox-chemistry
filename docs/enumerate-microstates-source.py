from rdkit import Chem,rdBase
from rdkit.Chem import AllChem,rdMolDescriptors,rdMolAlign
from itertools import combinations
from pathlib import Path
import json,hashlib,numpy as np,collections
out=Path(__file__).resolve().parent; sha=lambda b:hashlib.sha256(b).hexdigest()
# Parent connectivity and stereochemistry: reuse the exact published donor definitions; no predicted populations.
poly=out.parent/'round4/polyphenols';defs={}
for fn in ['manifest.json','extension-manifest.json']:
 for a in json.load(open(poly/fn))['paths']:
  if a['name']=='gallate_outer':continue
  name=a['name'];m=Chem.MolFromSmiles(a['donor_smiles']);assert m
  for atom in m.GetAtoms():
   if atom.GetAtomicNum()==8 and atom.GetFormalCharge()==-1:atom.SetFormalCharge(0);atom.SetNumExplicitHs(1);atom.SetNoImplicit(True)
  Chem.SanitizeMol(m);defs[name]=(Chem.MolToSmiles(m),'prior campaign donor '+name)
defs['CGA']=('C1[C@H]([C@H]([C@@H](C[C@@]1(C(=O)O)O)OC(=O)/C=C/C2=CC(=C(C=C2)O)O)O)O','https://pubchem.ncbi.nlm.nih.gov/compound/1794427')
defs['caffeate']=('O=C(O)/C=C/c1ccc(O)c(O)c1','https://pubchem.ncbi.nlm.nih.gov/compound/689043')
defs['EGCG']=('C1[C@H]([C@H](OC2=CC(=CC(=C21)O)O)C3=CC(=C(C(=C3)O)O)O)OC(=O)C4=CC(=C(C(=C4)O)O)O','https://pubchem.ncbi.nlm.nih.gov/compound/65064')
defs['dopamine']=('NCCc1ccc(O)c(O)c1','https://pubchem.ncbi.nlm.nih.gov/compound/681')
defs['DOPAL']=('O=CCc1ccc(O)c(O)c1','https://pmc.ncbi.nlm.nih.gov/articles/PMC2717024/')
defs['leukoaminochrome']=('C1CNC2=CC(=C(C=C21)O)O','https://pubchem.ncbi.nlm.nih.gov/compound/147311')
defs['DOPAC']=('O=C(O)Cc1ccc(O)c(O)c1','https://pubchem.ncbi.nlm.nih.gov/compound/547')
parents=[];states=[];confs=[];failures=[]
def hcount(m):return sum(a.GetAtomicNum()==1 for a in Chem.AddHs(m).GetAtoms())
def site_type(a):
 if a.GetAtomicNum()!=8 or a.GetTotalNumHs()!=1:return None
 n=a.GetNeighbors()[0];
 if n.GetIsAromatic() and n.GetAtomicNum()==6:return 'phenol'
 if n.GetAtomicNum()==6 and any(b.GetBondType()==Chem.BondType.DOUBLE and b.GetOtherAtom(n).GetAtomicNum()==8 for b in n.GetBonds()):return 'carboxylic acid'
 return None

def state_key(m):
 c=Chem.Mol(m)
 for a in c.GetAtoms():a.SetAtomMapNum(0)
 return Chem.MolToSmiles(c,isomericSmiles=True)
for name,(smiles,source) in sorted(defs.items()):
 p=Chem.MolFromSmiles(smiles);assert p and Chem.GetFormalCharge(p)==0
 p=Chem.MolFromSmiles(Chem.MolToSmiles(p,isomericSmiles=True));n=p.GetNumAtoms();H=hcount(p);sites={a.GetIdx():site_type(a) for a in p.GetAtoms() if site_type(a)};phen=[i for i,x in sites.items() if x=='phenol'];amines=[a.GetIdx() for a in p.GetAtoms() if a.GetAtomicNum()==7 and not a.GetIsAromatic()] if name in ('dopamine','leukoaminochrome') else [];pairs=[]
 for i,j in combinations(phen,2):
  a=p.GetAtomWithIdx(i).GetNeighbors()[0].GetIdx();b=p.GetAtomWithIdx(j).GetNeighbors()[0].GetIdx();bd=p.GetBondBetweenAtoms(a,b)
  if bd and bd.GetIsAromatic():pairs.append((i,j,a,b))
 parents.append({'parent':name,'smiles':state_key(p),'formula':rdMolDescriptors.CalcMolFormula(p),'source':source,'sites':[{'atom_index_1based':i+1,'type':s,'attached_atom_1based':p.GetAtomWithIdx(i).GetNeighbors()[0].GetIdx()+1} for i,s in sites.items()],'amine_sites_1based':[i+1 for i in amines],'adjacent_phenol_pairs_1based':[[i+1,j+1] for i,j,*_ in pairs]})
 seen={}
 for protonN in [False,True] if amines else [False]:
  for ndeprot in range(min(2,len(sites))+1):
   for deprot in combinations(sites,ndeprot):
    branches=[('no_h_loss',())]+[('radical_h_loss',(i,)) for i in phen if i not in deprot]+[('ortho_quinone_candidate',(i,j)) for i,j,a,b in pairs if i not in deprot and j not in deprot]
    for kind,loss in branches:
     m=Chem.RWMol(p)
     if protonN:
      a=m.GetAtomWithIdx(amines[0]);a.SetNumExplicitHs(a.GetTotalNumHs()+1);a.SetNoImplicit(True);a.SetFormalCharge(1)
     for i in deprot:
      a=m.GetAtomWithIdx(i);a.SetNumExplicitHs(0);a.SetNoImplicit(True);a.SetFormalCharge(-1)
     for i in loss:
      a=m.GetAtomWithIdx(i);a.SetNumExplicitHs(0);a.SetNoImplicit(True)
      if kind=='radical_h_loss':a.SetNumRadicalElectrons(1)
     try:
      if kind=='ortho_quinone_candidate':
       i,j=loss;ca,cb=[p.GetAtomWithIdx(h).GetNeighbors()[0].GetIdx() for h in loss];rings=[r for r in p.GetRingInfo().AtomRings() if len(r)==6 and ca in r and cb in r and all(p.GetAtomWithIdx(k).GetIsAromatic() for k in r)];assert len(rings)==1
       cyc=list(rings[0]);k=cyc.index(ca);cyc=cyc[k:]+cyc[:k];
       if cyc[1]!=cb:cyc=[cyc[0]]+cyc[:0:-1]
       assert cyc[1]==cb;Chem.Kekulize(m,clearAromaticFlags=True)
       for z in range(6):m.GetBondBetweenAtoms(cyc[z],cyc[(z+1)%6]).SetBondType(Chem.BondType.DOUBLE if z in (2,4) else Chem.BondType.SINGLE)
       for o,c in zip(loss,(ca,cb)):m.GetBondBetweenAtoms(o,c).SetBondType(Chem.BondType.DOUBLE)
      v=m.GetMol();Chem.SanitizeMol(v);assert hcount(v)==H+int(protonN)-len(deprot)-len(loss);assert Chem.GetFormalCharge(v)==int(protonN)-len(deprot);assert sum(a.GetNumRadicalElectrons() for a in v.GetAtoms())==(1 if kind=='radical_h_loss' else 0)
      assert sorted((min(b.GetBeginAtomIdx(),b.GetEndAtomIdx()),max(b.GetBeginAtomIdx(),b.GetEndAtomIdx())) for b in v.GetBonds())==sorted((min(b.GetBeginAtomIdx(),b.GetEndAtomIdx()),max(b.GetBeginAtomIdx(),b.GetEndAtomIdx())) for b in p.GetBonds())
      key=state_key(v);alias={'amine_protonated':protonN,'O_deprotonated_1based':[i+1 for i in deprot],'H_atom_loss_site_1based':[i+1 for i in loss]};
      if key in seen:seen[key]['equivalent_site_assignments'].append(alias);continue
      for a in v.GetAtoms():a.SetAtomMapNum(a.GetIdx()+1)
      rec={'parent':name,'class':kind,'smiles':key,'mapped_smiles':Chem.MolToSmiles(v,isomericSmiles=True),'formula':rdMolDescriptors.CalcMolFormula(v),'charge':Chem.GetFormalCharge(v),'multiplicity':2 if kind=='radical_h_loss' else 1,'site_assignment':alias,'equivalent_site_assignments':[],'state_sha256':sha(key.encode()),'status':'structural candidate only; no computed microscopic population'};seen[key]=rec
     except Exception as ex:failures.append({'parent':name,'class':kind,'deprot':[i+1 for i in deprot],'loss':[i+1 for i in loss],'reason':type(ex).__name__})
 states.extend(seen.values());print(name,len(seen),flush=True)
 # Sample only one closed-shell parent microstate for conformational starting conformers: carboxylate acid or ammonium if present, not a pH assignment.
 sel=next((v for v in seen.values() if v['class']=='no_h_loss' and v['site_assignment']['amine_protonated'] and not v['site_assignment']['O_deprotonated_1based']),None) if amines else next((v for v in seen.values() if v['class']=='no_h_loss' and len(v['site_assignment']['O_deprotonated_1based'])==1 and sites[v['site_assignment']['O_deprotonated_1based'][0]-1]=='carboxylic acid'),None)
 if sel is None:sel=next(v for v in seen.values() if v['class']=='no_h_loss' and not v['site_assignment']['O_deprotonated_1based'] and not v['site_assignment']['amine_protonated'])
 m=Chem.AddHs(Chem.MolFromSmiles(sel['mapped_smiles']));params=AllChem.ETKDGv3();params.randomSeed=438071;params.numThreads=1;params.pruneRmsThresh=.35;ids=list(AllChem.EmbedMultipleConfs(m,12,params));props=AllChem.MMFFGetMoleculeProperties(m,mmffVariant='MMFF94s');ener=[]
 if props:
  for c in ids:
   ff=AllChem.MMFFGetMoleculeForceField(m,props,confId=c);status=ff.Minimize(maxIts=400);ener.append((ff.CalcEnergy(),c,status))
  keep=[]
  for en,c,st in sorted(ener):
   if st!=0:continue
   if all(rdMolAlign.GetBestRMS(m,m,prbId=c,refId=b[1])>.35 for b in keep):keep.append((en,c,st))
   if len(keep)==3:break
  if keep:
   for j,(en,c,st) in enumerate(keep):
    a=m.GetConformer(c).GetPositions();xyz=str(m.GetNumAtoms())+'\nRDKit ETKDGv3/MMFF94s gas conformer seed; not solution population\n'+'\n'.join(f'{molatom.GetSymbol()} {zz[0]:.8f} {zz[1]:.8f} {zz[2]:.8f}' for molatom,zz in zip(m.GetAtoms(),a))+'\n';confs.append({'parent':name,'state_sha256':sel['state_sha256'],'rank':j,'xyz':xyz,'xyz_sha256':sha(xyz.encode()),'MMFF94s_relative_kcal_mol':float(en-keep[0][0]),'sampled_conformers':len(ids),'charge':sel['charge'],'multiplicity':1,'selection':'RMSD >0.35 Å; one chosen microstate; ETKDG/MMFF only, no explicit water'})
 else:failures.append({'parent':name,'class':'closed_shell_conformer','reason':'MMFF parameters absent'})
archive={'schema':'bounded-oxygen-proton-microstate-enumeration-v1','method':'RDKit '+rdBase.rdkitVersion+' atom-mapped enumeration of parent phenolic and acid O deprotonations (at most two) and optional amine protonation for DA/LAC; one phenolic H-atom loss or adjacent two-H ortho-quinone oxidation candidate; exact formula/H count, charge, radical count and heavy connectivity checked; duplicate symmetry aliases retained; no microscopic pKa or inferred populations','parents':parents,'states':states,'conformer_seeds':confs,'rejected':failures,'source_cluster_data':'https://inquilinekea.github.io/dopamine-redox-chemistry/coffee-tea-dopamine-metabolites-data.json','caveat':'Only selected parent structures and an at-most-two-O-deprotonation enumeration. Not all tautomeric, resonance, protonated quinone, zwitterionic, hydration, stereochemical or redox species. Site labels map to the explicitly stored parent atom ordering, not protein/archived XYZ numbering. No pH populations. MMFF screened only closed-shell starting conformers.'}
b=json.dumps(archive,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode();(out/'microstate-enumeration-data.json').write_bytes(b);print('parents',len(parents),'states',len(states),'conformers',len(confs),'failures',len(failures),'sha256',sha(b),collections.Counter(s['class'] for s in states))
