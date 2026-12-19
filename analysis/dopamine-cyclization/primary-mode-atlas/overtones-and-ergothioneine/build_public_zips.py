from pathlib import Path
import zipfile, json, re, hashlib
P=Path('public')
def sanitize(b,name):
 if not name.endswith(('.log','.md','.json','.csv','.txt','.py')):return b
 s=b.decode('utf-8',errors='replace')
 s=re.sub(r'System: uname_result\([^\n]+','System: Linux x86_64',s)
 s=re.sub(r'/workspace/shared/(?:egt-panel|egt-next)/','./',s)
 s=re.sub(r'/workspace/scratch/[^\s"\']+','[workdir]',s)
 s=re.sub(r'/home/agent/[^\s"\']+','[home]',s)
 return s.encode()
def archive(name, entries):
 manifest={}
 with zipfile.ZipFile(P/name,'w',zipfile.ZIP_DEFLATED) as z:
  for n,t in sorted(entries.items()):
   b=sanitize(t,n);z.writestr(n,b);manifest[n]=hashlib.sha256(b).hexdigest()
  z.writestr('sha256_manifest.json',json.dumps(manifest,indent=2)+'\n')
def read(xs):return {str(x):Path(x).read_bytes() for x in xs if Path(x).is_file()}
v=read(['cyclize.py','overtone.py','overtone_more.py','hinge_pair.py','plot_panel.py','work/atlas_mode_input.csv','work/all_overtone_levels.csv','work/all_overtone_points.csv','work/hinge_resonance.json','work/hinge_resonance_2d_grid.npz'])
for k in ['DA','DOQ','LEUCO','AC']:
 v|=read([f'data_branches/{k}.xyz',f'data_branches/{k}_raw_hessian.npy'])
p=Path('hybrid_relay/proton/two_water/mapped')
v|=read([p/'two_water_relay.band.xyz',p/'relay_candidate_Hessian_eV_A2.npy'])
v['README.md']=b'Run overtone.py, overtone_more.py, hinge_pair.py, and plot_panel.py from the extracted root. Requires Python 3, NumPy, SciPy, ASE, TBLite and Matplotlib. Supplementary scan scripts save their direct grids and numerical-gate readouts in work/. Results are uncoupled 1D estimates except the explicitly labelled two-mode test; no intensities.\n'
archive('overtone-reproduction.zip',v)
l=read(['cyclize.py','prepare_egt.py','summarize_redox.py','work/egt_conformers.json','work/egt_input.json','work/egt_reaction_scores.csv','work/egt_single_points.csv'])
l|=read(Path('work').glob('EGT*.xyz'))
l|=read([Path('work/O2.xyz')]+list(Path('data_branches').glob('*.xyz'))+list(Path('panel').glob('*SQ.xyz'))+list(Path('work').glob('dft_*.log'))+list(Path('work/dft').glob('*.json')))
src=Path('redox.py').read_text().replace('PBE/6-31+G*','LDA,VWN/6-31+G*').replace("mf.with_solvent.eps=78.3553","mf.xc='lda,vwn'\n   mf.with_solvent.eps=78.3553")
assert "mf.xc='lda,vwn'" in src
l['redox.py']=src.encode()
for n,b in list(l.items()):
 if n.startswith('work/dft') or n.endswith('egt_single_points.csv'):
  l[n]=b.replace(b'PBE/6-31+G*',b'LDA,VWN/6-31+G*') if not n.endswith('.csv') else b.replace(b'PBE/6-31+G*',b'LDA-VWN/6-31+G*')
l['README.md']=(P/'METHOD_CORRECTION.md').read_bytes()+b'\nThis archive preserves the initial numbers and explicitly selects LDA/VWN in the reproducer. Raw convergence information is retained; the method label was corrected. It is not the relaxed PBE/PBE0 follow-up.\n'
archive('legacy-lda-reproduction.zip',l)
v={}
with zipfile.ZipFile('/workspace/shared/Ergothioneine_Relaxed_Hybrid_DFT.zip') as zin:
 for n in zin.namelist():
  if n=='sha256_manifest.json' or n.endswith('.png'): continue
  v[n]=zin.read(n)
archive('relaxed-hybrid-reproduction.zip',v)
