"""Summarize only numerically accepted same-stoichiometry cuts."""
import json, sys, csv
from collections import defaultdict
from pathlib import Path
K=627.509474
accepted=defaultdict(list)
rows=[]
for p in Path('.').glob('*/*.json'):
 try:d=json.loads(p.read_text())
 except (json.JSONDecodeError,OSError):continue
 if 'R_OO_A' not in d: continue
 d['method_dir']=p.parent.name
 assert abs(d['spin_donor']+d['spin_transfer_H']+d['spin_acceptor']-1)<1e-5
 d['accepted']=d['converged'] and abs(d['s2']-.75)<=.10
 d['relative_kcalmol']=None
 if d['accepted']:accepted[(d['basis'],d['microstate'],d['R_OO_A'],d['tag'].rsplit('_',1)[-1])].append(d)
 rows.append(d)
rows.sort(key=lambda d:(d['method_dir'],d['microstate'],d['R_OO_A'],d['t']))
for k, xs in sorted(accepted.items()):
 ref=next((x for x in xs if x['t']==.41),None)
 for d in sorted(xs,key=lambda d:d['t']):
    if ref:d['relative_kcalmol']=(d['E_Eh']-ref['E_Eh'])*K
    print(k,d['t'],d['relative_kcalmol'],d['spin_donor'],d['spin_acceptor'],d['s2'])
 if len(xs)==3:
    print('endpoint donor spin change',k, next(d for d in xs if d['t']==.59)['spin_donor']-next(d for d in xs if d['t']==.41)['spin_donor'])
if rows:
 with open('matched_results.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
