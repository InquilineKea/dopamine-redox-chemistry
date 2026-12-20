"""Neutral semiquinone proton-placement seeds; no tautomer/population is assigned."""
from pathlib import Path
import numpy as np,csv
T=Path('laca')
D=Path('orca_decks')
rows=[]
for name,active_O,other_O,other_C in [
 ('carbonyl6',25,27,26),('carbonyl8',27,25,24)
]:
 for a in ['+000','+180']:
  job=f'{name}_rot{a}'
  src=T/(job+'.xyz');lines=[s.split() for s in src.read_text().splitlines()[2:] if s.strip()]
  labels=[l[0] for l in lines];xyz=np.array([list(map(float,l[1:4])) for l in lines])
  assert len(labels)==37 and [labels[i] for i in [9,18,active_O,other_O,other_C]]==['O','H','O','O','C']
  u=xyz[other_O]-xyz[other_C];u/=np.linalg.norm(u)
  # Aim away from other O to create a distinct, explicitly labeled initial tautomer.
  out=xyz[other_O]-xyz[active_O];out/=np.linalg.norm(out)
  for lab,v in [('outward',u),('toward_other_O',-out)]:
   g=.75*u+.66*v;g/=np.linalg.norm(g);h=xyz[other_O]+.99*g
   dist=np.linalg.norm(xyz-h,axis=1);dist[other_O]=99
   tag=f'LACA_neutralRad_{job}_{lab}'
   safe=dist.min()>1.30
   rows.append([tag,active_O,other_O,float(dist.min()),safe])
   if not safe:continue
   xx=np.vstack([xyz,h]); el=labels+['H']
   (D/(tag+'.xyz')).write_text('38\nUnoptimized O-protonated neutral acceptor assembly; charge -1, doublet.\n'+'\n'.join(f'{z} {v[0]:.9f} {v[1]:.9f} {v[2]:.9f}' for z,v in zip(el,xx))+'\n')
   (D/(tag+'_OptTS.inp')).write_text(f'! UKS wB97M-V def2-TZVPPD TightSCF RIJCOSX CPCM(Water) OptTS\n%pal nprocs 2 end\n%maxcore 750\n%scf MaxIter 180 end\n%geom\n Calc_Hess true\n TS_Mode {{ B 18 {active_O} }} end\nend\n* xyzfile -1 2 {tag}.xyz\n')
with (D/'neutral_microstate_seeds.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['tag','active_O_zero_based','protonated_O_zero_based','minimum_nonbonded_new_H_A','passes_clash_screen']);w.writerows(rows)
print('accepted',sum(r[-1] for r in rows),'of',len(rows))
