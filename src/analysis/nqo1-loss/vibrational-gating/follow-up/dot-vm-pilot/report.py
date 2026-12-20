from pathlib import Path
import json
rows=[]
for p in ('fragment.log','neutral_retry.log'):
 if Path(p).exists():
  rows.extend(json.loads(l.partition(' ')[2]) for l in Path(p).read_text().splitlines() if l.startswith('MONOMER '))
for x in rows:
 assert sum(x['nelec'])==79 and x['nelec']==[40,39]
 assert abs(sum(x['spin'])-1)<1e-4
assert len({x['charge'] for x in rows})==len(rows)
Path('fragment.jsonl').write_text(''.join(json.dumps(x,sort_keys=True)+'\n' for x in rows))
s='\n## Numerical results\n\n| Acceptor | Charge | Converged | ⟨S²⟩ | Mulliken spin, O6 | Mulliken spin, O8 | Peak RSS (MiB) |\n|---|---:|---|---:|---:|---:|---:|\n'
for x in rows:
 s+=f"| {'O-protonated radical' if x['charge']==0 else 'Radical anion'} | {x['charge']} | {x['converged']} | {x['s2']:.5f} | {x['spin'][6]:.5f} | {x['spin'][8]:.5f} | {x['peak_rss_kib']/1024:.1f} |\n"
s+='\nNo assembled ascorbate–acceptor point converged to the requested SCF thresholds in the allowed time. No barrier, free energy, kinetic isotope effect, or solvent-dependent rate follows. The original ORCA `OptTS` inputs were not executed on this machine. The first 150-second sequential fragment attempt finished the anion but timed out on the neutral. The neutral was then retried as a standalone job with the same settings.\n'
if len(rows)==2 and all(x['converged'] for x in rows):
 a,n=sorted(rows,key=lambda x:x['charge'])
 s+=f"\nAdding H⁺ at O8 changes O8 spin by {n['spin'][8]-a['spin'][8]:+.3f} and O6 by {n['spin'][6]-a['spin'][6]:+.3f} at fixed heavy-atom geometry. This establishes a local electronic difference in these two modeled structures, not the actual spin distribution in solution.\n"
else:s+='\nA matched O-protonation spin difference could not be established.\n'
Path('README.md').write_text(Path('README.template').read_text()+s)
