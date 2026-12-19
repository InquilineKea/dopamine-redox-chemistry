# Report 08 addendum: what the small MD pilots could and could not establish

## WordPress provenance
The nine curated notebook posts are kept outside experimental evidence. The original canonical links remain unchanged. The force-field and FAD valence posts were re-opened and are context for model validation, not substitutes for coordinates or verified dynamics. The notebook audit does not change their evidence classification.

## MD-3: explicit-water microdroplet alternative, not the requested bulk force-field runs
No OpenMM/OpenFF/ParmEd or validated authentic conjugate C–S / perthiyl radical force-field topology was available for these runs. Tested three explicit waters per model at two seeds, neutral singlet leukoaminochrome, authentic glutathionyl diol anion singlet and neutral cysteine perthiyl doublet. These are nonperiodic GFN2-xTB/ALPB-water microdroplets with a water-oxygen boundary, not TIP3P bulk dynamics. The conjugate lacks an explicit counterion in this pilot. No GSH equilibrium rescue, reaction rate or oxidant resistance is inferred.

On 0.20 ps trajectories the same-coordinate deletion control still masks more phenolic oxygen than H; SASA uses a 1.4 Å probe, 9,600 sphere points per atom, and does not count water as an occluder. For the two glutathionyl runs, median occlusion at the proximal phenol was 25.36/24.00 Å² (oxygen) versus 4.95/3.31 Å² (hydrogen). At the distal phenol it was 5.93/7.20 versus 0.91/3.34 Å². None of the retained conjugate frames met the implemented phenolic OH to peptide-oxygen hydrogen-bond criterion. The initial orientation may dominate. The thermal and sample-duration gates rule out a validated dynamic shielding claim.

## MD-1: aminochrome and dopaminequinone microhydration
Started from existing mapped coordinates, with two waters for aminochrome and one for dopaminequinone. The DOQ one-water approaches are geometry controls and cannot satisfy a two-water criterion. The aminochrome candidate wire requires every heavy distance ≤3.1 Å, each H···acceptor ≤2.2 Å and each D–H···A angle ≥135°. Tested a 0.25 fs sensitivity arm after temperature-gate failures at 0.5 fs. No pH, phosphate, periodic solvent, or production-strength statistics were simulated.

## Run audit
ASE 3.30.0 / tblite 0.8.0 GFN2-xTB, ALPB water, default quadrature, 310.15 K Langevin target, 6 Å droplet water-oxygen boundary. One CPU thread per independent run; no allocator memory cap. Bulk density is not applicable. Late mean uses every saved 5 fs sample after 50 fs (0.20 ps runs) or 250 fs (1 ps runs). Collected starts are not independent structural populations.

| Arm | Seed | Step fs | Span ps | Late mean K | Within 15 K? | Connectivity gate | Strict two-water fraction | Wall s | Peak MiB |
|---|---:|---:|---:|---:|---|---|---:|---:|---:|
| ac_wire | 104729 | 0.5 | 0.200 | 305.1 | pass | pass | 0.0% | 9.1 | 82.7 |
| ac_wire | 130363 | 0.5 | 0.200 | 273.7 | fail | pass | 0.0% | 9.2 | 82.9 |
| cys | 104729 | 0.5 | 0.200 | 341.0 | fail | pass | not applicable | 12.4 | 82.9 |
| cys | 130363 | 0.5 | 0.200 | 289.3 | fail | pass | not applicable | 10.3 | 82.9 |
| doq_water | 104729 | 0.5 | 0.200 | 271.7 | fail | pass | not applicable | 9.8 | 82.8 |
| doq_water | 130363 | 0.5 | 0.200 | 344.8 | fail | pass | not applicable | 7.6 | 82.8 |
| gst | 104729 | 0.5 | 0.200 | 284.9 | fail | pass | not applicable | 101.0 | 89.6 |
| gst | 130363 | 0.5 | 0.200 | 304.8 | pass | pass | not applicable | 104.3 | 89.8 |
| lac | 104729 | 0.5 | 0.200 | 251.5 | fail | pass | not applicable | 10.7 | 83.1 |
| lac | 130363 | 0.5 | 0.200 | 262.1 | fail | pass | not applicable | 11.1 | 83.1 |
| ac_wire | 104729 | 0.25 | 1.000 | 329.0 | fail | pass | 0.0% | 99.0 | 83.0 |
| ac_wire | 130363 | 0.25 | 1.000 | 334.4 | fail | pass | 0.0% | 107.2 | 83.1 |
| doq_water | 104729 | 0.25 | 1.000 | 305.3 | pass | pass | not applicable | 84.7 | 82.6 |
| doq_water | 130363 | 0.25 | 1.000 | 308.4 | pass | pass | not applicable | 65.5 | 83.0 |

