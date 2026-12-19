# COACH continuation: full-peptide C4 products and CGA curvature

Resumed from five integrity-checked SCF checkpoints from [the preceding COACH follow-up](https://github.com/InquilineKea/leukoaminochrome-hat-panel/tree/a21df918fe8a41336f820bb3c571e4ba86f21992/analysis/coach-metabolite-benchmark/follow-up). No finished HAT, affinity or ascorbate jobs were repeated. These are electronic endpoint or local curvature quantities, not kinetics or biological outcomes.

| Resumed comparison | Result | Units | Incomplete legs |
|---|---:|---|---|
| GSH C4 covalent reductive trapping | +7.732 | kcal/mol | none |
| GSSH C4 covalent reductive trapping | -2.533 | kcal/mol | none |
| CGA total directional curvature along the archived mode | not accepted | kcal/mol/A^2 | CGA_zero_probe;CGA_p04_probe |

### Why the full structures mattered

On the **identical five geometries** (the two donors, the two products, and neutral aminochrome), GFN2-xTB/ALPB-water gives −32.02 (GSH) and −33.18 (GSSH) kcal/mol. COACH 3-21G/ddCOSMO-water gives +7.73 and −2.53, respectively. Thus the full glutathione GSH sign flips even without a change of geometry; the GSSH margin shrinks from strongly downhill to near thermoneutral. Solvation treatment and electronic method changed together, so this is not an isolated test of the functional. Small-basis/reduced-grid COACH is only a pilot and does not overturn the experimentally established GSTM2 route. These S–H starting forms are not the preactivated thiolate state used in the separate hydrated GST cluster.

## Scientific limits

- Full GSH/GSSH rows are balanced C4 reductive conjugation endpoints at COACH/3-21G with reduced aqueous grids and fixed screened geometries. The −1 donor microstates carry a terminal S–H; these are not sulfur-deprotonated GSH/GSSH insertion channels, pH-weighted populations, enzyme activation barriers, or steady-state race rates.
- The CGA row uses three complete total-energy SCFs at the pinned displaced coordinates, if available. STO-3G, gas, reduced semilocal and VV10 grids, and DF-JK are an exploratory numerical profile. This is one Cartesian directional second derivative around the archived geometry, not a full Hessian, a normal mode frequency, or evidence that the geometry is stationary at COACH.
- The pinned COACH/PySCF evaluator supports the first XC derivative but not the second derivative required by its analytic Hessian. A central finite-difference full Cartesian matrix for 64 atoms could require 384 gradients. No such full matrix is claimed here.

Original geometries, numerical profiles, exact restart provenance, SCF logs, and the lists of unaccepted jobs are in the checksummed archive. No paid compute was used.
