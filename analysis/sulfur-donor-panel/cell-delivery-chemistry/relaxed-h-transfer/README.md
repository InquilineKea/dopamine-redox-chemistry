# Relaxed H-transfer grids: allyl perthiol vs ascorbate

Neutral dopamine semiquinone is shared across both donors. Donor microstates are neutral allyl perthiol and monoanionic ascorbate. This is an orientation-sensitive **spin-polarized GFN2-xTB / ALPB water electronic screening calculation**, not a DFT path, barrier, solution free energy, or rate.

We vary donor–H and acceptor–H distances as two coordinates, allowing all other degrees of freedom to relax. Five transfer points sample each chosen sum of the bond distances; independent incoming orientations tilt on either side of the catechol plane. Each point was started from its own seed; relaxed points may find different encounter wells. A complete local profile can seed a saddle search, but its maximum is not a stationary point by construction.

- **grid:** exact ASE FixInternals distance constraints; maximum requested force 0.035 eV/Å, at most 210 BFGS steps. Constraint-solver failures remain visible.
- **soft/tight:** same two distance targets, harmonic penalties of 40 and 75 eV/Å², respectively; target tolerances 0.045 and 0.040 Å, force threshold 0.045 eV/Å and 245-step limit. The raw electronic energy without the artificial penalty is tabulated. Tight repeats start from soft geometries where available.
- **Acceptance:** optimizer convergence, preserved heavy-atom connectivity, no H captured by the wrong atom, two distances within defined tolerance. Peak process RSS and per-point elapsed wall time are in the CSV. Each point requested one CPU thread. Independent orientations ran in parallel; the running modafinil DFT force check was not cancelled.

Checkpoint: 20/40 exact points, 10/20 soft points and 17/20 tighter points accepted in the completed grid.

## Profiles, electronic kcal/mol relative to that same profile's donor-like node

| Protocol | Donor | Sum profile | Orientation | Node 0 | Node 1 | Node 2 | Node 3 | Node 4 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| grid | allylSSH | 0 | 0 | — | — | — | — | — |
| grid | allylSSH | 0 | 1 | — | — | — | — | — |
| grid | allylSSH | 1 | 0 | — | — | — | — | — |
| grid | allylSSH | 1 | 1 | — | — | — | — | — |
| grid | ascH | 0 | 0 | +0.00 | — | — | +2.59 | — |
| grid | ascH | 0 | 1 | +0.00 | +11.18 | +13.72 | +2.06 | -10.91 |
| grid | ascH | 1 | 0 | +0.00 | — | — | +15.43 | -13.04 |
| grid | ascH | 1 | 1 | +0.00 | +20.12 | +19.54 | +9.42 | — |
| soft | allylSSH | 0 | 0 | +0.00 | +2.99 | — | — | -15.46 |
| soft | allylSSH | 0 | 1 | +0.00 | +2.12 | — | — | -17.29 |
| soft | ascH | 0 | 0 | +0.00 | — | — | — | -13.99 |
| soft | ascH | 0 | 1 | +0.00 | — | — | — | -11.06 |
| tight | allylSSH | 0 | 0 | +0.00 | +3.55 | -0.19 | -11.31 | -15.40 |
| tight | allylSSH | 0 | 1 | +0.00 | +2.73 | +1.30 | -10.01 | -17.26 |
| tight | ascH | 0 | 0 | +0.00 | +4.50 | +9.72 | — | -14.01 |
| tight | ascH | 0 | 1 | +0.00 | — | +13.18 | — | -10.72 |

A dash is not zero: either that point or its donor-like reference is missing/rejected. These numbers must not be ranked across different constraints, encounter orientations, charge states, or profiles as if they shared a free-energy origin.

## Unconstrained saddle validation

- **ascH_ascH_0_1_2**: candidate not verified: IRC gates not all met; appreciable imaginary frequencies: 784.3i. forward → acceptor, converged=False, skeleton retained=True; reverse → acceptor, converged=False, skeleton retained=True.
- **retry_allylSSH_0_0_1**: failed the appreciable H-transfer-mode gate; appreciable imaginary frequencies: none recorded. 
- **retry_allylSSH_0_1_1**: failed the appreciable H-transfer-mode gate; appreciable imaginary frequencies: none recorded. 
- **tight_allylSSH_0_1_1**: failed the appreciable H-transfer-mode gate; appreciable imaginary frequencies: none recorded. 

## Product-resolved validation, not done in this computation

Use matched oxygenated and oxygen-limited *cell-free* comparisons and an ascorbate control. Jointly ask whether dopamine semiquinone loss corresponds to recovered dopamine, diallyl tetrasulfide, or an oxygen-containing secondary radical/adduct. Include a donor-only control so tetrasulfide does not get attributed to the target merely because both were in the same vial. Report the donor form and sulfur mass balance. This note proposes readouts, not a cell-uptake claim or an observation.

The branch competition cannot be ranked from ΔE alone. In a simple two-channel kinetic model, oxygen-adduct radical loss is proportional to k(O2)[O2][R•], whereas self-recombination consumes radicals at 2k(dimer)[R•]². Neither rate constant has been measured here. Handoff transfers the radical; only termination or reduced secondary oxidation makes it useful.

[Point data and resource measurements](points.csv) · [Runner and raw records](evidence.json).
