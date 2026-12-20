import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
x=json.load(open('results/design_summary.json'));y=json.load(open('results/noise_2x/design_summary.json'))
panels=['Aminochrome','+ Leukoaminochrome','+ Radical','+ Both GST products'];k=np.arange(4)
fig=plt.figure(figsize=(12,6.4),facecolor='#f2f7fa')
fig.text(.05,.93,'The radical measurement breaks the tie',fontsize=25,fontweight='bold',color='#172a40')
fig.text(.05,.876,'Synthetic recovery of three candidate networks; NQO1 activity and time units are assumed.',fontsize=12,color='#43576b')
g=fig.add_gridspec(1,2,left=.075,right=.975,bottom=.22,top=.77,wspace=.28)
for i,stat in enumerate(['correct','median_holdout_rmse']):
 a=fig.add_subplot(g[0,i]);colors=['#11887b','#b26742']
 for j,w in enumerate([x,y]):
  b=[v[stat] for v in w.values()]; bars=a.bar(k+(-.18 if j==0 else .18),b,.34,color=colors[j],label=['Default noise','2× noise'][j])
  a.bar_label(bars,labels=[str(v) if i==0 else f'{v:.3f}' for v in b],padding=3,fontsize=8)
 a.set_xticks(k,panels,rotation=19,ha='right');a.grid(axis='y',alpha=.23); a.spines[['right','top']].set_visible(False)
 a.set_ylim(0,56 if i==0 else .129);a.set_title(['Correct network family / 48 synthetic trials','Held-out prediction error (lower is better)'][i],loc='left',fontsize=12,fontweight='bold')
 if not i:a.legend(loc='lower left',frameon=False,fontsize=9)
fig.text(.05,.055,'Held-out challenge changes the initial pulse from dopamine-o-quinone to aminochrome. Shared latent generator; no biological validation.',fontsize=10,color='#43576b')
fig.savefig('results/Design_Benchmark.png',dpi=153,facecolor=fig.get_facecolor())

