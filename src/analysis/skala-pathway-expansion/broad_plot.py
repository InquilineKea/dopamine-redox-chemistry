import csv
from pathlib import Path
from matplotlib import pyplot as plt
p=Path('broad/contrasts.csv')
rows=list(csv.DictReader(p.open())) if p.is_file() else []
select=[('Fixed neutral cyclization comparisons','Dopaminequinone: archived snapshots'),('Polysulfide branch contrasts','Polysulfides: products relative to terminal-S')]
panels=[]
for group,title in select:
 r=[(x['contrast'],float(x['delta'])) for x in rows if x['group']==group]
 if r:panels.append((title,r))
if not panels:raise SystemExit('No accepted comparisons to plot')
fig,axes=plt.subplots(len(panels),1,figsize=(10,sum(2.4+.38*len(r) for _,r in panels)),squeeze=False)
for ax,(title,r) in zip(axes.flat,panels):
 labels,ys=zip(*r)
 ax.barh(range(len(r)),ys,color=['#247e70' if y<0 else '#a84b34' for y in ys],alpha=.9)
 ax.set_yticks(range(len(r)),labels)
 ax.axvline(0,color='#253b4a',lw=.8)
 ax.grid(axis='x',alpha=.2)
 ax.set_axisbelow(True)
 ax.set_title(title,loc='left',fontweight='bold')
 ax.set_xlabel('Electronic energy difference (kcal/mol)')
 ax.invert_yaxis()
 for i,y in enumerate(ys):
  ax.annotate(f'{y:+.2f}',(y,i),xytext=(4 if y>=0 else -4,0),textcoords='offset points',ha='left' if y>=0 else 'right',va='center')
 ax.margins(x=.22)
 ax.spines[['right','top']].set_visible(False)
fig.text(.5,.012,'Skala 1.1 rev1 + D3 / 6-31+G / ddCOSMO water • Fixed archived geometries • Not activation barriers',ha='center',fontsize=8.7)
fig.tight_layout(rect=[0,.04,1,1])
fig.savefig('broad/skala_expansion.png',dpi=175)
