import csv
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
P=Path('work')
r=list(csv.DictReader((P/'egt_reaction_scores.csv').open()))
names={'DOQ':'Dopaminequinone','AC':'Aminochrome','DA_SQ':'Dopamine semiquinone','LEUCO_SQ':'Leukoaminochrome semiquinone','DA':'Dopamine','LEUCO':'Leukoaminochrome','DAH':'Dopamine (NH3⁺)','DOQH':'Dopaminequinone (NH3⁺)','O2':'Oxygen (triplet)'}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(1,2,figsize=(12.7,5.7),gridspec_kw={'width_ratios':[1.45,1]})
fig.patch.set_facecolor('#f6f8fc');fig.subplots_adjust(left=.215,right=.96,top=.76,bottom=.22,wspace=.78)
for A,title,R in zip(ax,['A   Pure one-electron donation','B   Transfer from an EGT N–H'],[[x for x in r if 'electron' in x['kind']],[x for x in r if 'N' in x['kind']]]):
 A.set_facecolor('#f6f8fc');A.set_title(title,loc='left',weight='bold')
 yy=np.arange(len(R));values=np.array([float(x['delta_e_kcal_mol']) if x['delta_e_kcal_mol'] else np.nan for x in R]);label=[names[x['target']] if 'electron' in x['kind'] else names[x['target']].replace('Leukoaminochrome','Leuko')+' · '+x['kind'][-2:] for x in R]
 for y,k,rr in zip(yy,values,R):
  if np.isfinite(k):A.barh(y,k,color='#c7674c' if k>=0 else '#14877a',height=.54);A.annotate('≈0' if abs(k)<.05 else f'{k:+.1f}',(k,y),xytext=(4 if k>=0 else -4,0),textcoords='offset points',ha='left' if k>=0 else 'right',va='center',color='#243451',fontsize=8)
  else:A.text(.08,y,'not accepted',transform=A.get_yaxis_transform(),va='center',color='#8994a4',fontsize=8)
 A.set_yticks(yy,label);A.invert_yaxis();A.axvline(0,color='#172d4a',lw=.8);A.grid(axis='x',alpha=.2);A.set_xlabel('Electronic energy change (kcal/mol)')
 if np.any(np.isfinite(values)):
  lo=min(0,np.nanmin(values));hi=max(0,np.nanmax(values));dg=max(12,hi-lo);A.set_xlim(lo-.18*dg,hi+.22*dg)
fig.text(.075,.92,'What can ergothioneine reduce in this model?',fontsize=22,weight='bold',color='#162c4b')
fig.text(.075,.85,'L-ergothioneine thione zwitterion • fixed-solute LDA/VWN / ddCOSMO water endpoint comparisons',fontsize=10.5,color='#405877')
fig.text(.075,.088,'Positive = uphill within this electronic model. Not a free energy, activation barrier, redox potential, or rate.',fontsize=9.5,color='#405877')
fig.text(.075,.051,'N1 and N2 are the two ring N–H sites; H-loss donor geometries are unrelaxed.',fontsize=9,color='#405877')
fig.savefig(P/'../public/legacy-lda-screen.png',dpi=155)
