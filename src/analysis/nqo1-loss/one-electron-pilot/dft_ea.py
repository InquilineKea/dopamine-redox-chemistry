from pathlib import Path
import json,sys,time,os
from pyscf import gto,dft,solvent,lib
lib.num_threads(2)
tag,method,geo,charge=sys.argv[1:]; q=int(charge); xyz=Path(tag+'/'+geo+'/xtbopt.xyz').read_text().splitlines()[2:]; t=time.time()
m=gto.M(atom='\n'.join(xyz),basis='def2-svpd',charge=q,spin=abs(q),unit='Angstrom',verbose=3,max_memory=590)
mf=(dft.RKS(m) if q==0 else dft.UKS(m)).density_fit()
mf.xc={'r2SCAN':'MGGA_X_R2SCAN,MGGA_C_R2SCAN','PBE0':'PBE0'}[method]
mf.grids.level=2;mf.grids.prune=dft.gen_grid.nwchem_prune
mf=solvent.PCM(mf);mf.with_solvent.method='C-PCM';mf.with_solvent.eps=78.3553;mf.with_solvent.lebedev_order=17
mf.max_cycle=55;mf.conv_tol=2e-8
key=f'{tag}_{method}_{geo}_{q}';mf.chkfile='run/'+key+'.chk'
e=mf.kernel()
if not mf.converged:raise RuntimeError(f'Unconverged {key} {e}')
s2=float(mf.spin_square()[0]) if q else 0.
out=dict(tag=tag,method=method,geometry=geo,charge=q,energy_Eh=float(e),S2=s2,ao=m.nao_nr(),scf_cycles=mf.cycles,s_seconds=time.time()-t,spin_density_Mulliken=None)
if q:
 dm=mf.make_rdm1(); ov=mf.get_ovlp(); parts=((dm[0]-dm[1])@ov).diagonal();out['spin_density_Mulliken']=[float(sum(parts[a:b])) for _,_,a,b in m.aoslice_by_atom()]
Path('run/'+key+'.json').write_text(json.dumps(out,indent=2))
print('ACCEPTED '+json.dumps(out),flush=True)

