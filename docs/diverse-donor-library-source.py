import json,urllib.request,urllib.parse,concurrent.futures,time,hashlib
from rdkit import Chem,DataStructs
from rdkit.Chem import Descriptors,Crippen,rdMolDescriptors,rdFingerprintGenerator,Draw
from rdkit.Chem.Scaffolds import MurckoScaffold
names=[
("Ascorbic acid","enediol lactone","direct reduction benchmark","https://pubs.acs.org/doi/10.1021/jp0010738"),
("Caffeic acid","catechol acid","prior campaign comparator",""),
("Gallic acid","pyrogallol acid","prior campaign comparator",""),
("Ferulic acid","methoxyphenol acid","prior campaign comparator",""),
("Hydroxytyrosol","catechol alcohol","olive phenolic; compare tyrosol","https://www.sciencedirect.com/science/article/pii/S0969806X26008595"),
("Tyrosol","monophenol alcohol","matched noncatechol control","https://www.sciencedirect.com/science/article/pii/S0969806X26008595"),
("Sesamol","benzodioxole phenol","distinct phenoxyl radical; product cleavage liability","https://pubmed.ncbi.nlm.nih.gov/7972369/"),
("Trolox","chromanol phenol","water-soluble vitamin E model, not tissue efficacy",""),
("alpha-Tocopherol","chromanol lipid","membrane compartment comparator",""),
("Sinapic acid","dimethoxyphenol acid","electron donating methoxy contrast",""),
("Syringic acid","dimethoxyphenol acid","shorter acid contrast",""),
("Vanillic acid","methoxyphenol acid","one methoxy contrast",""),
("Ellagic acid","polycyclic phenolic lactone","solubility and oxidation liability",""),
("Curcumin","phenolic diketone","tautomer and electrophile confound",""),
("Resveratrol","stilbene phenol","separate mono-phenolic sites",""),
("Piceatannol","catechol stilbene","matched catechol vs resveratrol",""),
("Uric acid","purine trione","urate radical and conditional prooxidation","https://pubmed.ncbi.nlm.nih.gov/2828349/"),
("Xanthine","purine dione","related purine comparator, not presumed antioxidant",""),
("L-Ergothioneine","imidazole thione betaine","distinct sulfur redox/metal interaction","https://pubmed.ncbi.nlm.nih.gov/21047085/"),
("L-Cysteine","aminothiol","capture/reactive product benchmark","https://pubmed.ncbi.nlm.nih.gov/7909337/"),
("N-Acetyl-L-cysteine","amidothiol","prior capture benchmark",""),
("Glutathione","peptide thiol","GSTM2 product benchmark, nonenzymatic fate uncertain","https://pubmed.ncbi.nlm.nih.gov/20721623/"),
("Dihydrolipoic acid","aliphatic dithiol","two thiols; disulfide product and adduct risks","https://pubmed.ncbi.nlm.nih.gov/8673022/"),
("Lipoic acid","cyclic disulfide","oxidized pair comparator",""),
("Cysteamine","aminothiol","size and amine control; not clinical recommendation",""),
("Hypotaurine","sulfinate","distinct sulfur oxidation chemistry, candidate only",""),
("Taurine","sulfonate","oxidized sulfur control, not H donor assumed",""),
("L-Tryptophan","indole amino acid","indole electron donation comparison",""),
("Melatonin","indole amide","indole oxidation/fate hypothesis",""),
("L-Tyrosine","phenolic amino acid","phenol donor and dityrosine liability",""),
("3-Hydroxyanthranilic acid","aminophenol acid","prooxidant comparator; oxygen creates quinone/dimers","https://pubmed.ncbi.nlm.nih.gov/2162210/"),
("Anthranilic acid","aniline acid","matched OH-deletion control","https://pubmed.ncbi.nlm.nih.gov/25892823/"),
("Tetrahydrobiopterin","reduced pterin","negative liability control: dopamine-dependent toxicity","https://pubmed.ncbi.nlm.nih.gov/12807434/"),
("NADH","dihydronicotinamide cofactor","hydride/cofactor route, not ordinary HAT",""),
("Dopamine","catechol amine","substrate/self-redox control not rescue lead",""),
("Phenol","simple phenol","minimal scaffold control",""),
("Catechol","simple catechol","o-quinone forming control",""),
("Hydroquinone","para diphenol","redox cycling control",""),
("3,4-Dimethoxyphenol","methoxyphenol","matched sesamol radical comparator","https://pubmed.ncbi.nlm.nih.gov/7972369/"),
("2-Mercaptoimidazole","imidazole thione/thiol","small thione tautomer comparator, not therapeutic lead",""),
]
def fetch(row):
 name,family,role,source=row
 url="https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/"+("cid/"+str({"Trolox":40634,"Xanthine":1188,"L-Ergothioneine":5351619}[name]) if name in {"Trolox","Xanthine","L-Ergothioneine"} else "name/"+urllib.parse.quote(name,safe=""))+"/property/CanonicalSMILES,IsomericSMILES,InChIKey,MolecularFormula,MolecularWeight/JSON"
 rec={"name":name,"family":family,"role":role,"evidence_url":source,"pubchem_api":url}
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"LighthouseResearch/1.0"}),timeout=15) as f: raw=f.read()
  props=json.loads(raw)["PropertyTable"]["Properties"]; p=props[0]; smi=p.get("SMILES") or p.get("IsomericSMILES") or p.get("ConnectivitySMILES") or p.get("CanonicalSMILES")
  m=Chem.MolFromSmiles(smi); assert m is not None
  rec.update(cid=p["CID"],smiles=Chem.MolToSmiles(m),inchikey=p["InChIKey"],formula=rdMolDescriptors.CalcMolFormula(m),mw=round(Descriptors.MolWt(m),3),logp=round(Crippen.MolLogP(m),3),tpsa=round(rdMolDescriptors.CalcTPSA(m),2),charge=Chem.GetFormalCharge(m),hbd=rdMolDescriptors.CalcNumHBD(m),hba=rdMolDescriptors.CalcNumHBA(m),scaffold=Chem.MolToSmiles(MurckoScaffold.GetScaffoldForMol(m)),response_sha256=hashlib.sha256(raw).hexdigest(),pubchem_matches=len(props),status="verified PubChem structure")
  mh=Chem.AddHs(m); rec["hetero_h_sites"]=[{"index":a.GetIdx(),"element":a.GetSymbol(),"H_count":sum(n.GetAtomicNum()==1 for n in a.GetNeighbors())} for a in mh.GetAtoms() if a.GetAtomicNum() in [7,8,16] and any(n.GetAtomicNum()==1 for n in a.GetNeighbors())]
  rec["warning_motifs"]=[label for label,pat in [("catechol","c1c(O)c(O)ccc1"),("thiol","[S;H1]"),("carboxylic acid","C(=O)[OH]"),("thione","C=S"),("quinone","O=C1C=CC(=O)C=C1")] if m.HasSubstructMatch(Chem.MolFromSmarts(pat))]
  rec["svg"]=Draw.MolsToGridImage([m],molsPerRow=1,subImgSize=(300,210),useSVG=True)
 except Exception as e: rec.update(status="unresolved",error=str(e))
 return rec
