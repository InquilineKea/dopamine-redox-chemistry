import os,subprocess,json
from rdkit import Chem
from rdkit.Chem import AllChem,rdMolDescriptors
cases={
'AC':'C1CNC2=CC(=O)C(=O)C=C21',
'C4_SMe':'C1CNC2=CC(=O)C(=O)C(SC)=C21',
'C7_SMe':'C1CNC2=C(SC)C(=O)C(=O)C=C21',
'C4_Me':'C1CNC2=CC(=O)C(=O)C(C)=C21'}
out={}
for tag,s in cases.items():
 m=Chem.AddHs(Chem.MolFromSmiles(s));i=AllChem.EmbedMolecule(m,randomSeed=2771);assert i>=0
 AllChem.MMFFOptimizeMolecule(m,maxIters=400)
 d=os.path.abspath(tag);os.mkdir(d);Chem.MolToXYZFile(m,d+'/seed.xyz')
 env=dict(os.environ,OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
 row={'smiles':s,'formula':rdMolDescriptors.CalcMolFormula(m)}
 for charge,n in ((0,'neutral'),(-1,'anion')):
  sub=d+'/'+n;os.mkdir(sub);src=d+'/seed.xyz' if not charge else d+'/neutral/xtbopt.xyz'
  with open(sub+'/xtb.log','w') as f:
   p=subprocess.run(['xtb',src,'--gfn','2','--alpb','water','--chrg',str(charge),'--uhf',str(-charge),'--parallel','1','--opt','verytight'],cwd=sub,env=env,stdout=f,stderr=subprocess.STDOUT,timeout=24)
  logfile=open(sub+'/xtb.log').read()
  if p.returncode or 'GEOMETRY OPTIMIZATION CONVERGED' not in logfile:raise RuntimeError(tag+' '+n)
  row[n]=open(sub+'/xtbopt.xyz').read()
 out[tag]=row
print(json.dumps(out))
