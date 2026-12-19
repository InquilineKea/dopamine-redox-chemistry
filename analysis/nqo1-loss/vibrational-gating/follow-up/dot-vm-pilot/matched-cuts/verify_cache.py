import numpy as np
from pyscf import dft,gto,lib
from pcm_cache import attach_cache
lib.num_threads(2)
m=gto.M(atom='O 0 0 0; H .7 .6 0; H -.7 .6 0',basis='6-31+g')
s=dft.RKS(m).PCM().with_solvent
s.lebedev_order=11
ds=[dft.RKS(m).get_init_guess()];x=np.random.default_rng(6907).normal(size=(m.nao,m.nao));ds.append(x+x.T)
baseline=[s._get_vind(d) for d in ds]
attach_cache(s)
for (e,v),d in zip(baseline,ds):
 e1,v1=s._get_vind(d)
 print('abs energy and max matrix difference:',abs(e-e1), np.max(np.abs(v-v1)))
 assert abs(e-e1)<1e-10 and np.max(np.abs(v-v1))<1e-10
