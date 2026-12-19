# COACH metabolite benchmark follow-up

**[Continuation: full GSH/GSSH C4 endpoints, matched xTB control, and CGA restart status](continuation/README.md)**

This extends the [original COACH checkpoint](https://github.com/InquilineKea/leukoaminochrome-hat-panel/tree/a443191a1c6f56649d5f3357774bedb1967005ce/analysis/coach-metabolite-benchmark) without replacing its data. Computations used the pinned COACH evaluator, not xTB energies presented as DFT. Fixed geometries were reused where possible; new rows do not imply new COACH optimizations or dynamics. This is computational chemistry, not evidence of protection or clinical benefit.

[Compared endpoints and status](COACH_followup.csv) · [Accepted/rejected state summary](state_summary.json) · [Projected curvature metadata](CGA_direction.json) · [Raw reproducibility archive](reproduction.zip)

**13 accepted SCF states; 9 accepted comparisons in this follow-up.** A dash means a required state was incomplete or rejected; it is not zero. The CSV identifies the missing legs.

| Quantity | Result | Unit | Method/status |
|---|---:|---|---|
| Dopaminequinone vertical gas electron affinity | +1.6525 | eV | ('6-31+g', 'gas', (35, 110), (20, 50), True, False) |
| Ascorbate–semiquinone archived saddle minus bound reactant | +7.0370 | kcal/mol | ('3-21g', 'water', (20, 50), (12, 38), True, True) |
| GSH HAT to DA_SQ | -12.3768 | kcal/mol | ('3-21g', 'water', (20, 50), (12, 38), True, True) |
| GSH HAT to LEUCO_SQ | -7.3780 | kcal/mol | ('3-21g', 'water', (20, 50), (12, 38), True, True) |
| GSSH HAT to DA_SQ | -13.6249 | kcal/mol | ('3-21g', 'water', (20, 50), (12, 38), True, True) |
| GSSH HAT to LEUCO_SQ | -8.6261 | kcal/mol | ('3-21g', 'water', (20, 50), (12, 38), True, True) |
| MeSH C4 covalent reductive trapping | -26.7173 | kcal/mol | ('3-21g', 'water', (20, 50), (12, 38), True, True) |
| MeSSH C4 covalent reductive trapping | -30.0827 | kcal/mol | ('3-21g', 'water', (20, 50), (12, 38), True, True) |
| GSH C4 covalent reductive trapping | — | kcal/mol | Incomplete or rejected; see CSV |
| GSSH C4 covalent reductive trapping | — | kcal/mol | Incomplete or rejected; see CSV |
| Methylthiol reduced adduct: C7 minus C4 | -0.4299 | kcal/mol | ('3-21g', 'water', (20, 50), (12, 38), True, True) |
| CGA total directional curvature along the archived mode | — | kcal/mol/A^2 | Incomplete or rejected; see CSV |

### What changed from the previous checkpoint

The GSH radical and both GSSH states now pass the stated COACH SCF gate under the same 3-21G water profile as the archived acceptors. GSSH transfers H about 1.25 kcal/mol more favorably than GSH for either target in this matched model, much smaller than the large advantage suggested by the earlier xTB-only estimates. The archived original CysSSH rows used 6-31+G, so this is not a head-to-head ranking against CysSSH.

Dopaminequinone is higher than the earlier aminochrome electron affinity by about 0.39 eV at this gas-phase numerical profile. The ascorbate result is a **fixed-geometry** electronic difference for the documented −2 complex and is not proof of a physiological barrier. C4 addition is downhill for both methyl head-group models. The C4 and C7 methylthiol products differ by less than half a kcal/mol in this COACH pilot; the sign differs from the earlier PBE estimate, which also changed basis and grid. Do not infer regioselectivity from this endpoint difference.

## What each number does and does not mean

- Dopaminequinone vertical electron affinity is gas-phase neutral minus doublet anion energy at identical nuclei, COACH/6-31+G with density fitting and reduced nonlocal grid. Compare to 1.26634 eV for aminochrome only at the same earlier numerical profile. A gas affinity does not measure buffered solution potential, kinetics, or reactivity toward a donor.
- Ascorbate is the archived 31-atom **charge −2** ascorbate/benzo-o-semiquinone geometry pair, evaluated as a doublet. The archived structure existed as a saddle under the original method. A new COACH single point, even when paired with a converged reactant complex, is not a newly optimized COACH saddle, does not validate an IRC, and is not a result for the physiologically favored charge state. The subtraction references the bound reactant complex, not separated molecules. The pilot 3-21G basis and reduced aqueous grids are particularly limited for dianions.
- HAT calculations compare balanced separated endpoints for the terminal-sulfur protonated GSH/GSSH site at specified peptide charge. Prior GSH parent and acceptor energies are reused only if charge, geometry hash, and numerical settings match. Open-shell SCF must converge and satisfy a 0.23 S² deviation gate. Mulliken populations are diagnostics, not oxidation states or unconditional proof of the intended radical.
- The trapping rows test an explicitly constructed C4 reduced adduct endpoint. They do not compare rates, resolve proton transfer, or convert the earlier hydrated GST screen into an enzyme saddle. No new kinetic or biochemical claim follows.
- The full CGA Hessian was **not** produced. A COACH H₂ smoke test confirms that a first analytic gradient is available but an analytic Hessian raises the implementation's XC-derivative limitation. A naive central numerical Hessian of the 64-atom system would need up to 384 displaced gradients; this is a different project from the single 3-point total-energy projection. That projection, if complete, includes range-separated exchange, semilocal terms, VV10 and D4-ATM and follows the exact archived coordinate, but is not mass-weighted, is not a full Hessian, and does not imply that the archived center is stationary at COACH. Its STO-3G reduced-grid protocol is only a pilot. If fewer than three legs pass, no curvature is reported.

## Execution

The evaluator is pinned to [COACH commit b9fbd8e](https://github.com/JiashuLiang/COACH/tree/b9fbd8e5f2b34237e93e8581308f07a2b0927b7a/FunctionalCOACH); Python package versions and source hashes are included. The archived input geometry plus charge/multiplicity header is retained for each attempt. Timed-out or failed logs are included, not scored. The working VM used no paid compute. Initial scratch pressure was monitored, and subsequent DF integral scratch was directed to available workspace disk rather than RAM-backed temporary storage.
