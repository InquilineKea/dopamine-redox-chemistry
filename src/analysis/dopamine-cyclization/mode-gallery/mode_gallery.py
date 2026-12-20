"""Draw saved Hessian modes, never an IRC animation. Requires NumPy, Matplotlib, Pillow."""
import argparse,csv,hashlib,json, io, math
from dataclasses import dataclass
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch
from PIL import Image
RAW=Path('raw'); OUT=Path('gallery')
OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','svg.fonttype':'none'})
BOHR=.529177210903; HARTREE_EV=27.211386245988; EVCM=521.4709
MASS={'H':1.008,'C':12.011,'N':14.007,'O':15.999}
RAD={'H':.31,'C':.76,'N':.71,'O':.66}
COL={'H':'#e2e8f0','C':'#41546d','N':'#3e7cc5','O':'#d84f73'}
BG='#f3f6fa'; INK='#102b47'; SUB='#3f5671'; TEAL='#147d7a'; CARD='#fff'; PURPLE='#814caa'; JOIN='#91a4bd'; GRAY='#647b98'
@dataclass
class Mode:
 name:str
 title:str
 subtitle:str
 tag:str
 sy:list
 x:np.ndarray
 m:np.ndarray
 H:np.ndarray
 focus:tuple
 pairs:list
 positive_pair:tuple
 amp:float
 ref_files:list
 def solve(self):
  m3=np.repeat(self.m,3)
  mw=self.H/np.sqrt(np.outer(m3,m3))
  x0=self.x-np.average(self.x,axis=0,weights=self.m)
  w=np.sqrt(self.m)[:,None]
  ext=[(w*a).flatten() for a in np.eye(3)]+[(w*np.cross(a,x0)).flatten() for a in np.eye(3)]
  Q=np.linalg.qr(np.array(ext).T,mode='complete')[0][:,6:]
  lam,u=np.linalg.eigh(Q.T@mw@Q)
  f=np.sign(lam)*np.sqrt(abs(lam))*EVCM
  assert sum(f < -35)==1, f[:10]
  q=(Q@u[:,0]).reshape(-1,3)
  d=q/w
  a,b=self.positive_pair; dx=self.x[b]-self.x[a]
  if np.dot(dx,d[b]-d[a])>0:d=-d;q=-q
  self.q=q;self.num=float(f[0]);self.freq=f;self.part=(q*q).sum(1)
  self.d=d*self.amp/np.linalg.norm(d,axis=1).max()
  assert np.isclose(self.part.sum(),1)
  # Camera x axis follows the closing pair; y is maximal projected heavy-atom spread, locked for every frame.
  ex=dx/np.linalg.norm(dx)
  heavy=self.x[np.array(self.sy)!='H']; U=heavy-heavy.mean(0)
  _,_,vs=np.linalg.svd(U-np.outer(U@ex,ex),full_matrices=False)
  ey=vs[0]-ex*np.dot(vs[0],ex);ey/=np.linalg.norm(ey)
  central=self.focus[0]; yrel=(self.x[self.focus[-1]]-self.x[central])@ey
  if yrel<0:ey=-ey
  if self.name=='ring-closure':
   ring=self.x[[3,4,5,7,9,10]]
   _,_,vec=np.linalg.svd(ring-ring.mean(0),full_matrices=False)
   z=vec[-1]; z*=1 if z@np.cross(ex,ey)>0 else -1
   parallel=float(z@ex)
   if abs(parallel)>.60:
    w=z-parallel*ex;w/=np.linalg.norm(w)
    z=.80*w+.60*np.sign(parallel)*ex
   xp=ex-(z@ex)*z;xp/=np.linalg.norm(xp)
   yp=np.cross(z,xp)
   self.cam=np.column_stack([xp,yp,z])
  else:self.cam=np.column_stack([ex,ey,np.cross(ex,ey)])
  self.center=self.x[list(self.focus)].mean(0)
  self.bonds=[]
  excluded={tuple(sorted((i,j))) for _,i,j in self.pairs if abs(np.linalg.norm(self.x[i]-self.x[j]))>1.13*(RAD[self.sy[i]]+RAD[self.sy[j]])}
  for i in range(len(self.sy)):
   for j in range(i+1,len(self.sy)):
    if (i,j) not in excluded and np.linalg.norm(self.x[i]-self.x[j])<1.18*(RAD[self.sy[i]]+RAD[self.sy[j]]):self.bonds.append((i,j))
  # Magnified region: reaction atoms and up to two heavy-bond hops; intervening H atoms remain visible.
  subset=set(self.focus)
  for _ in range(2 if self.name=='cga-hat' else 3):
   subset|={j for i,j in self.bonds if i in subset}|{i for i,j in self.bonds if j in subset}
  limit=4.2 if self.name=='cga-hat' else 5.3
  self.subset=(set(range(len(self.sy))) if self.name=='ring-closure' else {i for i in subset if np.linalg.norm(self.x[i]-self.center)<limit} | set(self.focus))
  self.der=[]
  for label,i,j in self.pairs:
   v=self.x[j]-self.x[i]; du=self.d[j]-self.d[i]
   self.der.append((label,i,j,float(np.linalg.norm(v)),float(np.dot(v,du)/np.linalg.norm(v)),float(np.linalg.norm(v-du)),float(np.linalg.norm(v+du))))
  return self
