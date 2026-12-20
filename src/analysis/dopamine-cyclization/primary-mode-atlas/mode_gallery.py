"""Render primary measured-model modes from archived molecular Hessians."""
from pathlib import Path
import sys,csv,json
import numpy as np
import matplotlib.pyplot as plt
from ase.io import read
sys.path.insert(0,str(Path.cwd()))
from cyclize import modes,bonds
SET={k:(f"data_branches/{k}.xyz",f"data_branches/{k}_raw_hessian.npy") for k in ("DA","DOQ","LEUCO","AC")}
SET["Closure"]=("cyclization/closure_ts.xyz","cyclization/closure_ts_Hessian_eV_A2.npy")
def dxyz(a,v):return v.reshape(-1,3)/np.sqrt(a.get_masses())[:,None]
D=Path('dft_curvature/gallery');D.mkdir(exist_ok=True)
names={'DA':'Dopamine','DOQ':'Dopaminequinone','LEUCO':'Leukoaminochrome','AC':'Aminochrome','Closure':'Ring-closure saddle'}
color={'C':'#42546e','N':'#226cce','O':'#db4d56','H':'#bac3cb'}
accent={'stiff':'#188182','oxygen':'#9a58a2','soft':'#c15541','reaction':'#c15541'}
plt.rcParams['font.family']='DejaVu Sans'
allrows=[]
def render(k,path,hp):
 a=read(path,-1);h=np.load(hp);f,v=modes(a,h);xyz=a.positions.copy();N=len(a);z=a.numbers
 B=sorted(bonds(a)); nco=[(i,j) for i,j in B if sorted([z[i],z[j]])==[6,8]]
 base=xyz[z==6];cent=base.mean(0);_,_,view=np.linalg.svd(base-cent)
 T=.31; R=np.array([[1,0,0],[0,np.cos(T),-np.sin(T)],[0,np.sin(T),np.cos(T)]])
 U=.26; S=np.array([[np.cos(U),0,np.sin(U)],[0,1,0],[-np.sin(U),0,np.cos(U)]])
 P=(xyz-cent)@view.T@R@S
 def stretch(i,j,Y):
  x=xyz[j]-xyz[i]
  return ((Y[j]-Y[i])@x)/np.linalg.norm(x)
 def characterize(I):
  V=dxyz(a,v[:,I]); pr=sorted([(i,j,stretch(i,j,V)) for i,j in B],key=lambda z:abs(z[-1]),reverse=True)
  po=float(np.sum(np.array([stretch(i,j,V) for i,j in nco])**2))
  return V,pr,po
 peak=[len(f)-n for n in range(1,6)]
 rest=[i for i in range(len(f)) if i not in peak]
 oxygen=max(rest,key=lambda i:characterize(i)[2]);alt=[i for i in rest if i not in [oxygen,0]]
 oxygen2=max(alt,key=lambda i:characterize(i)[2])
 I=peak+[oxygen,oxygen2,0]
 roles=['stiff']*5+['oxygen','oxygen','reaction' if k=='Closure' else 'soft']
 fig,axes=plt.subplots(2,4,figsize=(12.6,6.6));fig.patch.set_facecolor('#f6f9fc');fig.subplots_adjust(left=.05,right=.972,top=.79,bottom=.13,wspace=.29,hspace=.38)
 head={'stiff':lambda ix:f'Stiff #{ix+1}','oxygen':lambda ix:f'C–O highlight {ix-4}','soft':lambda ix:'Softest vibration','reaction':lambda ix:'Ring-closing mode'}
 min0,max0=P[:,:2].min(axis=0),P[:,:2].max(axis=0)
 for ii,(i,role,ax) in enumerate(zip(I,roles,axes.flat)):
  Y,rank,po=characterize(i); Uv=view.T@R@S
  displacement=Y@Uv; amp=float(np.linalg.norm(displacement,axis=1).max());displacement*=.50/amp
  col=accent[role]
  for p,q in B:
   ax.plot(P[[p,q],0],P[[p,q],1],color='#73809a' if 1 not in (z[p],z[q]) else '#b4bfce',lw=1.4 if 1 not in (z[p],z[q]) else .85,zorder=1)
  for hidx,j in enumerate(np.argsort(P[:,2])):
   ax.scatter(*P[j,:2],s=42 if z[j]!=1 else 13,c=color[a.symbols[j]],edgecolors='white',linewidths=.25,zorder=2)
  active=np.flatnonzero(np.linalg.norm(displacement,axis=1)>.17)
  if len(active)>8:active=np.argsort(np.linalg.norm(displacement,axis=1))[-8:]
  for j in active:
   dx,dy=displacement[j,:2]
   if np.hypot(dx,dy)>.05:ax.arrow(P[j,0],P[j,1],dx,dy,width=.017,head_width=.098,length_includes_head=True,color=col,zorder=4)
   elif abs(displacement[j,2])>.14: ax.scatter(*P[j,:2],s=43,marker='o' if displacement[j,2]>0 else 'x',facecolor='none' if displacement[j,2]>0 else col,edgecolor=col,linewidths=.9,zorder=5)
  if role=='reaction':ax.plot(P[[0,10],0],P[[0,10],1],ls='--',lw=1.5,color=col,zorder=3)
  p,q,d=rank[0]
  if role=='oxygen': p,q=max(nco,key=lambda j:abs(stretch(*j,Y)))
  if role=='reaction':p,q=0,10
  for n in [p,q]:
   ax.annotate(f'{a.symbols[n]}{n}',P[n,:2],xytext=(1,3),textcoords='offset points',fontsize=7,weight='bold',color='#132748',zorder=6)
  ctext=f'{abs(f[i]):,.1f}'+('i' if f[i]<0 else '')+' cm⁻¹'
  ax.set_title(head[role](ii)+'  ·  '+ctext,fontsize=10,color=col,weight='bold',loc='left',pad=4)
  ax.set(xlim=(min0[0]-.5,max0[0]+.58),ylim=(min0[1]-.51,max0[1]+.48));ax.set_aspect('equal');ax.axis('off')
  allrows.append(dict(species=k,panel=ii+1,role=role,mode_index_1based_lowest_first=i+1,wavenumber_cm=f[i],lambda_eV_A2_amu=np.sign(f[i])*(f[i]/521.4709)**2,
                      labelled_atoms=f'{a.symbols[p]}{p}–{a.symbols[q]}{q}',label_bond_projection=stretch(p,q,Y),C_O_projection_squared=po,source_hessian=str(hp)))
 fig.text(.052,.929,names[k]+'  |  Primary normal modes',fontsize=24,weight='bold',color='#152a4a')
 fig.text(.052,.866,'Five stiffest modes + two C–O-active modes + '+('the ring-closing direction' if k=='Closure' else 'the softest mode')+'  •  GFN2-xTB / ALPB water',fontsize=11,color='#3e5775')
 fig.text(.052,.085,'Arrows show one phase of the computed displacement, scaled separately in each panel. Reverse all arrows for the other phase.',fontsize=10,color='#3e5775')
 fig.text(.052,.044,'Numbers are zero-based atom indices in the saved XYZ. These are modelled vibrations, not Raman intensity predictions.',fontsize=9,color='#3e5775')
 fig.savefig(D/(k+'.png'),dpi=120);plt.close(fig)
for k,(x,h) in SET.items():render(k,x,h)
with (D/'primary_modes.csv').open('w',newline='') as fp:
 w=csv.DictWriter(fp,list(allrows[0]));w.writeheader();w.writerows(allrows)
