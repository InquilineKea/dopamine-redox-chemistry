"""Generate LACA candidate starts from two archived fragments, not recovered saddles."""
import numpy as np,csv,json
from pathlib import Path
def xyz(p):
 a=[l.split() for l in Path(p).read_text().splitlines()[2:] if l.strip()]
 return [x[0] for x in a],np.array([list(map(float,l[1:4])) for l in a])
def rigid(x,y):
 a=x.mean(axis=0);b=y.mean(axis=0)
 U,_,V=np.linalg.svd((x-a).T@(y-b))
 C=np.eye(3);C[-1,-1]=np.linalg.det(U@V)
 R=U@C@V
 return R,b-a@R
def twist(x,point,axis,theta):
 u=x-point
 return point+u*np.cos(theta)+np.cross(axis,u)*np.sin(theta)+np.outer(u@axis,axis)*(1-np.cos(theta))
p=Path('laca'); el,ac=xyz(p/'aminochrome_anion.xyz'); er,ref=xyz(p/'saddle.xyz')
assert [er[j] for j in [9,18,19,26]]==['O','H','O','O']
assert [el[j] for j in [6,8,5,7]]==['O','O','C','C']
ax=ref[19]-ref[9];ax/=np.linalg.norm(ax)
rows=[];written=[]
for site,idx in [('carbonyl6',[6,8,5,7]),('carbonyl8',[8,6,7,5])]:
 rot,tr=rigid(ac[idx],ref[[19,26,20,25]])
 z=ac@rot+tr;z+=ref[19]-z[idx[0]]
 for angle in (0,30,-30,60,-60,90,-90,180):
  q=twist(z,ref[19],ax,np.radians(angle))
  v=np.linalg.norm(ref[:18,None,:]-q[None,:,:],axis=2)
  hm=np.array(er[:18])!='H'; hl=np.array(el)!='H'
  minimum=float(v.min());heavy=float(v[hm,:][:,hl].min())
  hmin=float(min(np.linalg.norm(q[a]-ref[18]) for a in range(len(q)) if a!=idx[0]))
  good=minimum>=1.65 and heavy>=2.30 and hmin>=1.45
  tag=f'{site}_rot{angle:+04d}'
  if good:
   x=np.vstack([ref[:19],q]);labels=er[:19]+el
   (p/f'{tag}.xyz').write_text('37\nAssembly seed only: ascorbate + candidate semiquinone anion. Total charge -2, doublet.\n'+'\n'.join(f'{a} {u[0]:.9f} {u[1]:.9f} {u[2]:.9f}' for a,u in zip(labels,x))+'\n')
   written.append(tag)
  rows.append([tag,idx[0]+19,minimum,heavy,hmin,good,float(np.linalg.norm(ref[9]-q[idx[0]]))])
with (p/'seed_contacts.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['tag','acceptor_O_zero_based','min_interfragment_A_excluding_Htransfer','min_heavy_A','min_Htransfer_to_other_acceptor_A','passed_simple_clash_filter','O_O_A']);w.writerows(rows)
print('passed',written)
print((p/'seed_contacts.csv').read_text())
