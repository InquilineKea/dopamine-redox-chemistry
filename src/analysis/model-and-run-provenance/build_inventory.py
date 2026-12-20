"""Index only tracked project artifacts. Never infer missing run settings."""
import csv, hashlib, json, re, subprocess
from collections import Counter
from pathlib import Path
import sys
root=Path(sys.argv[1]).resolve()
out=Path(sys.argv[2]).resolve()
out.mkdir(parents=True,exist_ok=True)
tracked=sorted(subprocess.check_output(['git','ls-files','-z'],cwd=root).decode().strip('\0').split('\0'))
tracked=[x for x in tracked if x.startswith(('src/analysis/','src/record/','src/data/')) and not x.startswith('src/analysis/model-and-run-provenance/') and (root/x).is_file()]
N='not recorded'
def write(name,rows):
 assert rows
 with (out/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
  w.writeheader();w.writerows(rows)
def hit(pattern,s):
 m=re.search(pattern,s,re.I|re.M)
 return m[1].strip() if m else N
keys=re.compile(r'^(?:engine|program|software|version|model(?:_name|_id)?|functional|method(?:_tag|_label)?|basis(?:_set)?|solvent(?:_model)?|(?:configured_)?(?:xc_)?grid(?:_level|_preset|_points)?|(?:configured_)?threads|nprocs|maxcore|load|.*memory.*|peak.*rss.*|.*wall.*|.*runtime.*|.*scratch.*|charge|multiplicity|spin|scf(?:_status|_cycles)?|geometry(?:_source)?|status|converged)$',re.I)
def objects(x):
 if isinstance(x,list):
  for y in x: yield from objects(y)
 elif isinstance(x,dict):
  yield x
  for y in x.values(): yield from objects(y)
tables=[];logs=[]
for name in tracked:
 p=root/name
 ext=p.suffix.lower()
 if ext not in ('.csv','.tsv','.json','.jsonl','.out','.log','.zip','.gz'):continue
 raw=p.read_bytes()
 r=dict(source=name,format=ext[1:],records='not applicable',model_and_run_fields='',sha256=hashlib.sha256(raw).hexdigest())
 if ext in ('.csv','.tsv','.json','.jsonl'):
  s=raw.decode('utf-8-sig')
  if ext in ('.csv','.tsv'):
   rd=csv.DictReader(s.splitlines(),delimiter='\t' if ext=='.tsv' else ',')
   r['records']=sum(1 for _ in rd); names=rd.fieldnames or []
  else:
   j=json.loads(s) if ext=='.json' else [json.loads(l) for l in s.splitlines() if l.strip()]
   r['records']=len(j) if isinstance(j,list) else 'nested object'
   names=sorted({k for x in objects(j) for k in x})
  r['model_and_run_fields']='; '.join(k for k in names if keys.fullmatch(k)) or N
 tables.append(r)
 if ext!='.out':continue
 s=raw.decode(errors='replace')
 if not re.search(r'Program Version\s+[\d.]+',s):continue
 deck='\n'.join(re.findall(r'^\s*\|\s*\d+>\s*(.*)$',s,re.M))
 header=hit(r'^\s*!([^\n]+)',deck)
 # Keep archived route keywords, but never copy a host, path, or user-supplied comment.
 header=' '.join(t for t in header.split() if not any(a in t for a in ('/','\\','@')) or re.fullmatch(r'revDSD-PBEP86-D4/2021',t,re.I))
 cc=hit(r'\b(DLPNO-CCSD(?:\(T[01]?\))?)',header)
 method=cc if cc!=N else hit(r'\b(r2SCAN-3c|r2SCAN|revDSD-PBEP86-D4/2021|WB97M-V|WB97X-D4|PBE0|PBE|B3LYP)\b',header)
 xc=hit(r'\b(DEFGRID[123]|GRID\d+)\b',header)
 if xc==N and cc!=N and method==cc: xc='not applicable to HF-reference correlation; RIJCOSX can have separate COSX grids'
 buckets={}; cat='unclassified'
 for line in s.splitlines():
  t=line.strip()
  x=re.fullmatch(r'(DFT|COSX|NL) GRID GENERATION',t,re.I)
  if x:cat=x[1].upper()
  x=re.fullmatch(r'GRIDX\s+([123])',t,re.I)
  if x:cat='COSX'+x[1]
  x=re.search(r'Total number of grid points\s*\.{2,}\s*([\d,]+)',t,re.I)
  if x:buckets.setdefault(cat,set()).add(int(x[1].replace(',','')))
 def counts(k): return ';'.join(map(str,sorted(buckets.get(k,[])))) or N
 wm=re.search(r'TOTAL RUN TIME:\s*(\d+) days?\s+(\d+) hours?\s+(\d+) minutes?\s+(\d+) seconds?\s+(\d+) msec',s)
 wall=N
 if wm:
  d,h,m,sec,ms=map(int,wm.groups());wall=d*86400+h*3600+m*60+sec+ms/1000
 normal='ORCA TERMINATED NORMALLY' in s
 versions=hit(r'Program Version\s+([\d.]+)',s)
 basis=hit(r'Your calculation utilizes the basis:\s*([\w+.-]+)',s)
 pal=hit(r'\bnprocs\s+(\d+)',deck)
 if pal==N:pal=hit(r'\bPAL(\d+)\b',header)
 maxcore=hit(r'%maxcore\s+(\d+)',deck)
 if maxcore==N:maxcore=hit(r'NOTE: MaxCore=(\d+)',s)
 sol=hit(r'\b((?:CPCM|SMD)(?:\([^)]*\))?)',header)
 stages='; '.join(dict.fromkeys(re.findall(r'\b(?:OptTS|TightOpt|Opt|NumFreq|AnFreq|Freq|IRC|SP)\b',header,re.I)))
 pno=hit(r'\b(TightPNO|NormalPNO|LoosePNO)\b',header)
 logs.append(dict(source=name,status='normal termination' if normal else 'no normal termination observed',engine='ORCA '+versions,method=method,orca_route_keywords=header,main_basis=basis,solvent=sol,PNO=pno,job_stage=stages or ('single point by default' if header!='not recorded' else N),charge_multiplicity=hit(r'^\s*\*\s*xyz(?:file)?\s+([-+]?\d+\s+\d+)\b',deck),configured_xc_grid=xc,xc_points=counts('DFT'),cosx_grid1_points=counts('COSX1'),cosx_grid2_points=counts('COSX2'),cosx_grid3_points=counts('COSX3'),cosx_unspecified_stage_points=counts('COSX'),nl_points=counts('NL'),unclassified_points=counts('unclassified'),processes=pal,MaxCore_MB_per_process=maxcore,wall_seconds=wall,whole_job_peak_RSS_MiB=N,scratch_peak_MiB=N,final_E_Eh=(re.findall(r'FINAL SINGLE POINT ENERGY\s+([-+.\deE]+)',s) or [N])[-1] if normal else N,output_sha256=r['sha256']))
write('archived_orca_outputs.csv',logs)
write('machine_readable_sources.csv',tables)
print(json.dumps({'raw_orca_outputs':len(logs),'normally_terminated':sum(x['status']=='normal termination' for x in logs),'machine_readable_sources':len(tables),'formats':dict(Counter(x['format'] for x in tables))}))
# Where published JSON directly labels a numerical point and its method,
# retain the most useful scalar fields verbatim with a JSON Pointer.
def walk(v,ptr=''):
 if isinstance(v,dict):
  yield ptr,v
  for k,x in v.items(): yield from walk(x,ptr+'/'+k.replace('~','~0').replace('/','~1'))
 elif isinstance(v,list):
  for i,x in enumerate(v): yield from walk(x,ptr+'/'+str(i))
def pick(d,*keys):
 for k in keys:
  v=d.get(k)
  if isinstance(v,(int,float,bool)):return v
  if isinstance(v,str) and v.strip() and len(v)<420 and not re.search(r'(/workspace/|/home/|[A-Z]:\\|file://|\.codex/)',v):return v
 return N
rows=[]
for name in tracked:
 if not name.endswith('.json'):continue
 j=json.loads((root/name).read_text())
 for ptr,d in walk(j):
  energy=pick(d,'energy_Eh','energy_eh','E_Eh','energy_hartree','e_tot')
  if not isinstance(energy,(int,float)) or isinstance(energy,bool):continue
  cfg=d
  if name.startswith('src/analysis/reactive-metabolite-screen/') and re.fullmatch(r'/data/\d+',ptr):
   cfg={**{k:j[k] for k in ('pyscf','basis','xc_grid_level','threads','configured_LOAD_MB','solvent') if k in j},**d}
  method=pick(cfg,'model','method','functional','xc')
  # Parent model fields are not inherited in other archives by assumption.
  if method==N:continue
  if len(ptr)>320 or re.search(r'(/workspace/|/home/|[A-Z]:\\|file://|\.codex/)',ptr):continue
  engine=pick(cfg,'engine','software','program','pyscf')
  if 'pyscf' in cfg and engine==cfg['pyscf']:engine='PySCF '+str(engine)
  rows.append(dict(source=name,json_pointer=ptr,point=pick(d,'key','id','role','label','index','species'),engine=engine,model_as_archived=method,basis_explicit=pick(cfg,'basis','basis_set'),solvent_explicit=pick(cfg,'solvent','solvent_model'),geometry_sha256=pick(cfg,'geometry_sha256'),charge=pick(cfg,'charge'),multiplicity=pick(cfg,'multiplicity'),s2=pick(cfg,'S2','s2'),xc_grid_level=pick(cfg,'xc_grid_level','grid_level'),xc_points=pick(cfg,'xc_grid_points','grid_points'),threads=pick(cfg,'threads','nthreads'),configured_mem_MB=pick(cfg,'configured_LOAD_MB','configured_ram_MB','configured_MB','max_memory_mb','load_mb'),peak_RSS_MiB=pick(cfg,'peak_RSS_MiB','peak_rss_MiB','peak_rss_mib'),reported_wall_s=pick(cfg,'wall_s','wall_seconds'),energy_gradient_seconds=pick(cfg,'seconds_energy_and_gradient'),converged_as_reported=pick(cfg,'converged','scf_converged'),accepted_as_reported=pick(cfg,'accepted'),energy_Eh=energy))
write('explicit_json_energy_points.csv',rows)
print('Explicitly labeled JSON energy points:',len(rows))
