import csv,json
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams['svg.fonttype']='none'
d=json.load(open('results/results.json'));k=['CGA','SQA'];colors=['#136d77','#be643d']
fig,axs=plt.subplots(1,3,figsize=(13.6,4.3),layout='constrained')
fig.suptitle('Hydrogen-transfer gating: supported local geometry, unresolved rare-tail rate',fontsize=16,fontweight='bold')
a=axs[0]
for q,c in zip(k,colors):
 z=d[q];r=z['reactant_H']['R_A'];s=z['reactant_H']['thermal']['25']['quantum_A'];t=z['saddle_H']['R_A'];x=np.linspace(r-3*s,r+3*s,150)
 a.plot(x,np.exp(-.5*((x-r)/s)**2),c=c,label=q);a.axvline(t,ls='--',c=c,lw=1.1)
a.set(xlabel='O···O distance (Å)',ylabel='Normalized harmonic density',title='A  Reactant ensemble at 310 K');a.legend(frameon=False);a.text(.97,.04,'Dashed: archived saddles',ha='right',transform=a.transAxes,fontsize=8)
a=axs[1]
for q,c in zip(k,colors):
 z=d[q];data=np.loadtxt(f'results/{q}_quadratic_distance.csv',delimiter=',',skiprows=1);r=z['reactant_H']['R_A'];s=z['saddle_H']['R_A']
 mask=(np.abs(data[:,0]-r)<=.225)&(np.abs(data[:,0]-s)<=.225)
 a.plot(data[mask,0],data[mask,2],marker='o',c=c,label=q)
a.set(xlabel='Constrained O···O distance (Å)',ylabel='Quadratic electronic barrier (kcal/mol)',title='B  Local model only');a.legend(frameon=False);a.text(.98,.94,'Both anchors within 0.225 Å',ha='right',va='top',transform=a.transAxes,fontsize=8)
a=axs[2]
p=np.loadtxt('results/CGA_irc.csv',delimiter=',',skiprows=1)
a.plot(p[:,0],p[:,2],c=colors[0],marker='.',ms=3)
a.axhline(-1,c='#566270',ls='--',lw=1)
a.set(xlabel='H-transfer coordinate q (Å)',ylabel='Electronic energy vs. saddle (kcal/mol)',title='C  Archived CGA IRC')
a.text(.98,.05,'q = r(D–H) − r(A–H)',ha='right',transform=a.transAxes,fontsize=8)
for a in axs:
 a.spines[['top','right']].set_visible(False);a.grid(alpha=.18)
fig.savefig('results/gating.svg',bbox_inches='tight')
