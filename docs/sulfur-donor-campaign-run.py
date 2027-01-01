"""Bounded FREE-only Vitrify fixed-coordinate path screening. No paid balance allowed."""
import json,os,sys,time,subprocess,concurrent.futures,hashlib
from pathlib import Path
# import pre-existing transport without secrets written to disk, then override output context.
key=os.environ['VITRIFY_TRANSIENT_KEY']
def request(m):
 h=['Authorization: Bearer '+key,'Content-Type: application/json','Accept: application/json, text/event-stream','MCP-Protocol-Version: 2025-03-26']
 r=subprocess.run(['curl','-sS','--max-time','70','-X','POST','https://mcp.vitrify.ai/mcp','-H','@-','--data',json.dumps(m)],input=('\n'.join(h)+'\n').encode(),capture_output=True)
 if r.returncode:raise RuntimeError('transport error')
 v=[json.loads(l[5:]) for l in r.stdout.decode().splitlines() if l.startswith('data:')]
 x=(v[-1] if v else json.loads(r.stdout))
 if 'error'in x:raise RuntimeError('RPC error')
 return x.get('result',{})
def call(name,args):
 x=request({'jsonrpc':'2.0','id':1,'method':'tools/call','params':{'name':name,'arguments':args}})
 if x.get('isError'):raise RuntimeError('tool error')
 return x.get('structuredContent') or json.loads(x['content'][0]['text'])
def wait(x):
 if x.get('status') in ('queued','running','pending'):
  j=x['job_id']
  for i in range(120):
   time.sleep(4)
   try:r=call('get_result',{'job_id':j})
   except RuntimeError:continue
   if r.get('status') not in ('queued','running','pending'):return r
 return x
def recover(x):
 def scan(z):
  if isinstance(z,dict):
   if 'part' in z and 'omitted_characters' in z:
    r=call('get_result',{'job_id':x['job_id'],'part':z['part']})
    if 'download_url'in r:
     q=subprocess.check_output(['curl','-fsSL','--max-time','60',r['download_url']]).decode()
     try:q=json.loads(q)
     except:pass
    else:q=r['value']
    return q.get('value',q) if isinstance(q,dict) else q
   return {k:scan(v) for k,v in z.items() if k!='omitted'}
  if isinstance(z,list):return [scan(v) for v in z]
  return z
 return scan(x)
cases=json.load(open('inputs.json'))['cases'];bal=call('usage',{})['balance'];free=float(bal['free_usd']['remaining']);paid=float(bal['purchased_usd']['remaining']);assert free>220 and paid==0
print('free beginning',free,'purchased',paid,flush=True)
def safe(obj):
 if isinstance(obj,dict):return {k:safe(v) for k,v in obj.items() if k not in ['job_id','download_url','authorization','api_key']}
 if isinstance(obj,list):return [safe(v) for v in obj]
 return obj
def job(c):
 p=Path('path-'+c['label']+'.json');assert not p.exists()
 a={'xyz':[f['xyz'] for f in c['frames']],'charge':c['charge'],'multiplicity':c['multiplicity']}
 try:
  x=wait(call('energy_forces',a));r=safe(recover(x));assert 'results' in r and len(r['results'])==7
  p.write_text(json.dumps({'label':c['label'],'input_hashes':[f['sha256'] for f in c['frames']],'result':r},indent=2));print(c['label'],c['donor'],c['target'],r['relative_energies_kcal_mol'],flush=True)
 except Exception as e:
  p.write_text(json.dumps({'label':c['label'],'status':'failed','error_type':type(e).__name__},indent=2));print(c['label'],'failed',type(e).__name__,flush=True)
# Stop at first wave if unexpected spend or errors; max 16 path jobs, 7 frames per job, 2 in flight.
for i in range(0,len(cases),2):
 bal=call('usage',{})['balance'];assert bal['purchased_usd']['remaining']==0 and float(bal['free_usd']['remaining'])>max(220,free-2.0)
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(job,cases[i:i+2]))
 if i==0 and any(json.load(open('path-'+c['label']+'.json')).get('status')=='failed' for c in cases[:2]):break
bal=call('usage',{})['balance'];Path('usage-summary.json').write_text(json.dumps({'free_before_usd':free,'free_after_usd':bal['free_usd']['remaining'],'purchased_after_usd':bal['purchased_usd']['remaining']},indent=2));print('free ending',bal['free_usd']['remaining'],flush=True)
