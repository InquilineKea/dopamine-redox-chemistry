from pathlib import Path
import csv,json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm
base=Path('results')
out=base/'Scenario_Results.png'
R=list(csv.DictReader((base/'trajectories.csv').open()))
name=['WT','Near-null scenario (5%)','Near-null + 2× GSTM2 scenario']
colors=['#3376bf','#bf533b','#007e72']
fig=plt.figure(figsize=(14,7),facecolor='#f7f8fc')
fig.text(.065,.95,'The radical pool is not the aminochrome pool',fontsize=27,color='#18283b',fontweight='bold')
fig.text(.065,.894,'NQO1-loss sensitivity analysis  •  One simulated dopamine-o-quinone pulse  •  Rates are illustrative, not fitted',fontsize=12,color='#43556b')
gs=fig.add_gridspec(2,2,left=.067,right=.94,bottom=.134,top=.817,wspace=.30,hspace=.44,height_ratios=[1,1])
for a,y,s in [(fig.add_subplot(gs[0,0]),'AC','A  Aminochrome'),(fig.add_subplot(gs[1,0]),'RAD','B  Ring-closed semiquinone radical')]:
    for k,c in zip(name,colors):
        z=[x for x in R if x['scenario']==k and float(x['time'])<=14]
        a.plot([float(v['time']) for v in z],[float(v[y]) for v in z],label={'WT':'WT','Near-null scenario (5%)':'5% NQO1','Near-null + 2× GSTM2 scenario':'5% NQO1 + 2× late GST'}[k],c=c,lw=2.5)
    a.set_title(s,loc='left',fontweight='bold',fontsize=14)
    a.set_ylabel('Normalized pool')
    a.set_xlabel('Model time (arbitrary units)')
    a.set_ylim(bottom=0);a.set_xlim(0,14)
    a.grid(color='#dce2ec',alpha=.65)
    if y=='AC':a.legend(frameon=False,fontsize=9,ncol=3,loc='upper right')
a=fig.add_subplot(gs[:,1]);z=list(csv.DictReader((base/'radical_route_sweep.csv').open()));v=np.array([float(x['rad_ratio']) for x in z]).reshape(31,31).T
mesh=a.imshow(v,origin='lower',extent=(0,.6,0,.6),aspect='auto',cmap='RdBu_r',norm=TwoSlopeNorm(vmin=.75,vcenter=1,vmax=1.62))
x=np.linspace(0,.6,100);a.plot(x,x*.25/(.35+.2),c='#26354a',lw=2,ls='--')
a.set_title('C  Radical exposure: 5% NQO1 relative to WT',loc='left',fontweight='bold',fontsize=13)
a.set_xlabel('Leukoaminochrome exit rate (model units)')
a.set_ylabel('Leukoaminochrome → radical rate (model units)')
b=fig.colorbar(mesh,ax=a,pad=.02);b.set_label('Lifetime radical exposure ratio')
a.text(.025,.557,'NQO1 loss lowers radical exposure',fontsize=10,color='#102641',bbox=dict(fc='white',ec='none',alpha=.8,pad=5))
a.text(.58,.025,'NQO1 loss raises radical exposure',ha='right',fontsize=10,color='#35160c',bbox=dict(fc='white',ec='none',alpha=.8,pad=5))
fig.text(.067,.035,'A–B: optional leuko → radical route disabled. C: varying that route can flip the radical outcome without flipping the aminochrome outcome.',fontsize=10.5,color='#43556b')
fig.savefig(out,dpi=164,facecolor=fig.get_facecolor());print(out)

