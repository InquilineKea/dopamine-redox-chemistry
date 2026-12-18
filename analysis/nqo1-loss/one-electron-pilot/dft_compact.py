from pathlib import Path
import json,sys,time,os
from pyscf import gto,dft,solvent,lib
lib.num_threads(2)
tag,method,geo,charge=sys.argv[1:]; q=int(charge); xyz=Path(tag+'/'+geo+'/xtbopt.xyz').read_text().splitlines()[2:]; t=time.time()
m=gto.M(atom='\n'.join(xyz),basis='6-31+g',charge=q,spin=abs(q),unit='Angstrom',verbose=4,max_memory=230)
mf=(dft.RKS(m) if q==0 else dft.UKS(m)).density_fit()
mf.xc={'r2SCAN':'MGGA_X_R2SCAN,MGGA_C_R2SCAN','PBE0':'PBE0','PBE':'PBE'}[method]
mf.grids.level=0;mf.grids.prune=dft.gen_grid.nwchem_prune
mf.max_cycle=55;mf.conv_tol=2e-7
key=f'{tag}_{method}_{geo}_{q}';mf.chkfile='compact/'+key+'.chk'
e=mf.kernel()
if not mf.converged:raise RuntimeError(f'Unconverged {key} {e}')
s2=float(mf.spin_square()[0]) if q else 0.
out=dict(tag=tag,method=method,geometry=geo,charge=q,energy_Eh=float(e),S2=s2,ao=m.nao_nr(),scf_cycles=mf.cycles,s_seconds=time.time()-t,spin_density_Mulliken=None)
if q:
 dm=mf.make_rdm1(); ov=mf.get_ovlp(); parts=((dm[0]-dm[1])@ov).diagonal();out['spin_density_Mulliken']=[float(sum(parts[a:b])) for _,_,a,b in m.aoslice_by_atom()]
Path('compact/'+key+'.json').write_text(json.dumps(out,indent=2))
print('ACCEPTED '+json.dumps(out),flush=True)

