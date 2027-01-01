import json,urllib.request,urllib.parse,concurrent.futures,hashlib
from rdkit import Chem
from rdkit.Chem import Descriptors,Crippen,rdMolDescriptors,Draw,AllChem
from pathlib import Path
names=[('N-Acetyl-L-cysteine','free thiol, carboxylate','direct quinone capture / GSH support','https://pubmed.ncbi.nlm.nih.gov/18569015/'),('N-Acetyl-L-cysteine ethyl ester','free thiol, ester','direct capture distinct from hydrolysis to NAC/Cys and GSH','https://pubmed.ncbi.nlm.nih.gov/23000913/'),('Allyl mercaptan','free thiol','direct H transfer or capture hypothesis',''),('Diallyl sulfide','thioether','different oxidation chemistry; no free S-H','https://pmc.ncbi.nlm.nih.gov/articles/PMC2084282/'),('Diallyl disulfide','disulfide','thiol exchange; GSH-dependent sulfur chemistry','https://pmc.ncbi.nlm.nih.gov/articles/PMC2084282/'),('Diallyl trisulfide','trisulfide','GSH-dependent sulfur and persulfide chemistry','https://pmc.ncbi.nlm.nih.gov/articles/PMC2084282/'),('Allicin','thiosulfinate','thiol-reactive competitor, can deplete GSH','https://pubmed.ncbi.nlm.nih.gov/11118647/'),('Alliin','sulfoxide amino acid','precursor; not free S-H','https://pubmed.ncbi.nlm.nih.gov/20133026/'),('S-Allyl-L-cysteine','thioether amino acid','different sulfur chemistry, no free S-H',''),('S-Allylmercaptocysteine','mixed disulfide','thiol exchange, protein thiol modification','https://pubmed.ncbi.nlm.nih.gov/11118647/'),('Allyl methyl sulfide','thioether','small sulfur oxidation comparator','https://pmc.ncbi.nlm.nih.gov/articles/PMC2084282/'),('Dihydrolipoic acid','dithiol','terminal S-H model donor and oxidized disulfide fate','https://pubmed.ncbi.nlm.nih.gov/8673022/'),('Lipoic acid','cyclic disulfide','oxidized dithiol comparator',''),('Glutathione','peptide thiol','GSTM2 reference; reactive conjugates possible','https://pubmed.ncbi.nlm.nih.gov/9038184/'),('L-Cysteine','aminothiol','regioselectivity and product-fate comparison','https://pubmed.ncbi.nlm.nih.gov/7909337/')]
def fetch(v):
 name,cls,hyp,src=v;url='https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/'+(('cid/'+str({'Diallyl trisulfide':16315,'S-Allyl-L-cysteine':9793905,'Allyl methyl sulfide':66282}[name])) if name in {'Diallyl trisulfide','S-Allyl-L-cysteine','Allyl methyl sulfide'} else 'name/'+urllib.parse.quote(name,safe=''))+'/property/IsomericSMILES,InChIKey,MolecularFormula,MolecularWeight/JSON';r={'name':name,'class':cls,'hypothesis':hyp,'source':src,'url':url}
 try:
  with urllib.request.urlopen(url,timeout=15) as f:raw=f.read()
  p=json.loads(raw)['PropertyTable']['Properties'][0];m=Chem.MolFromSmiles(p.get('SMILES') or p.get('IsomericSMILES'));assert m is not None
  smi=Chem.MolToSmiles(m);m=Chem.MolFromSmiles(smi)
  r.update(cid=p['CID'],smiles=smi,inchikey=p['InChIKey'],formula=rdMolDescriptors.CalcMolFormula(m),mw=round(Descriptors.MolWt(m),3),logp=round(Crippen.MolLogP(m),3),tpsa=round(rdMolDescriptors.CalcTPSA(m),2),free_SH=[a.GetIdx() for a in m.GetAtoms() if a.GetSymbol()=='S' and a.GetTotalNumHs()>0],svg=Draw.MolsToGridImage([m],molsPerRow=1,subImgSize=(300,210),useSVG=True),response_sha256=hashlib.sha256(raw).hexdigest(),status='verified')
 except Exception as e:r.update(status='unresolved',error=str(e))
 return r
cache={r['name']:r for r in json.load(open('sulfur-library.json')) if r['status']=='verified'} if Path('sulfur-library.json').exists() else {}
rows=[cache.get(v[0]) or fetch(v) for v in names]
Path('sulfur-library.json').write_text(json.dumps(rows,indent=2));print('verified',sum(r['status']=='verified' for r in rows),'of',len(rows),[(r['name'],r['status']) for r in rows if r['status']!='verified'])
# Generate explicit matched parent microstate conformer; use prior DHLA exact input rather than re-embed.
prior=json.load(open('../round9/pilot-inputs.json'));dhla=next(x for x in prior if x['name']=='Dihydrolipoic acid');D=[dhla]
for name in ['N-Acetyl-L-cysteine','N-Acetyl-L-cysteine ethyl ester','Allyl mercaptan']:
 r=next(x for x in rows if x['name']==name)
 if r['status']!='verified':continue
 m=Chem.MolFromSmiles(r['smiles'])
 if name=='N-Acetyl-L-cysteine':
  acid=m.GetSubstructMatch(Chem.MolFromSmarts('C(=O)[OH]'));assert acid;at=m.GetAtomWithIdx(acid[2]);at.SetFormalCharge(-1);at.SetNumExplicitHs(0);at.SetNoImplicit(True);Chem.SanitizeMol(m)
 sh=[a.GetIdx() for a in m.GetAtoms() if a.GetSymbol()=='S' and a.GetTotalNumHs()==1];assert len(sh)==1;site=sh[0];smi=Chem.MolToSmiles(m,canonical=False);m=Chem.AddHs(m);params=AllChem.ETKDGv3();params.randomSeed=12031;params.numThreads=1;ids=list(AllChem.EmbedMultipleConfs(m,numConfs=4,params=params));assert ids
 if AllChem.MMFFHasAllMoleculeParams(m):res=AllChem.MMFFOptimizeMoleculeConfs(m,numThreads=1,maxIters=500,mmffVariant='MMFF94s');method='MMFF94s'
 else:res=AllChem.UFFOptimizeMoleculeConfs(m,numThreads=1,maxIters=500);method='UFF'
 good=[(float(e),int(i)) for i,(st,e) in zip(ids,res) if st==0];assert good
 conf=m.GetConformer(min(good)[1]);h=next(a.GetIdx() for a in m.GetAtomWithIdx(site).GetNeighbors() if a.GetAtomicNum()==1);xyz=str(m.GetNumAtoms())+'\n'+name+'; specified parent state\n'+''.join(f'{a.GetSymbol()} {conf.GetAtomPosition(a.GetIdx()).x:.9f} {conf.GetAtomPosition(a.GetIdx()).y:.9f} {conf.GetAtomPosition(a.GetIdx()).z:.9f}\n' for a in m.GetAtoms())
 D.append({'name':name,'microstate_smiles':smi,'donor_atom':site,'removed_h_atom':h,'source_cid':r['cid'],'geometry_method':method,'roles':[{'role':'parent','xyz':xyz,'charge':Chem.GetFormalCharge(m),'multiplicity':1,'sha256':hashlib.sha256(xyz.encode()).hexdigest()}]})
Path('sulfur-donors.json').write_text(json.dumps(D,indent=2));print('direct donors',[r['name'] for r in D])
