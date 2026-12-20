# Why these screens ran faster than a production ORCA campaign

These are **different jobs**, not a matched program or hardware speed test.

- The initial scan used **tblite 0.8.0 GFN2-xTB/ALPB water**. It is a semiempirical electronic model, not a DFT calculation. RDKit provided a small number of conformer seeds, refined with xTB/ASE. We did not search every conformer or solvent arrangement.
- The first DFT comparison used **PySCF 2.14.0 PBE/6-31+G, density-fitted Coulomb, ddCOSMO water, XC grid 0**. It ran a single SCF energy on each selected geometry rather than repeating it over a geometry optimization, numerical Hessian, transition-state search, or IRC. One CPU thread was requested; 420 MB was configured per point. Continuum water adds no explicit solvent atoms. Some small points ran simultaneously in separate resource-guarded lanes.
- The second DFT comparison used **PBE and PBE0/def2-SVPD, DF-J/ddCOSMO water, XC grid 1**. These are still fixed-geometry single points, not relaxed hybrid reaction paths. Comparing PBE and PBE0 at this second common basis/grid is meaningful; comparing the first PBE profile to the second PBE0 profile changes several variables at once.
- Slow and failed jobs are not removed from the narrative. Timed-out jobs have no accepted energy and report no peak memory or grid-point count unless actually measured in their log. PBE0 aminochrome and leukoaminochrome each hit the 170-second cap. Coarse PBE glutathione, its GSSA product, and two ergothioneine states also hit their caps. That prevents complete reaction contrasts for those profiles; it does not imply those reactions fail.

## Measured examples

| Fixed single point, coarse PBE | Measured wall time | Process peak RSS | Actual XC points |
|---|---:|---:|---:|
| Dimethyl sulfide | 3.3 s | 206 MiB | 7,520 |
| DMSO | 6.7 s | 238 MiB | 8,608 |
| Dimethyl sulfone | 9.7 s | 292 MiB | 9,688 |
| Intact DATS | 45.3 s | 401 MiB | 17,592 |

These examples are along the successful part of the queue, not a promise for other molecules. The [species ledger](species.csv) and raw records give the point-by-point measurements. To claim a real PySCF-vs-ORCA speedup, run the exact same geometry, charge/multiplicity, equation, basis, auxiliaries, grid and solvent settings on comparable hardware, compare convergence and energies, and time the same job type.
