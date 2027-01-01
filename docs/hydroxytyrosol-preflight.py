import json,hashlib,time,numpy as np
from pathlib import Path
from pyscf import gto,dft
import pyscf
src=json.load(open('../round11/06-TS.json'));r=src['result'];req=src['request'];assert r['converged'] and r['irc_bond_changes_match_request'] and r['n_imaginary']==1 and r['reactant_side_n_imaginary']==r['product_side_n_imaginary']==0
xyz=r['xyz'];h=hashlib.sha256(xyz.encode()).hexdigest();q=req['charge'];mult=req['multiplicity'];m={'label':'hydroxytyrosol-DOPAL-SQ model saddle','source_url':'https://inquilinekea.github.io/dopamine-redox-chemistry/diverse-donor-relaxation-data.json','source_data_sha256':'90ba72eea8579d297fd54dc580a753e2339e66741339e6bbd7bb21bca6704fab','xyz':xyz,'geometry_sha256':h,'charge':q,'multiplicity':mult,'active_bonds':req['active_bonds'],'model_barrier_kcal_mol':r['barrier_kcal_mol'],'model_imag_cm1':r['imaginary_cm1'],'method':'PBE0/def2-SVP density-fit UKS; grid level 2; gas and ddCOSMO eps78.4; fixed candidate geometry; analytic gradient only','pyscf_version':pyscf.__version__,'SCF_conv_Eh':1e-8}
Path('hydroxy-input.json').write_text(json.dumps(m,indent=2));start=time.monotonic()
for env in ['gas','water']:
 if time.monotonic()-start>3600:break
 p=Path('hydroxy-'+env+'.json');assert not p.exists()
 t=time.monotonic();o={'environment':env,'geometry_sha256':h,'method':m['method']}
 try:
  mol=gto.M(atom='\n'.join(xyz.splitlines()[2:]),unit='Angstrom',basis='def2-svp',charge=q,spin=mult-1,verbose=0,max_memory=2200)
  mf=dft.UKS(mol).density_fit();mf.xc='PBE0';mf.grids.level=2;mf.conv_tol=1e-8;mf.max_cycle=100;mf.chkfile='hydroxy-'+env+'.chk'
  if env=='water':mf=mf.ddCOSMO();mf.with_solvent.eps=78.4
  E=mf.kernel();o.update(energy_Eh=float(E),converged=bool(mf.converged),S2=float(mf.spin_square()[0]),n_basis=mol.nao_nr())
  if mf.converged:
   dm=mf.make_rdm1();S=mol.intor_symmetric('int1e_ovlp');pops=np.diag((dm[0]-dm[1])@S);o['mulliken_atomic_spin']=[float(pops[b[2]:b[3]].sum()) for b in mol.aoslice_by_atom()]
   grad=mf.nuc_grad_method()
   if hasattr(grad,'grid_response'):grad.grid_response=True
   g=np.array(grad.kernel());o['gradient_Eh_bohr']=g.tolist();o['max_force_eV_A']=float(np.linalg.norm(g,axis=1).max()*51.4220674763)
 except Exception as exc:o['error']=type(exc).__name__+': '+str(exc)[:200]
 o['wall_s']=time.monotonic()-t;p.write_text(json.dumps(o,indent=2));print(env,o.get('converged'),o.get('max_force_eV_A'),flush=True)
