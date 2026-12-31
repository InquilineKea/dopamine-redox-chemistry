import os,json,sys,time,hashlib,traceback
from pathlib import Path
import numpy as np
from pyscf import gto,dft,lib
import pyscf
out=Path(__file__).resolve().parent; source=out.parent/'round7'/'caffeate-ACSQ_O10-pose0-TS.json';j=json.load(open(source));r=j['result'];q=j['request']['charge'];mult=j['request']['multiplicity'];assert r['converged'] and r['n_imaginary']==1 and r['irc_bond_changes_match_request'] and r['reactant_side_n_imaginary']==r['product_side_n_imaginary']==0

def sha(b):return hashlib.sha256(b).hexdigest()
def parse(s):
 l=s.splitlines();n=int(l[0]);a=[z.split() for z in l[2:2+n]];return [z[0] for z in a],np.array([[float(t) for t in z[1:4]] for z in a])
def xyz(e,x):return str(len(e))+'\nmatched coordinates, Angstrom; no stationary claim\n'+'\n'.join(f'{a} {x:.9f} {y:.9f} {z:.9f}' for a,(x,y,z) in zip(e,x))+'\n'
e,x=parse(r['xyz']);raw_mode=r['imaginary_mode_xyz'];mode=np.array([[float(t) for t in l.split()[4:7]] for l in raw_mode.splitlines()[2:2+len(e)]]);mode/=np.linalg.norm(mode,axis=1).max();assert np.all(np.isfinite(mode));
# Start from exact registered learned-potential TS and its selected mode. Do not optimize or call it verified.
manifest={'schema':'independent-qc-pilot-v1','candidate':'caffeate-ACSQ_O10-pose0','source_url':'https://inquilinekea.github.io/dopamine-redox-chemistry/coffee-tea-dopamine-metabolites-data.json','source_commit':'76307d8e40023369b241508dbf9957079440edbb','source_archive_sha256':'b37b884d5f7e711cbc19357ead9eb0be913cecf2d9b674e7230003c8f529adca','candidate_xyz_sha256':sha(r['xyz'].encode()),'reactant_xyz_sha256':sha(r['reactant_side_xyz'].encode()),'product_xyz_sha256':sha(r['product_side_xyz'].encode()),'mode_sha256':sha(raw_mode.encode()),'charge':q,'multiplicity':mult,'active_bonds_0based':j['request']['active_bonds'],'method':'PySCF UKS PBE0/def2-SVP density fitting, grid level 2, gas and ddCOSMO eps78.4 fixed coordinates, no geometry optimization','software_version':pyscf.__version__,'SCF_convergence_Eh':1e-8,'max_cycle':80,'threads':3,'roles':{}}
roles={'TS':r['xyz'],'minus025':xyz(e,x-.025*mode),'plus025':xyz(e,x+.025*mode),'R':r['reactant_side_xyz'],'P':r['product_side_xyz']}
for label,s in roles.items():manifest['roles'][label]={'xyz':s,'sha256':sha(s.encode())}
(out/'input-manifest.json').write_text(json.dumps(manifest,indent=2)); (out/'mode.xyz').write_text(raw_mode)
lib.num_threads(3)

def run(label,solvent):
 p=out/f'{label}-{solvent}.json'
 if p.exists():return
 s=roles[label];E,C=parse(s);assert E==e
 d={'label':label,'environment':solvent,'input_xyz_sha256':sha(s.encode()),'charge':q,'multiplicity':mult,'method':manifest['method'],'software_version':pyscf.__version__,'threads':3,'start_utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())};start=time.time()
 try:
  mol=gto.M(atom=list(zip(E,C)),unit='Angstrom',basis='def2-svp',charge=q,spin=mult-1,verbose=0,max_memory=2800)
  mf=dft.UKS(mol).density_fit();mf.xc='pbe0';mf.grids.level=2;mf.conv_tol=1e-8;mf.max_cycle=80;mf.chkfile=str(out/(label+'-'+solvent+'.chk'))
  if solvent=='water':mf=mf.ddCOSMO();mf.with_solvent.eps=78.4
  en=mf.kernel();d.update(energy_Eh=float(en),scf_converged=bool(mf.converged),n_basis=mol.nao_nr(),S2=float(mf.spin_square()[0]));print(label,solvent,'SCF',d['scf_converged'],en,flush=True)
  if not mf.converged:raise RuntimeError('SCF did not converge; do not claim gradient')
  dm=mf.make_rdm1();S=mol.intor_symmetric('int1e_ovlp');pops=np.diag((dm[0]-dm[1])@S);d['mulliken_atomic_spin']=[float(pops[b[2]:b[3]].sum()) for b in mol.aoslice_by_atom()]
  # Analytic gradient at candidate saddle only. Off-center samples audit local curvature without pretending full Hessian.
  if label=='TS':
   grad=mf.nuc_grad_method();
   if hasattr(grad,'grid_response'):grad.grid_response=True
   g=np.array(grad.kernel());d['gradient_Eh_per_bohr']=g.tolist();d['max_force_eV_A']=float(np.linalg.norm(g,axis=1).max()*51.4220674763);u=mode/np.linalg.norm(mode);d['gradient_along_unit_mode_Eh_bohr']=float(np.sum(g*u));d['orthogonal_gradient_norm_Eh_bohr']=float(np.linalg.norm(g-np.sum(g*u)*u)); print(label,solvent,'force',d['max_force_eV_A'],flush=True)
 except Exception as ex:d['error']=type(ex).__name__+': '+str(ex)[:200]
 d['elapsed_s']=time.time()-start;p.write_text(json.dumps(d,indent=2));print('saved',p.name,d.get('elapsed_s'),flush=True)
# Six fixed points plus two endpoint checks, sequential, ≤ 3 CPU threads. A nonstationary candidate stops full-Hessian escalation.
for env in ['gas','water']:
 for label in ['TS','minus025','plus025','R','P']:
  if time.time()-os.stat(out/'input-manifest.json').st_mtime>5400:print('90 minute cap reached, leaving remaining points unattempted',flush=True);sys.exit(0)
  run(label,env)
