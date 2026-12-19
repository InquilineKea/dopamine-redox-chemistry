from pathlib import Path
import csv, subprocess, sys, zipfile, re
d=Path('thiol-controls')
subprocess.run([sys.executable,str(d/'collect_prelim_dft.py')],check=True)
species=list(csv.DictReader((d/'prelim_dft_species.csv').open()))
reactions=list(csv.DictReader((d/'prelim_dft_comparison.csv').open()))
good=[r for r in species if r['accepted']=='True']
complete=[r for r in reactions if r['status']=='accepted']
lines=[
 '# Preliminary DFT: thiol trapping and dithiol reduction',
 '',
 f'**Checkpoint:** {len(good)} accepted species out of 23 planned; {len(complete)} of {len(reactions)} balanced electronic reaction contrasts complete.',
 '',
 '## Method',
 '',
 '**PySCF 2.14.0, PBE/6-31+G, density-fitted Coulomb (DF-J, def2-universal-jfit), ddCOSMO water (ε = 78.3553, Lebedev order 7, lmax 3), PySCF XC grid level 0.** Closed-shell restricted calculations used fixed geometries from the preceding GFN2-xTB/ALPB-water conformer screen. The SCF energy/gradient thresholds were 3e-8 Eh / 1e-4. No geometry reoptimization, dispersion correction, thermal corrections, explicit solvent or transition states were included.',
 '',
 'Runs used one CPU thread sequentially, with 380 MB configured PySCF memory per job (not an RSS cap). Measured per-point wall times and peak RSS are in the species CSV. Numerical XC grid point counts are listed where recorded. The queue guards disk and RAM and uses a 380-second cap per point.',
 '',
 '## New balanced results',
 '',
]
if complete:
 lines+=['| Donor | Endpoint | Electronic ΔE (kcal/mol) |','|---|---|---:|']+[f"| {r['donor']} | {r['endpoint']} | {float(r['delta_E_kcalmol']):+.2f} |" for r in complete]
else:
 lines+=['No complete balanced contrast at this checkpoint. Absolute species energies cannot rank the traps.']
lines+=['','The panel separates cysteine/NAC/GSH addition, oxidation exchange of the adducts, and DHLA net two-H reduction. The GSH calculations are enzyme-free. Missing or rejected endpoints are listed explicitly rather than filled with results from a different model. A negative electronic endpoint difference is not a rate, activation barrier, solution free energy, or evidence of cellular detoxification.',
'','## Reproduce','','[Species ledger](prelim_dft_species.csv) · [Reaction ledger](prelim_dft_comparison.csv) · [Inputs, scripts and run records](prelim_dft_reproducibility.zip)',
'','Extract the archive into a clean directory. Use Python with PySCF 2.14.0 and ASE. From the extracted root run `mkdir -p thiol-controls/pbe/dft`, `python thiol-controls/pbe/run_serial.py`, then `python thiol-controls/collect_prelim_dft.py`. Existing JSON records are reused; move them aside if you want to recompute. The collector checks geometry hashes, convergence, and balance before combining energies.']
(d/'PRELIM_DFT.md').write_text('\n'.join(lines)+'\n')
with zipfile.ZipFile(d/'prelim_dft_reproducibility.zip','w',zipfile.ZIP_DEFLATED) as z:
 for name in ['build_prelim_checkpoint.py','collect_prelim_dft.py','thiol_control_comparison.csv','pbe/dft_panel.py','pbe/run_serial.py','pbe/run_status.jsonl']:
  if (d/name).exists():z.write(d/name)
 for p in sorted((d/'pbe/geom').glob('*')):z.write(p)
 for r in species:
  p=d/'pbe/dft'/(r['species']+'.json')
  for q in (p,p.with_suffix('.log')):
   if q.exists():
    s=q.read_text()
    s=re.sub(r'/workspace/[^\s"\x27]+','[workspace path omitted]',s)
    z.writestr(str(q),s)
