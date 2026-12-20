"""Algebraically equivalent fixed-geometry PCM integrals and LU cache; no gradients."""
import numpy as np
from scipy.linalg import lu_factor, lu_solve
from pyscf import gto, df, lib

def attach_cache(sol, max_mib=1100):
    holder={}
    orig_v,orig_vm,orig_vind=sol._get_v,sol._get_vmat,sol._get_vind
    def fill():
        key=id(sol.surface)
        if holder.get('key')==key:return holder.get('buf')
        holder.clear();holder['key']=key
        mol=sol.mol;n=mol.nao
        coords=sol.surface['grid_coords']; exps=sol.surface['charge_exp']
        i,j=np.tril_indices(n)
        if len(i)*len(coords)*8 > max_mib*1024**2:return None
        b=np.empty((len(i),len(coords)),order='F')
        for p0,p1 in lib.prange(0,len(coords),160):
            fake=gto.fakemol_for_charges(coords[p0:p1],expnt=exps[p0:p1]**2);fake.cart=mol.cart
            b[:,p0:p1]=df.incore.aux_e2(mol,fake,intor=mol._add_suffix('int3c2e'),aosym='s2ij')
        holder.update(buf=b,i=i,j=j,off=i!=j)
        return b
    def get_v(dms):
        b=fill()
        if b is None:return orig_v(dms)
        i,j,off=holder['i'],holder['j'],holder['off']
        d=dms[:,i,j].copy()
        d[:,off]+=dms[:,j[off],i[off]]
        return d@b
    def get_vm(q):
        b=fill()
        if b is None:return orig_vm(q)
        i,j=holder['i'],holder['j']
        pack=-q.reshape(-1,b.shape[1])@b.T
        out=np.zeros((len(pack),sol.mol.nao,sol.mol.nao))
        out[:,i,j]=pack;out[:,j,i]=pack
        return out
    def get_vind(dms):
        if not sol._intermediates:sol.build()
        if fill() is None:return orig_vind(dms)
        dms=dms.reshape(-1,sol.mol.nao,sol.mol.nao)
        if len(dms)==2:dms=dms.sum(axis=0,keepdims=True)
        z=sol._intermediates; R=z['R']
        if 'lu' not in holder:holder['lu']=lu_factor(z['K'])
        v=sol.v_grids_n-get_v(dms)
        q=lu_solve(holder['lu'],R@v.T).T
        qt=(R.T@lu_solve(holder['lu'],v.T,trans=1)).T
        qsym=(q+qt)/2
        vmat=get_vm(qsym)
        z.update(q=q[0],q_sym=qsym[0],v_grids=v[0],dm=dms)
        return .5*float(qsym[0]@v[0]),vmat[0]
    sol._get_v=get_v;sol._get_vmat=get_vm;sol._get_vind=get_vind
