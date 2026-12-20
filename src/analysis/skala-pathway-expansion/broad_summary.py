import json,csv
from collections import Counter
from pathlib import Path
from math import isfinite
P=Path('broad')
M={r['tag']:r for r in json.loads((P/'manifest.json').read_text())}
A={}
details=[]
for t,m in M.items():
 p=P/'results'/f'{t}_water_compact.json'
 if not p.exists():continue
 r=json.loads(p.read_text()); s=(m['spin']*(m['spin']+2)/4)
 ok=bool(r.get('converged')) and abs(r.get('S2',999)-s)<0.23 and r.get('source_sha256')==m['sha256'] and isfinite(r.get('total_Eh',float('nan')))
 details.append(dict(tag=t,charge=m['q'],multiplicity=m['spin']+1,source=m['source'],electronic_Eh=r['total_Eh'],S2=r.get('S2'),converged=bool(r.get('converged')),accepted=ok,time_s=r.get('time_s'),source_sha256=m['sha256']))
 if ok:A[t]=r
rows=[]
def put(label,group,L,R,unit='kcal/mol',compare_charge=True,note=''):
 if not all(t in A for t in L+R):return
 a=Counter(e for t in L for e in A[t]['formula']);b=Counter(e for t in R for e in A[t]['formula'])
 if a!=b: raise ValueError((label,L,R,a,b))
 ql=sum(M[t]['q'] for t in L);qr=sum(M[t]['q'] for t in R)
 if compare_charge and ql!=qr:raise ValueError((label,L,R,ql,qr))
 u=627.509474 if unit=='kcal/mol' else 27.211386245988
 e=(sum(A[t]['total_Eh'] for t in R)-sum(A[t]['total_Eh'] for t in L))*u
 rows.append(dict(group=group,contrast=label,initial=' + '.join(L),final=' + '.join(R),delta=round(e,5),units=unit,note=note))
for tag,name in [('CLOSE_XTB','Archived ring-closure candidate'),('OPEN_DESCENT','Archived open-side descent snapshot'),('CLOSED_ADDUCT','Archived closed-side descent snapshot'),('LEUCO','Leukoaminochrome')]:
 put(name,'Fixed neutral cyclization comparisons',['DOQ'],[tag],note='Fixed geometry relative to separate archived neutral DOQ; no Skala saddle verification')
for tag,name in [('RELAY_INTERIOR_PEAK','Archived interior NEB point'),('RELAY_END','Archived relay endpoint')]:
 put(name,'Fixed explicit two-water snapshots',['RELAY_START'],[tag],note='An energy difference on archived xTB path; no Skala TS or proton transfer validation')
for a,name in [('AA','allyl'),('PP','n-propyl')]:
 for n in (2,3,4):
  put(f'{name} S{n}: carbon minus terminal-S products','Polysulfide branch contrasts',[f'{a}_Me2',f'{a}_tail{n-1}'],[f'{a}_Me1',f'{a}_tail{n}'],note='Balanced endpoint contrast; common starting reactants cancel')
  put(f'{name} S{n}: terminal-S exchange','Polysulfide exchange',['MeS_anion',f'{a}_pair{n}'],[f'{a}_Me2',f'{a}_tail{n-1}'])
  put(f'{name} S{n}: carbon exchange','Polysulfide exchange',['MeS_anion',f'{a}_pair{n}'],[f'{a}_Me1',f'{a}_tail{n}'])
  if n>=3:put(f'{name} S{n}: inward-S minus terminal-S products','Polysulfide branch contrasts',[f'{a}_Me2',f'{a}_tail{n-1}'],[f'{a}_Me3',f'{a}_tail{n-2}'])
put('S8 electron attachment at intact geometry','S8 electron attachment',['S8_neutral_water'],['S8_radical_at_neutral_water'],'eV',False,'Final minus initial, zero free-electron energy convention; not solution potential')
put('S8 radical-anion relaxation','S8 electron attachment',['S8_radical_at_neutral_water'],['S8_radical_water'],'eV',True,'Fixed geometry comparison between archived intact and elongated anion structures')
put('S8 + methylthiolate formal addition','Polysulfide exchange',['S8_neutral_water','MeS_anion'],['MeS9_anion'],note='No ring-opening pathway, barrier, or kinetics established')
for q0,q1 in [('DOQ','DOQ_SQA'),('AC','AC_SQA')]:
 put(q0+' intact vertical attachment','Dopamine electron attachment',[q0],[q1],'eV',False,'Zero free-electron energy convention; not a solution redox potential')
for d in ('CysSSH','GSH','GSSH','H2S','H2S2','H2S3','DHLA'):
 for y,h in [('DA_SQ','DA'),('LEUCO_SQ','LEUCO')]:
  put(f'{d} with {y}','Donor HAT electronic endpoint',['DON_'+d,y],['DON_'+d+'_rad',h])
q=Path('broad/allium/reactions.json')
if not q.is_file():q=Path('reference/allium_reactions.json')
sm={r['smiles']:r['tag'] for r in M.values() if 'smiles' in r}
for i,r in enumerate(json.loads(q.read_text())):
 if all(x in sm for x in r['left']+r['right']):
  put(f"{r['family']} / {r['substituent']} / {r['path']}",'Allium balanced endpoints',[sm[x] for x in r['left']],[sm[x] for x in r['right']])
def write(fn,x):
 if not x:return
 with (P/fn).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(x[0]))
  w.writeheader();w.writerows(x)
write('scores.csv',details);write('contrasts.csv',rows)
print(json.dumps({'inventory':len(M),'result_records':len(details),'accepted':len(A),'contrasts':rows},indent=2))