def readorca(p):
 L=p.read_text().splitlines(); i=L.index('$hessian')+1
 n=int(L[i]); i+=1;H=np.zeros((n,n));filled=np.zeros((n,n),bool)
 while i<len(L):
  if not L[i].strip():i+=1;continue
  if L[i].startswith('$'):break
  cols=list(map(int,L[i].split()))
  for r in L[i+1:i+1+n]:
   row,*vals=r.split(); row=int(row);H[row,cols]=[float(y.replace('D','E')) for y in vals];filled[row,cols]=True
  i+=n+1
 assert filled.all()
 j=L.index('$atoms')+1;k=int(L[j]); at=[l.split() for l in L[j+1:j+1+k]]
 assert n==3*len(at) and np.max(abs(H-H.T))<2e-7
 return [q[0] for q in at],np.array([[float(y) for y in q[2:5]] for q in at])*BOHR,np.array([float(q[1]) for q in at]),((H+H.T)/2)*HARTREE_EV/BOHR**2
def xyz(p):
 L=p.read_text().splitlines(); rows=[l.split() for l in L[2:2+int(L[0])]]
 return [r[0] for r in rows],np.array([r[1:4] for r in rows],float)
def make_modes():
 f=RAW/'closure.xyz'; h=RAW/'closure_hessian.npy'; sy,x=xyz(f)
 assert [sy[i] for i in (0,10,11,19)]==['N','C','H','H']
 clo=Mode('ring-closure','Closing the dopaminequinone ring','GFN2-xTB / ALPB water · neutral dopaminequinone','N–C closure',sy,x,np.array([MASS[a] for a in sy]),np.load(h),(0,10,11,19),[('N0···C10 forming contact',0,10),('N0–H11 retained bond',0,11),('C10–H19 retained bond',10,19)],(0,10),.36,[f,h]).solve()
 f=RAW/'cga_saddle.hess'; sy,x,m,H=readorca(f)
 assert [sy[i] for i in (21,38,51)]==['O','H','O']
 cga=Mode('cga-hat','Passing H between two oxygens','r²SCAN-3c / C-PCM water · archived CGA–dopamine-semiquinone saddle','CGA H-atom transfer',sy,x,m,H,(21,38,51),[('O21···H38 donor side',21,38),('H38···O51 acceptor side',38,51),('O21···O51 separation',21,51)],(38,51),.36,[f]).solve()
 assert 88<abs(clo.num)<91 and 1385<abs(cga.num)<1397, (clo.num,cga.num)
 return [clo,cga]
