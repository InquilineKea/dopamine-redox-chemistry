"""Resource-limited exploratory COACH with explicit numerical settings. Never compare mixed profiles."""
import argparse,hashlib,json,time,sys,os
from pathlib import Path
import numpy as np
import coach_pyscf as c
from pyscf import dft,gto,lib,scf
lib.num_threads(int(os.environ.get('OMP_NUM_THREADS','2')))
D=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('tag');p.add_argument('xyz');p.add_argument('charge',type=int);p.add_argument('spin',type=int);p.add_argument('--basis',default='6-31+g*');p.add_argument('--method',default='COACH');p.add_argument('--medium',choices=['gas','water'],default='gas')
p.add_argument('--tightcap',action='store_true');p.add_argument('--grid',default='35,110');p.add_argument('--nlcgrid',default='20,50');p.add_argument('--guess');p.add_argument('--max-cycle',type=int,default=50);p.add_argument('--direct',action='store_true')
a=p.parse_args();rg,ag=map(int,a.grid.split(','));nr,na=map(int,a.nlcgrid.split(','))
key=f'{a.tag}_{a.method}_{a.basis}_{a.medium}_{rg}x{ag}_nlc{nr}x{na}_{"direct" if a.direct else "DF"}'
if a.tightcap:key+='_cap'
out=D/'results'/f'{key}.json'
if out.exists() and json.loads(out.read_text()).get('converged'):print('SKIP',key);sys.exit()
raw=Path(a.xyz).read_bytes();lines=raw.decode().splitlines();n=int(lines[0]);atoms=[' '.join(x.split()[:4]) for x in lines[2:2+n]]
inp=D/'inputs'/f'{key}.xyz'
inp.write_text(f'{n}\ncharge={a.charge},multiplicity={a.spin+1},basis={a.basis},xc_grid={rg:06d}{ag:06d},conv_tol=1e-7,max_cycle={a.max_cycle}\n'+'\n'.join(atoms)+'\n')
t=time.monotonic()
if a.method=='COACH':
    job,mf=c.build_coach_mf(inp,verbose=4,restricted=(a.spin==0))
else:
    mol=gto.M(atom='\n'.join(atoms),unit='Angstrom',basis=a.basis,charge=a.charge,spin=a.spin,verbose=4)
    mf=dft.UKS(mol) if a.spin else dft.RKS(mol);mf.xc=a.method
    mf.grids.atom_grid=(rg,ag);mf.grids.prune=None
mf.mol.max_memory=310;mf.max_memory=310
if not a.direct:mf=mf.density_fit(auxbasis='def2-universal-jkfit')
mf.nlcgrids.atom_grid=(nr,na);mf.nlcgrids.prune=None if a.tightcap else dft.gen_grid.sg1_prune
if a.method=='COACH':
    # Check custom numerical integrator survived DF wrapper.
    assert abs(mf._numint.rsh_coeff(mf.xc)[0]-c.OMEGA)<1e-9
    assert mf._numint.nlc_coeff(mf.xc)==(((c.VV10_B,c.VV10_C),1.0),)
if a.medium=='water':
    mf=mf.ddCOSMO();mf.with_solvent.eps=78.3553;mf.with_solvent.lebedev_order=7;mf.with_solvent.lmax=4
    if a.tightcap:mf.with_solvent.grids.atom_grid=(20,50);mf.with_solvent.grids.prune=None
mf.conv_tol=1e-7;mf.conv_tol_grad=3e-4;mf.max_cycle=a.max_cycle;mf.diis_space=6
mf.chkfile=str(D/'results'/f'{key}.chk')
dm0=None
if a.guess:
    try:dm0=(scf.uhf.init_guess_by_chkfile if a.spin else scf.hf.init_guess_by_chkfile)(mf.mol,a.guess)
    except Exception as ex:print('GUESS FAILED',repr(ex))
print('START',key,'nao',mf.mol.nao_nr(),flush=True)
energy=float(mf.kernel(dm0=dm0));d4=c.d4_atm_energy(mf.mol) if a.method=='COACH' else 0.
r=dict(tag=a.tag,method=a.method,basis=a.basis,medium=a.medium,grid=[rg,ag],nlcgrid=[nr,na],df=not a.direct,charge=a.charge,spin=a.spin,geometry=str(a.xyz),geometry_sha256=hashlib.sha256(raw).hexdigest(),nao=mf.mol.nao_nr(),electron_count=mf.mol.nelectron,energy_Eh=energy+d4,scf_Eh=energy,D4_ATM_Eh=d4,converged=bool(mf.converged),S2=float(mf.spin_square()[0]) if a.spin else 0.,wall_s=time.monotonic()-t,cycles=int(mf.cycles),source_commit=(D/'source/COMMIT').read_text().strip(),tightcap=a.tightcap,numerical_status='exploratory reduced grids; not author production quadrature')
if a.spin and mf.converged:
    dm=mf.make_rdm1(); unpaired=((dm[0]-dm[1])@mf.get_ovlp()).diagonal()
    r['Mulliken_spin']=[dict(element=mf.mol.atom_symbol(i),spin=float(unpaired[lo:hi].sum())) for i,(_,_,lo,hi) in enumerate(mf.mol.aoslice_by_atom())]
tmp=out.with_suffix('.tmp');tmp.write_text(json.dumps(r,indent=2)+'\n');tmp.replace(out)
print('RESULT',json.dumps(r),flush=True)
if not mf.converged:sys.exit(2)
