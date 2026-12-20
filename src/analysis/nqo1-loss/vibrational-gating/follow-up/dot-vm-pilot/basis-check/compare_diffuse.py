"""Read compact and diffuse numerical results; report only converged same-state differences."""
import csv,json,re
from pathlib import Path
from collections import defaultdict
K=627.509474
pairs=defaultdict(dict)
rows=[]
for folder in ('compact','compact_retry','diffuse_verify'):
 for p in sorted(Path(folder).glob('*.json')):
  d=json.loads(p.read_text())
  assert abs(d['spin_donor']+d['spin_transfer_H']+d['spin_acceptor']-1)<1e-5
  if not d['converged'] or abs(d['s2']-.75)>.10:continue
  d['jk']=d.get('jk','density fit')
  d['relative_kcalmol']=None
  pair=pairs[d['basis'],d['microstate']]
  assert not d['t'] in pair
  pair[d['t']]=d
  rows.append(d)

out={}
for key,p in sorted(pairs.items()):
 basis,state=key
 if .41 in p:
  for d in p.values():d['relative_kcalmol']=K*(d['E_Eh']-p[.41]['E_Eh'])
 if .41 in p and .50 in p:
  out[key]=(p[.50]['relative_kcalmol'],p[.41]['spin_donor'],p[.50]['spin_donor'])
  print(key,out[key])
  assert p[.41]['seed_sha256']==p[.50]['seed_sha256']
  assert all(abs(d['R_OO_A']-2.395)<1e-6 for d in p.values())
for basis in ('3-21g','6-31+g'):
 if {(basis,'neutral'),(basis,'anion')}<=out.keys():
  print(basis,'anion-minus-neutral cut contrast',out[basis,'anion'][0]-out[basis,'neutral'][0])

fn=Path('basis_comparison.csv')
if rows:
 with fn.open('w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader()
  w.writerows(sorted(rows,key=lambda d:(d['basis'],d['microstate'],d['t'])))
text=['| Basis | Acceptor | H fraction | Relative energy (kcal/mol) | Ascorbate spin | Acceptor spin | S² |','|---|---|---:|---:|---:|---:|---:|']
for d in sorted(rows,key=lambda d:(d['basis'],d['microstate'],d['t'])):
 ee=d['relative_kcalmol']; e='—' if ee is None else f'{ee:+.3f}'
 text.append(f"| {d['basis']} | {d['microstate']} | {d['t']:.2f} | {e} | {d['spin_donor']:.3f} | {d['spin_acceptor']:.3f} | {d['s2']:.4f} |")
Path('basis_table.md').write_text('\n'.join(text)+'\n')
for f in sorted(Path('diffuse_verify').glob('*.log')):
 t=f.read_text()
 a=re.findall(r'^cycle=.*?\|g\|=\s*(\S+)',t,re.M)
 print(f.name,'cycles',len(a),'last orbital gradient',a[-1] if a else None,'accepted',bool(re.search(r'^RESULT .*"converged": true',t,re.M)))
