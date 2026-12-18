from rdkit import Chem
from rdkit.Chem import AllChem,rdMolDescriptors
import subprocess,os,re,pathlib,concurrent.futures,json,math
cases={'DA':('NCCc1ccc(O)c(O)c1',0),'DOQ':('NCCC1=CC(=O)C(=O)C=C1',0),'LEUCO':('Oc1cc2c(cc1O)CCN2',0),'AC':('C1CNC2=CC(=O)C(=O)C=C21',0),'DAH':('[NH3+]CCc1ccc(O)c(O)c1',1),'DOQH':('[NH3+]CCC1=CC(=O)C(=O)C=C1',1)}
env=dict(os.environ,OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',OMP_STACKSIZE='32M')
def xtb(d,xyz,options,q,name):
 with open(d/(name+'.log'),'w') as fo:
  p=subprocess.run(['xtb',xyz,'--gfn','2','--alpb','water','--chrg',str(q),'--uhf','0','--parallel','1',*options],cwd=d,env=env,stdout=fo,stderr=subprocess.STDOUT,timeout=36)
 return p.returncode,(d/(name+'.log')).read_text()
def run(kv):
 tag,(sm,q)=kv
 root=pathlib.Path(tag).resolve(); root.mkdir()
 m=Chem.AddHs(Chem.MolFromSmiles(sm)); p=AllChem.ETKDGv3();p.randomSeed=731;p.pruneRmsThresh=.23;p.numThreads=1;p.useRandomCoords=True
 ids=list(AllChem.EmbedMultipleConfs(m,12,p))
 scores=AllChem.MMFFOptimizeMoleculeConfs(m,numThreads=1,maxIters=400,mmffVariant='MMFF94s')
 good=[]
 for j in sorted(range(len(ids)),key=lambda j:scores[j][1])[:4]:
  d=root/str(j);d.mkdir();Chem.MolToXYZFile(m,str(d/'input.xyz'),confId=ids[j])
  try:
   code,log=xtb(d,'input.xyz',['--opt','verytight'],q,'opt'); opt=d/'xtbopt.xyz'
   if code or 'GEOMETRY OPTIMIZATION CONVERGED' not in log or not opt.exists():continue
   xyz=opt.read_text(); E=float(re.search(r'energy:\s*([-\d.]+)',xyz.splitlines()[1],re.I)[1])
   good.append((E,d))
  except Exception as e: print(tag,j,repr(e),flush=True)
 if not good: return dict(tag=tag,error='no optimized poses',formula=rdMolDescriptors.CalcMolFormula(m))
 good.sort()
 # Evaluate Hessian for the lowest and first geometrically distinct optimized minima.
 # The first only is reported; alternate optimized energies bracket sampled basin diversity.
 E,d=good[0]; code,log=xtb(d,'xtbopt.xyz',['--hess'],q,'hess')
 vc=d/'vibspectrum'
 vals=[]
 if vc.exists():
  for line in vc.read_text().splitlines():
   x=line.split()
   if len(x)>=3 and x[0].isdigit():
    try: vals.append(float(x[1] if len(x)==4 else x[2]))
    except ValueError:
     try: vals.append(float(x[1]))
     except: pass
 # Extract all signed frequencies canonically from g98.out Frequency lines.
 g=d/'g98.out'
 if g.exists():
  vals=[float(x) for line in g.read_text().splitlines() if 'Frequencies --' in line for x in line.split('--',1)[1].split()]
 freqs=[x for x in vals if x>0.1];bins=[0,100,300,800,1200,1800,2800,4500]
 return dict(tag=tag,formula=rdMolDescriptors.CalcMolFormula(m),q=q,n=m.GetNumAtoms(),starts=len(ids),completed=len(good),energies_kcal=[round((e-E)*627.509,4) for e,_ in good],code=code,imag=[x for x in vals if x<-.1],zeros=sum(abs(x)<=.1 for x in vals),total=len(vals),bins=[sum(lo<x<=hi for x in freqs) for lo,hi in zip(bins,bins[1:])],low=freqs[:9],region=[x for x in freqs if 1490<=x<=1870],hi=[x for x in freqs if x>=2750],xyz=(d/'xtbopt.xyz').read_text(),freqs=vals,g98=str(g))
with concurrent.futures.ThreadPoolExecutor(2) as p:
 futs={p.submit(run,x):x[0] for x in cases.items()}
 for f in concurrent.futures.as_completed(futs):
  try:
   out=f.result();pathlib.Path(out['tag']+'.json').write_text(json.dumps(out));print(json.dumps({k:v for k,v in out.items() if k not in {'xyz','freqs','g98'}}),flush=True)
  except Exception as e:print(futs[f],repr(e),flush=True)
