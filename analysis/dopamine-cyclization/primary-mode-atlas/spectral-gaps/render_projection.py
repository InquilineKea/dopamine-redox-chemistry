import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
D=Path(__file__).resolve().parent
a=sorted(json.loads((D/'hybrid_partial.json').read_text()),key=lambda x:x['q'])
assert len(a)==3 and all(x['converged'] for x in a)
q=np.array([x['q'] for x in a]);assert np.allclose(q,[-.36,0,.36])
x=np.array([z['xtb_E_eV'] for z in a]); y=np.array([z['E_Eh'] for z in a])
x=(x-x[1])*23.06054783;y=(y-y[1])*627.509474
fig,ax=plt.subplots(1,2,figsize=(10.3,4.85));fig.patch.set_facecolor('#f6f9fc');fig.subplots_adjust(left=.10,right=.96,bottom=.20,top=.72,wspace=.36)
col=['#127d79','#b95746']
for t,b,subtitle in zip(ax,[False,True],['A   Raw electronic energies','B   Linear slope removed']):
 for i,(arr,tag) in enumerate([(x,'GFN2-xTB / ALPB water'),(y,'ωB97M-V / C-PCM water')]):
  arr=arr if not b else arr-(arr[2]-arr[0])/(q[2]-q[0])*q
  t.plot(q,arr,'o',ms=6,c=col[i],label=tag);t.plot(q,arr,'--',lw=.9,c=col[i],alpha=.65)
 t.axhline(0,lw=.65,color='#97a0ab');t.grid(alpha=.19);t.spines[['top','right']].set_visible(False)
 t.set_title(subtitle,loc='left',fontweight='bold');t.set_xlabel('Displacement along the xTB closure mode (Å√amu)');t.set_ylabel('Relative electronic energy (kcal/mol)');t.set_xticks(q)
ax[0].legend(frameon=False,fontsize=8)
fig.text(.10,.92,'DFT curvature along the ring-closing mode',fontsize=21,fontweight='bold',color='#183253')
fig.text(.10,.83,'Same three fixed geometries; dashed segments guide the eye. Neither panel proves a hybrid saddle.',fontsize=10,color='#415671')
fig.text(.10,.055,'Subtracting the slope makes the curvature easier to compare. It does not change the central second difference.',fontsize=9,color='#415671')
fig.savefig(D/'closure-hybrid-directional-curvature.png',dpi=155)