def fig(w,h):
 return plt.figure(figsize=(w,h),dpi=110,facecolor=BG)
def text(fig,x,y,s,size=10,color=INK,w='normal',**kw):
 return fig.text(x,y,s,fontsize=size,color=color,weight=w,**kw)
def panel(ax):
 ax.set_facecolor(CARD);ax.set_aspect('equal');ax.set_xticks([]);ax.set_yticks([])
 for sp in ax.spines.values(): sp.set_linewidth(.7);sp.set_color('#d5e0ec')
def prepare_extent(o,subset):
 p=np.vstack([((o.x+z*o.d-o.center)@o.cam)[list(subset),:2] for z in [-1,0,1]])
 lo=p.min(0)-.45; hi=p.max(0)+.45
 if np.max(hi-lo)<1:raise ValueError
 return lo,hi
def atom_label(o,i):return f'{o.sy[i]}{i}'
def molecule(ax,o,t,subset=None,arrows=False,labels=True,lim=None):
 ids=o.subset if subset is None else set(subset)
 p0=(o.x-o.center)@o.cam;v=o.d@o.cam;p=p0+t*v
 panel(ax)
 lo,hi=prepare_extent(o,ids) if lim is None else lim
 ctr=(lo+hi)/2; span=hi-lo
 box=ax.get_position(); F=ax.get_figure(); aspect=box.width*F.get_figwidth()/(box.height*F.get_figheight())
 if span[0]/span[1]>aspect:span[1]=span[0]/aspect
 else:span[0]=aspect*span[1]
 lo=ctr-span/2;hi=ctr+span/2
 ax.set_xlim(lo[0],hi[0]); ax.set_ylim(lo[1],hi[1])
 for i,j in sorted(o.bonds,key=lambda b:p[list(b),2].mean()):
  if i in ids and j in ids:ax.plot(p[[i,j],0],p[[i,j],1],lw=2.0 if o.sy[i]!='H' and o.sy[j]!='H' else 1.1,color=JOIN,zorder=1)
 for name,i,j,dn,slope,l,r in o.der:
  if i in ids and j in ids and (i,j) not in o.bonds and (j,i) not in o.bonds:
   ax.plot(p[[i,j],0],p[[i,j],1],lw=1.35,linestyle=(0,(2.5,2.5)),color=TEAL if (i,j)==o.positive_pair else '#6c9aa7',zorder=2)
 for i in sorted(ids,key=lambda i:p[i,2]):
  el=o.sy[i];r={'H':.095,'C':.145,'N':.166,'O':.166}[el]
  if i in o.focus:ax.add_patch(Circle(p[i,:2],r+.062,facecolor='#d9f5f0',edgecolor='none',zorder=3.0+p[i,2]*.012))
  ax.add_patch(Circle(p[i,:2],r,facecolor=COL[el],edgecolor='#8da0b4' if el=='H' else '#edf4fa',linewidth=.70,zorder=4+p[i,2]*.012))
 if arrows:
  for i in sorted(ids,key=lambda i:np.linalg.norm(v[i,:2])):
   xy=p0[i,:2];dv=v[i,:2]
   if np.linalg.norm(dv)<.052 and i not in o.focus:continue
   if np.linalg.norm(dv)<.026:continue
   # Draw the declared phase vector 1:1 from atom centers, with a fixed visual head.
   ax.add_patch(FancyArrowPatch(xy,xy+dv,arrowstyle='-|>',mutation_scale=11,lw=1.4,color=PURPLE,zorder=10,shrinkA=0,shrinkB=0))
 if labels:
  for k,i in enumerate(o.focus):
   if i not in ids:continue
   off= (8,14) if k%2==0 else (-9,-18)
   if o.name=='ring-closure':
    off={0:(8,17),10:(-9,-18),11:(-34,-9),19:(-8,-20)}[i]
   if o.name=='cga-hat':
    off={21:(-13,12),38:(-8,-20),51:(8,12)}[i]
   ax.annotate(atom_label(o,i),xy=p[i,:2],xytext=off,textcoords='offset points',fontsize=9,weight='bold',color=INK,zorder=15,
    bbox={'boxstyle':'round,pad=.15','fc':'white','ec':'none','alpha':.9})
