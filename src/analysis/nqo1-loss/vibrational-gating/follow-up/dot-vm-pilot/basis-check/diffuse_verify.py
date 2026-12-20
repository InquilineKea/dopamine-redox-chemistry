"""Frozen O...O electronic-energy cuts for two formal microstates, not TS optimization."""
import argparse, hashlib, json, os, time, resource
from pathlib import Path
import numpy as np
from pyscf import dft, gto, lib
from pyscf.scf.addons import project_dm_nr2nr
p=argparse.ArgumentParser()
p.add_argument('microstate',choices=['neutral','anion'])
p.add_argument('--distance',nargs='+',type=float,default=[2.395])
p.add_argument('--fractions',nargs='+',type=float,default=[.41,.50,.59])
p.add_argument('--threads',type=int,default=3)
p.add_argument('--basis',default='6-31+g')
p.add_argument('--label',default='diffuse')
p.add_argument('--backward',action='store_true')
p.add_argument('--cache',action='store_true')
p.add_argument('--seed',type=Path)
p.add_argument('--seed-basis',default=None)
p.add_argument('--jk',choices=['direct','df'],default='direct')
a=p.parse_args()
lib.num_threads(a.threads)
neutral=a.microstate=='neutral'
name=('LACA_neutralRad_carbonyl6_rot+000_toward_other_O' if neutral else 'LACA_carbonyl6_rot+000')
charge=-1 if neutral else -2
i,h,j=9,18,25
path=Path('orca_decks')/(name+'.xyz')
data=path.read_bytes()
sl=[x.split() for x in data.decode().splitlines()[2:] if x.strip()]
symbols=[x[0] for x in sl]; initial=np.array([x[1:] for x in sl],float)
assert [symbols[k] for k in (i,h,j)]==['O','H','O'] and len(symbols)==(38 if neutral else 37)
axis=initial[j]-initial[i]; oldR=np.linalg.norm(axis); axis/=oldR
perp=initial[h]-initial[i]-np.dot(initial[h]-initial[i],axis)*axis
out=Path(a.label);out.mkdir(exist_ok=True)
for R in a.distance:
 prev=None; dm=None
 if a.seed:
    z=np.load(a.seed)
    assert list(z['symbols'])==symbols
    prev=gto.M(atom=list(zip(symbols,z['xyz'])),basis=a.seed_basis or a.basis,charge=charge,spin=1,verbose=0)
    dm=z['dm']
 for t in (list(reversed(a.fractions)) if a.backward else a.fractions):
    tag=f'{a.microstate}_{R:.3f}_{t:.2f}_{"backward" if a.backward else "forward"}'
    xyz=initial.copy(); xyz[19:]+=(R-oldR)*axis; xyz[h]=xyz[i]+t*R*axis+perp
    assert abs(np.linalg.norm(xyz[j]-xyz[i])-R)<1e-9
    mol=gto.M(atom=list(zip(symbols,xyz)),basis=a.basis,charge=charge,spin=1, verbose=4, max_memory=3400)
    bare=dft.UKS(mol)
    if a.jk=='df':bare=bare.density_fit(auxbasis='def2-universal-jkfit')
    mf=bare.PCM()
    mf.with_solvent.eps=78.3553;mf.with_solvent.lebedev_order=11;mf.with_solvent.method='C-PCM'
    if a.cache:
        from pcm_cache import attach_cache
        attach_cache(mf.with_solvent)
    mf.xc='PBE0';mf.grids.level=0
    mf.conv_tol=1e-7;mf.conv_tol_grad=8e-5;mf.max_cycle=55
    mf.chkfile=None;mf.init_guess='minao'
    def callback(env):
        if env.get('cycle',0)>=0:
            occ=env.get('mo_occ'); coeff=env.get('mo_coeff')
            if occ is not None and coeff is not None and (env["cycle"]+1)%2==0:
                np.savez(out/(tag+'_checkpoint.npz'),dm=mf.make_rdm1(coeff,occ),xyz=xyz,symbols=symbols)
    mf.callback=callback
    dm0=None if prev is None else np.array([project_dm_nr2nr(prev,d,mol) for d in dm])
    if dm0 is not None:
        s=mf.get_ovlp()
        for k,n in enumerate(mol.nelec): dm0[k]*=n/np.einsum('ij,ji',dm0[k],s)
    print('START',tag,'AO',mol.nao,flush=True)
    start=time.monotonic(); e=mf.kernel(dm0=dm0); density=mf.make_rdm1()
    s2,_=mf.spin_square()
    sp=np.einsum('ij,ji->i',density[0]-density[1],mf.get_ovlp())
    aos=mol.aoslice_by_atom()
    pop=[float(sp[x[2]:x[3]].sum()) for x in aos]
    row=dict(tag=tag,microstate=a.microstate,charge=charge,basis=a.basis,jk=a.jk,R_OO_A=R,t=t,converged=bool(mf.converged),E_Eh=e,s2=s2,spin_donor=sum(pop[:18]),spin_transfer_H=pop[h],spin_acceptor=sum(pop[19:]),spin_O_donor=pop[i],spin_O_target=pop[j],r_DH_A=np.linalg.norm(xyz[h]-xyz[i]),r_AH_A=np.linalg.norm(xyz[h]-xyz[j]),seconds=time.monotonic()-start,peak_rss_MiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,seed_sha256=hashlib.sha256(data).hexdigest(),guess='projected previous density' if prev is not None else 'MINAO')
    print('RESULT',json.dumps(row),flush=True)
    np.savez(out/(tag+'_final.npz'),dm=density,xyz=xyz,symbols=symbols)
    (out/(tag+'.json')).write_text(json.dumps(row,indent=2)+'\n')
    if not mf.converged or abs(s2-.75)>.10 or abs(sum(pop)-1)>1e-5: break
    prev,dm=mol,density
