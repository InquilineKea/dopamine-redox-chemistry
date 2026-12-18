"""Build ORCA input decks. There is no ORCA execution in this generator."""
from pathlib import Path
import sys,json,csv,numpy as np
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P))
import reweight as rw
d=P/'orca_decks';d.mkdir(exist_ok=True)
A=.529177210903
def from_h(p):
 z=rw.load(p);return z['labels'],z['xyz']*A
def from_x(p):
 a=[l.split() for l in p.read_text().splitlines()[2:] if l.strip()];return [x[0] for x in a],np.array([list(map(float,x[1:4])) for x in a])
def xyz(p,el,x,desc):
 p.write_text(f'{len(el)}\n{desc}\n'+'\n'.join(f'{a} {r[0]:.9f} {r[1]:.9f} {r[2]:.9f}' for a,r in zip(el,x))+'\n')
def shift_R(x,do,h,ac,R):
 y=x.copy();u=y[ac]-y[do];R0=np.linalg.norm(u);u/=R0
 # Entire fragments move rigidly. Transfer H placed between donor/acceptor shifts.
 y[:42]-=(R-R0)*u/2;y[42:]+=(R-R0)*u/2;y[h]=x[h]
 return y,u
def make(name,kws,geometry,charge,block='',seed=None):
 q=d/(name+'.inp');prefix='! UKS wB97M-V def2-SVP TightSCF RIJCOSX CPCM(Water)'
 # same electronic method as the archived fixed-geometry SVP comparator
 top=prefix+' '+kws+(' MORead' if seed else '')
 src=f'\n%moinp "{seed}"' if seed else ''
 q.write_text(f'{top}\n%pal nprocs 2 end\n%maxcore 750\n%scf MaxIter 180 end{src}\n{block}\n* xyzfile {charge} 2 {geometry}\n')
def dist(x,a,b):return float(np.linalg.norm(x[a]-x[b]))
table=[]
ids=(21,38,51)
for geom in ('reactant','saddle'):
 atoms,x=from_h(P/'inputs'/f'CGA_{geom}.hess')
 d0,h,b=ids;assert [atoms[i] for i in ids]==['O','H','O']
 for R in (2.42,2.50,2.58):
  y0,u=shift_R(x,d0,h,b,R)
  for s in ((0.,) if geom=='reactant' else (-.12,0.,+.12)):
   y=y0.copy();y[h]+=s*u
   oo=dist(y,d0,b);dh=dist(y,d0,h);ha=dist(y,b,h)
   assert abs(oo-R)<1.e-9 and oo<dh+ha
   tag=f'CGA_{geom}_R{R:.2f}_h{s:+.2f}'
   xyz(d/(tag+'.xyz'),atoms,y,'Input seed only. Not an optimized hybrid geometry.')
   # Stage 1: branch-resolved frozen cuts evaluate shape without pretending to optimize.
   for j in ('donor','acceptor'):
    make(tag+'_SP_'+j,'SP',tag+'.xyz',0,seed='CGA_seed_'+j+'.gbw')
   # Stage 2: independent same-R relaxed reference, and H-coordinate slices.
   constraints=f'%geom\n Constraints\n {{ B {d0} {b} {R:.6f} C }}\n'
   if geom=='saddle':
    constraints+=f' {{ B {d0} {h} {dh:.6f} C }}\n {{ B {b} {h} {ha:.6f} C }}\n'
   constraints+=' end\nend'
   for j in ('donor','acceptor'):
    make(tag+'_Opt_'+j,'Opt',tag+'.xyz',0,constraints,seed='CGA_seed_'+j+'.gbw')
   table.append([tag,oo,dh,ha,dh-ha])
with (d/'CGA_grid.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['tag','R_A','donor_H_A','H_acceptor_A','q_A']);w.writerows(table)
for site,ox in [('carbonyl6',25),('carbonyl8',27)]:
 for angle in ('+000','+180'):
    tag=site+'_rot'+angle
    atoms,x=from_x(P/'laca'/f'{tag}.xyz')
    assert [atoms[j] for j in (9,18,ox)]==['O','H','O']
    assert len(atoms)==37
    name='LACA_'+tag; xyz(d/(name+'.xyz'),atoms,x,'Unvalidated LACA assembly seed; charge -2, doublet.')
    # The dianion may require diffuse functions; use that basis for any target optimization.
    make(name+'_OptTS','OptTS',name+'.xyz',-2,f'%geom\n Calc_Hess true\n TS_Mode {{ B 18 {ox} }} end\nend')
    fn=d/(name+'_OptTS.inp')
    fn.write_text(fn.read_text().replace('def2-SVP','def2-TZVPPD'))
# Static validation: every named coordinate used by an input exists in this package.
for f in d.glob('*.inp'):
 tail=f.read_text().strip().splitlines()[-1];assert (d/tail.split()[-1]).exists(),f
print(len(table),'CGA geometries; ',len(list(d.glob('*.inp'))),'unexecuted ORCA decks')