def static(o):
 F=fig(12,6.9)
 text(F,.052,.938,'NORMAL MODE AT A REACTION SADDLE',10,TEAL,'bold')
 text(F,.052,.88,o.title,30,INK,'bold')
 text(F,.052,.818,f'{abs(o.num):.1f}i cm⁻¹   |   {o.subtitle}',12,SUB)
 limbs=prepare_extent(o,o.subset)
 for i,(phase,label,sub) in enumerate([(-1,'− phase','toward a longer tracked contact'),(0,'Saddle + arrows','arrows show the + phase'),(1,'+ phase','toward a shorter tracked contact')]):
  left=.05+i*.307
  ax=F.add_axes([left,.307,.286,.43])
  molecule(ax,o,phase,arrows=phase==0,lim=limbs)
  text(F,left,.757,label,13,INK,'bold')
  text(F,left,.287,sub,9,SUB)
 text(F,.052,.218,'WHAT CHANGES IN THE + PHASE?',10,TEAL,'bold')
 for i,(lbl,a,b,d,s,l,r) in enumerate(o.der):
  xx=.052+i*.307
  text(F,xx,.172,lbl,11,INK,'bold')
  text(F,xx,.131,f'{s:+.3f} Å  first-order displacement',10,SUB)
  text(F,xx,.099,f'{d:.3f} Å  at the saddle',9,SUB)
 text(F,.052,.037,'Same camera in all panels. Zero-based atom labels. Vectors scaled to max atomic shift 0.36 Å; shown phases are not path endpoints.',9,SUB)
 F.savefig(OUT/f'{o.name}-arrows.svg');F.savefig(OUT/f'{o.name}-arrows.png',dpi=115)
 plt.close(F)
def contributions(o):
 F=fig(10,4.9)
 text(F,.063,.91,'WHICH ATOMS CARRY THE MODE?',10,TEAL,'bold')
 text(F,.063,.84,f'{o.tag}  ·  {abs(o.num):.1f}i cm⁻¹',24,INK,'bold')
 weight=o.part*100
 top=np.argsort(weight)[-8:]
 for side,(idx, vals,unit,ttl) in enumerate([(top,weight[top],'%','Mass-weighted participation'),(np.argsort(np.linalg.norm(o.d,axis=1))[-8:],None,'Å','Cartesian shift in these diagrams')]):
  ax=F.add_axes([.12+side*.47,.205,.35,.51],facecolor=CARD)
  ax.set_title(ttl,loc='left',color=INK,fontweight='bold',fontsize=13,pad=11)
  a=np.linalg.norm(o.d,axis=1)[idx] if vals is None else vals
  ax.barh(np.arange(len(idx)),a,color=[TEAL if k in o.focus else '#a6b9d3' for k in idx],height=.58)
  mx=max(a);ax.set_xlim(0,mx*1.26)
  ax.set_yticks(np.arange(len(idx)),[atom_label(o,k) for k in idx],fontsize=9,color=INK)
  for j,z in enumerate(a):ax.text(z+.025*mx,j,f'{z:.1f}%' if side==0 else f'{z:.3f} Å',va='center',color=SUB,fontsize=8.5)
  ax.set_xticks([]);ax.tick_params(length=0)
  for s in ax.spines.values():s.set_visible(False)
 text(F,.063,.08,'Heavy atoms can carry more mass-weighted motion even when a lighter atom travels farther.',10,SUB)
 text(F,.063,.04,'Participation is the squared coefficient of the normalized mass-weighted eigenvector, summed per atom.',9,SUB)
 F.savefig(OUT/f'{o.name}-participation.svg');plt.close(F)