## MD-2: structure-level acceptance gate
Parsed primary deposited structures 1D4A, 1DXO, 2F1O and 4CF6, checked canonical UniProt P15559 DBREF mappings, and refused unstated cofactor chemistry. Author numbering in all three WT files is one lower than canonical; canonical Pro187 is PDB 186. 4CF6 uses canonical numbering with Ser187 on both chains; its chain A ends at 273 and chain B includes Lys274. All deposited FAD instances have 53 resolved heavy atoms and no explicit cofactor H. The deposit alone does not specify the reduced hydrogens/force field needed for a reactive substrate model. Retain the reported biological dimer assignment instead of arbitrarily selecting asymmetric-unit chains.

| PDB | Same-chain FAD N5 to canonical residue 187 Cα range, Å | Nearest residue-187 heavy atom to any deposited FAD N5, Å |
|---|---:|---:|
| 1D4A | 17.66–17.82 | 16.48 |
| 1DXO | 17.34–17.38 | 16.24 |
| 2F1O | 17.16–17.54 | 16.09 |
| 4CF6 | 17.30–17.59 | 16.08 |

A 12–14 Å shell omits residue 187 entirely in all four deposited coordinate sets. Such a shell cannot directly test the proposed WT/P187S difference without matched full-dimer reference ensembles and reduced-flavin force-field validation. No protein production MD launched, no mechanism or kinetics inferred, no frame promoted to expensive calculations.

Public sources: https://www.rcsb.org/structure/1D4A ; https://www.rcsb.org/structure/1DXO ; https://www.rcsb.org/structure/2F1O ; https://www.rcsb.org/structure/4CF6 . The linked data include the manifest, reference SHA-256 values, per-frame CSVs and numerical settings.

## What would justify the next calculation?

- **MD-3:** Validate the authentic conjugate and radical topologies and charge models first. Then compare matched bulk-solvent replicates before claiming shielding in solution.
- **MD-1:** Use equilibrated explicit-solvent controls and a temperature-validated protocol before using a water wire to select a reactive calculation. Zero hits here do not exclude a bulk-solvent wire.
- **MD-2:** Use matched, biologically assigned dimers and redox-state-specific FAD parameters. Do not use a 14 Å shell centered on FAD N5 as a direct residue-187 test.

## Reproduce or audit

- [Scripts, molecular inputs and notebook manifest](scripts-and-inputs.json)
- [Original run metadata and sampled metric CSVs](run-metrics.json)
- [Derived trajectory statistics, shielding and NQO1 preflight](computed-results.json)

From a folder containing the downloaded JSON files, unpack the inputs and metrics:

```python
import json
from pathlib import Path

for name in ("scripts-and-inputs.json", "run-metrics.json"):
    for relative_path, content in json.loads(Path(name).read_text()).items():
        path = Path("replay") / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content.encode("utf-8"))
```

For the structure audit, put the four public PDB coordinate files from RCSB/wwPDB in `replay/md08/structures/` (for example, `1D4A.pdb`); compare SHA-256 to the structure records in the computed results. From `replay/md08`, run `python pdb_gate.py` and then `python summarize.py` with NumPy installed. The reproduced summary was checked against the original to numerical precision. For trajectory replay, use ASE 3.30.0 and tblite 0.8.0 plus its spin-polarization support, with one CPU thread. Use `python pilot.py ARM SEED 400` for the 0.5 fs arms and `python pilot_timestep_control.py ARM SEED 4000` for the 0.25 fs aminochrome and dopaminequinone arms, using the arm names and seeds in the run table. Move the unpacked `runs` and `runs-0p25fs` directories aside first: the trajectory writer appends to existing samples. Run `python shield_metrics.py` after generating the samples to repeat the same-coordinate SASA comparison. The archive includes recorded numerical metrics and inputs, not full trajectories.
