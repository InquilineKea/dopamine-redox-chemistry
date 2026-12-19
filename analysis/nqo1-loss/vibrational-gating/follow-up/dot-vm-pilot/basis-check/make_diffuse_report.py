import csv,re,json
from pathlib import Path
p=Path('basis_comparison.csv')
rows=list(csv.DictReader(p.open())) if p.exists() else []
n=sum(x['basis']=='6-31+g' for x in rows)
s="""# Diffuse-basis check of the matched ascorbate/quinone-radical cut

This follow-up reuses the four [compact-basis geometries and analysis](../matched-cuts/RESULTS.md). O⋯O is 2.395 Å, projected H position is either 0.41 or 0.50, and all other atoms are frozen. The O-protonated neutral **acceptor** gives a net −1 doublet complex with AscH⁻; the radical-anion acceptor gives a net −2 doublet. Energies are differenced *within* each complex only.

- **Method:** PySCF 2.15.1 DF-UKS/PBE0/6-31+G, explicit def2-universal-jkfit, grid level 0, C-PCM water (78.3553, 50 angular cavity points per atom), cached fixed-geometry solvent potential. Initial density was projected from the converged compact (3-21G) point of the same charge and geometry. Convergence controls: target ΔE ≤ 1e−7 Eh and orbital gradient ≤ 8e−5; retain numerically converged results with |⟨S²⟩−0.75| ≤ 0.10 and integrated spin 1. No independent localized guesses or internal SCF stability checks were performed. Compact and diffuse runs use different fitting choices; this is a model sensitivity check, not an isolated orbital-basis error decomposition.
- **Resources:** existing Dot VM; bounded, CPU-only runs, no paid compute. Initial direct-integral donor-side attempts were stopped before the first iteration finished; RI fitting was selected to make the same four geometries tractable.
- A midpoint electronic-energy difference is **not** a saddle barrier, free energy, rate, or isotope effect. A Mulliken fragment population is basis dependent and not an experimental spin density.

## Accepted points
"""
s+='\n'+Path('basis_table.md').read_text()
s+=f'\nCompleted diffuse-basis points: **{n}/4**.\n'
for state in ('neutral','anion'):
 d={float(x['t']):x for x in rows if x['basis']=='6-31+g' and x['microstate']==state}
 if {.41,.50}<=d.keys():
  a,b=d[.41],d[.50]
  s+=f"\n- {state.capitalize()}: ΔE donor→midpoint **{float(b['relative_kcalmol']):+.3f} kcal/mol**; ascorbate spin {float(a['spin_donor']):.3f}→{float(b['spin_donor']):.3f}.\n"
s+="\n## Attempt ledger\n\n| Run | Completed iterations | Last logged gradient | Solver converged |\n|---|---:|---:|---|\n"
for folder in ('diffuse_direct_stopped','diffuse_verify'):
 for f in sorted(Path(folder).glob('*.log')):
  t=f.read_text()
  a=re.findall(r'^cycle=.*?\|g\|=\s*(\S+)',t,re.M)
  ok=re.search(r'^RESULT .*"converged": true',t,re.M) is not None
  s+=f"| {folder}/{f.name} | {len(a)} | {a[-1] if a else '—'} | {ok} |\n"
s+="\nThe diffuse-basis numerical check, even if completed, does not validate an independently seeded electronic branch or a relaxed transition state. The full distance grid remains gated on those tests.\n"
s+="\nTo reproduce: unzip the original input kit and regenerate the four compact-basis final densities with the [compact runner](../matched-cuts/matched.py). Put those files in `compact/` (0.41) and `compact_retry/` (0.50), as in `run_verify_ri.sh`. From that working directory use `OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=1 python diffuse_verify.py neutral --basis 6-31+g --jk df --label diffuse_verify --cache --threads 3 --fractions .41 --seed-basis 3-21g --seed compact/neutral_2.395_0.41_forward_final.npz`. Repeat for each charge and H geometry. Large binary density checkpoints are not stored in this repository. Rotor and atom mapping are unchanged from the compact pilot.\n"
Path('DIFFUSE_RESULTS.md').write_text(s)