cache={r["name"]:r for r in json.load(open("donor-screen.json"))["records"] if r.get("smiles")} if __import__("os").path.exists("donor-screen.json") else {}
records=[cache.get(row[0]) or fetch(row) for row in names]
for r in records:
 if not r.get("smiles"): continue
 m=Chem.AddHs(Chem.MolFromSmiles(r["smiles"])); r["hetero_h_sites"]=[{"index":a.GetIdx(),"element":a.GetSymbol(),"H_count":sum(n.GetAtomicNum()==1 for n in a.GetNeighbors())} for a in m.GetAtoms() if a.GetAtomicNum() in [7,8,16] and any(n.GetAtomicNum()==1 for n in a.GetNeighbors())]
 r["site_index_convention"]="zero-based canonical SMILES RDKit atom order before adding H"
good=[r for r in records if "smiles" in r]
gen=rdFingerprintGenerator.GetMorganGenerator(radius=2,fpSize=2048)
fps=[gen.GetFingerprint(Chem.MolFromSmiles(r["smiles"])) for r in good]
for i,r in enumerate(good):
 refs=[(DataStructs.TanimotoSimilarity(fps[i],fp),good[j]["name"]) for j,fp in enumerate(fps) if good[j]["name"] in {"Ascorbic acid","Caffeic acid","Gallic acid","Ferulic acid"} and j!=i]
 r["nearest_prior"]=sorted(refs,reverse=True)[0] if refs else None
 r["nearest_other"]=max((DataStructs.TanimotoSimilarity(fps[i],fp),good[j]["name"]) for j,fp in enumerate(fps) if j!=i)
matrix=[[round(DataStructs.TanimotoSimilarity(a,b),4) for b in fps] for a in fps]
selected=[]
# Mechanism-stratified first, followed by maximin diversity to distinguish contrast from predicted potency.
eligible=[i for i,r in enumerate(good) if r["name"] not in {"NADH","Dopamine","Tetrahydrobiopterin","3-Hydroxyanthranilic acid","Hydroquinone","Catechol","Phenol","Taurine","Anthranilic acid","Lipoic acid","Xanthine","alpha-Tocopherol"}]
for name in ["Ascorbic acid","Sesamol","Uric acid","L-Ergothioneine","Dihydrolipoic acid","L-Tryptophan","Hydroxytyrosol","Trolox"]:
 for i,r in enumerate(good):
  if r["name"]==name and i not in selected: selected.append(i)
while len(selected)<min(12,len(eligible)):
 i=max((i for i in eligible if i not in selected),key=lambda i:min(1-matrix[i][j] for j in selected))
 selected.append(i)
out={"method":"PubChem PUG REST structure; RDKit Morgan radius 2, 2048 bits; maximin after preselected mechanism anchors. No potency model.", "records":records,"matrix_order":[r["name"] for r in good],"tanimoto_matrix":matrix,"selected":[good[i]["name"] for i in selected]}
open("donor-screen.json","w").write(json.dumps(out,indent=2))
print("verified",len(good),"of",len(records),"selected",out["selected"]);print("unresolved",[(r["name"],r.get("error")) for r in records if "smiles" not in r])