def animate(o):
 frames=[];lims=prepare_extent(o,o.subset)
 full=set(range(len(o.sy)));lims2=prepare_extent(o,full)
 for t in np.sin(np.linspace(0,2*np.pi,26,endpoint=False)):
  F=fig(8.8,4.8)
  text(F,.055,.911,o.title,22,INK,'bold')
  text(F,.055,.846,f'{abs(o.num):.1f}i cm⁻¹  ·  local mode at the saddle, not a molecular trajectory',10,SUB)
  A=F.add_axes([.06,.20,.54,.57]);molecule(A,o,float(t),lim=lims)
  B=F.add_axes([.64,.233,.30,.50]);molecule(B,o,float(t),subset=full,labels=False,lim=lims2)
  text(F,.067,.772,'Reaction center',11,INK,'bold')
  text(F,.651,.742,'Whole molecule',11,INK,'bold')
  bar=F.add_axes([.102,.12,.38,.025]);bar.set_xlim([-1,1]);bar.set_ylim([-1,1]);bar.set_axis_off();bar.plot([-1,1],[0,0],color=JOIN,lw=1.8);bar.plot([0],[0],marker='|',color=JOIN);bar.plot([t],[0],marker='o',color=TEAL)
  text(F,.104,.072,'− phase                     saddle                    + phase',8,SUB)
  text(F,.651,.16,'Max shift: 0.36 Å',8,SUB)
  # Fixed low palette ensures deterministic small GitHub animations.
  buf=io.BytesIO();F.savefig(buf,format='png',dpi=79);plt.close(F);buf.seek(0)
  frames.append(Image.open(buf).convert('RGB'))
 pal=frames[0].quantize(colors=112,method=Image.Quantize.MEDIANCUT)
 fs=[z.quantize(palette=pal,dither=Image.Dither.NONE) for z in frames]
 fs[0].save(OUT/f'{o.name}-mode.gif',save_all=True,append_images=fs[1:],duration=83,loop=0,optimize=True,disposal=1)
def data(o):
 path=OUT/f'{o.name}-vectors.csv'
 with path.open('w',newline='') as f:
  w=csv.writer(f);w.writerow(['atom_index_0','element','mass_amu','x_A','y_A','z_A','dx_A','dy_A','dz_A','max_phase_displacement_A','mass_weighted_fraction'])
  for i,a in enumerate(o.sy):
   w.writerow([i,a,o.m[i],*[f'{v:.8f}' for v in o.x[i]],*[f'{v:.8f}' for v in o.d[i]],f'{np.linalg.norm(o.d[i]):.8f}',f'{o.part[i]:.8f}'])
 with (OUT/f'{o.name}-mode.xyz').open('w') as f:
  for t in np.linspace(-1,1,17):
   f.write(f'{len(o.sy)}\nHessian eigenvector visualization phase={t:.4f}, not IRC\n')
   for a,(x,y,z) in zip(o.sy,o.x+t*o.d):f.write(f'{a} {x:.8f} {y:.8f} {z:.8f}\n')
 return dict(name=o.name,imaginary_cm=abs(o.num),number_negative_below_minus35=int(sum(o.freq<-35)),max_display_shift_A=o.amp,zero_based_labels=True,phase_convention=f'{atom_label(o,o.positive_pair[0])}–{atom_label(o,o.positive_pair[1])} shortens',coordinates=[dict(label=l,at_saddle_A=d,plus_derivative_A=dq,minus_phase_A=mn,plus_phase_A=pl) for l,i,j,d,dq,mn,pl in o.der],top_mass_weighted=[(atom_label(o,i),float(o.part[i])) for i in np.argsort(-o.part)[:8]],inputs={str(f):hashlib.sha256(f.read_bytes()).hexdigest() for f in o.ref_files})
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--no-gif',action='store_true');args=p.parse_args()
 results=[]
 for o in make_modes():
  results.append(data(o)); static(o); contributions(o)
  if not args.no_gif: animate(o)
 print(json.dumps(results,indent=2))
 (OUT/'mode_metadata.json').write_text(json.dumps(results,indent=2)+'\n')
