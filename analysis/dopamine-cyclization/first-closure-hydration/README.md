# Does one explicit water change the first C–N closure cut?

Neutral dopamine-o-quinone, **before any proton relay**. The water count was held fixed at one for all arms. Starting from the archived open neutral geometry, the workflow moved from C–N ≈3.15 Å to ≈1.53 Å, optimizing at seven restrained targets. It compares water kept far from N, two starting orientations near N, and water near the C5 carbonyl oxygen (archived atom index 6, zero-based). All 28 frames met the force, bond-map, and H attachment gates; the N–H and relevant ring C–H remain intact. This comparison isolates a shape difference in biased electronic cuts, not the hydration effect on a rate.

| Placement during scan | Highest sampled unbiased ΔE vs own open frame (kcal/mol) | Last sampled ΔE vs own open frame (kcal/mol) |
|---|---:|---:|
| Far-water control | +2.11 | −9.06 |
| Near N, initial water H pointing toward N | +0.72 | −12.24 |
| Near N, alternate orientation | +0.71 | −12.23 |
| Near carbonyl O | +1.80 | −7.03 |

The two near-N starts gave very similar outcomes; they are **not independent evidence** for two distinct mechanisms. Near-N water lowers the sampled rise by about 1.4 kcal/mol relative to the far-water placement in this particular restrained geometry setup. The restraints differ by intended placement and are not a kinetic model or a solvent ensemble. Raw electronic energies exclude the restraint penalty, but geometry selection does not.

Removing the restraints did **not** validate a hydrated saddle. The far-water dimer search did not converge. The near-N and near-carbonyl candidates passed the dimer force stop but each retained **two substantial imaginary modes** (−141/−67 and −102/−83 cm⁻¹ respectively). Neither is an index-one saddle. Do not treat their computed energies, or the restrained sampled maxima, as hydrated barriers. This is separate from the previously archived neutral no-explicit-water xTB saddle.

Compute: GFN2-xTB/tblite 0.8.0 plus ALPB water, default quadrature, neutral singlet with one explicit H₂O, one thread, no specified memory cap, measured process peaks ≤89 MiB. Scan restraints: 35 eV/Å² on C–N and 3 eV/Å² on the water anchor. No restraints in the dimer or frequency arms. [Inputs, code, frame diagnostics and rejected candidates](evidence.json).
