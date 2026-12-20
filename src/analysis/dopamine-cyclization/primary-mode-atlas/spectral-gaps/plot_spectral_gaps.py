from pathlib import Path
import csv,collections
import numpy as np
import matplotlib.pyplot as plt
P=Path(__file__).resolve().parent
with (P/'eigenmode_spectra.csv').open() as fp:
 groups=collections.defaultdict(list)
 for z in csv.DictReader(fp):
  groups[z['state']].append((float(z['signed_wavenumber_cm-1']),float(z['signed_eigenvalue_eV_A-2_amu-1'])))
states=['DA','DOQ','LEUCO','AC','Closure saddle','DAH','DOQH','First relay image','Second-transfer image']
names=['Dopamine','Dopaminequinone','Leukoaminochrome','Aminochrome','Ring-closure saddle','Dopamine (NH₃⁺)','Dopaminequinone (NH₃⁺)','Two-water relay image','Second-transfer trial image']
fig,ax=plt.subplots(1,2,figsize=(13.7,6.6),sharey=True,gridspec_kw={'width_ratios':[1.28,1]})
fig.patch.set_facecolor('#f5f8fc'); fig.subplots_adjust(left=.19,right=.96,top=.73,bottom=.20,wspace=.19)
plt.rcParams['font.family']='DejaVu Sans'
hot='#b05933'; low='#176f80'; mid='#647997'; mag='#6a4b92'; back='#f5f8fc'
for a in ax:
 a.set_facecolor(back);a.spines[['top','right','left']].set_visible(False);a.grid(axis='x',alpha=.21,zorder=0)
 a.tick_params(axis='y',length=0);a.set_ylim(8.65,-.67)
 a.axhline(4.5,color='#90a2bc',lw=.65,ls=':')
rows=[]
for i,(k,name) in enumerate(zip(states,names)):
 vals=np.array(sorted(groups[k]));F,L=vals[vals[:,0]>0].T
 g=np.diff(F); j=int(np.argmax(g)); im=vals[vals[:,0]<0,0]
 w=F[j+1]-F[j]
 rows.append([name,F[0],F[1],F[1]-F[0],L[0],L[1],L[1]-L[0],F[j],F[j+1],w,L[j+1]-L[j],L[-1],';'.join(map(str,im))])
 a,b=ax
 for k2,cols in [(F<300,low),((F>=300)&(F<2200),mid),(F>=2200,hot)]:a.vlines(F[k2],i-.19,i+.19,color=cols,lw=1,alpha=.92,zorder=3)
 a.plot([F[j],F[j+1]],[i,i],color=mag,alpha=.55,lw=6,zorder=2,solid_capstyle='butt')
 a.text((F[j]+F[j+1])*.5,i-.24,f'{w:,.0f}',ha='center',va='bottom',color=mag,fontsize=8)
 b.vlines(F[F<=150],i-.17,i+.17,color='#a1adbf',lw=1.0,alpha=.7,zorder=2)
 b.plot(F[:2],[i,i],marker='o',color=low,lw=2.2,ms=4.7,zorder=3)
 b.text(np.mean(F[:2]),i-.21,f'{g[0]:.1f}',ha='center',va='bottom',color=low,fontsize=8.5,fontweight='bold')
 if len(im):b.text(160,i,f'{abs(im[0]):.1f}i',ha='left',va='center',fontsize=8.5,color=hot,fontweight='bold')
ax[0].set_xlim(0,3750);ax[0].set_xticks(np.arange(0,3501,500));ax[0].set_xlabel('Real vibrational wavenumber (cm⁻¹)')
ax[1].set_xlim(0,189);ax[1].set_xlabel('Low-frequency zoom (cm⁻¹)');ax[1].set_xticks(np.arange(0,151,25))
ax[0].set_title('A   Full spectrum · largest adjacent gap',loc='left',color='#152d4d',fontweight='bold',pad=13)
ax[1].set_title('B   Lowest two real modes',loc='left',color='#152d4d',fontweight='bold',pad=13)
ax[0].set_yticks(np.arange(len(names)),names)
ax[0].tick_params(axis='y',pad=10)
fig.text(.19,.92,'Where the vibrational spectrum opens up',fontweight='bold',fontsize=24,color='#152d4d')
fig.text(.19,.86,'Nine saved xTB Hessians, with translations and rotations removed. Every tick at left is a computed real mode.',fontsize=10.5,color='#405877')
fig.text(.19,.115,'Purple: largest real-mode gap. Teal dot pairs: first real-to-real gap. Imaginary modes are listed separately at far right, not used in either gap.',fontsize=9.5,color='#405877')
fig.text(.19,.073,'The two water-containing curves are trial geometries, not validated minima or transfer saddles.',fontsize=9.5,color='#405877')
fig.savefig(P/'dopamine-vibrational-spectral-gaps.png',dpi=160)
fig.savefig(P/'dopamine-vibrational-spectral-gaps.svg')
with (P/'dopamine-vibrational-spectral-gaps.csv').open('w',newline='') as fp:
 wr=csv.writer(fp);wr.writerow('state lowest_real_cm-1 second_real_cm-1 lowest_real_gap_cm-1 lowest_positive_curvature_eV/(amu_A2) second_positive_curvature_eV/(amu_A2) small_curvature_gap_eV/(amu_A2) largest_gap_lower_cm-1 largest_gap_upper_cm-1 largest_gap_cm-1 curvature_gap_on_largest_interval_eV/(amu_A2) max_positive_curvature_eV/(amu_A2) imaginary_modes_signed_cm-1'.split())
 wr.writerows(rows)
