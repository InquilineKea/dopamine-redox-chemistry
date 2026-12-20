# Double-ended allyl-perthiol hydrogen-transfer check

The [previous relaxed grid](../relaxed-h-transfer/README.md) gave shallow constrained profiles but no accepted saddle. This follow-up optimizes two complexes **independently** without the grid restraints: donor–H + semiquinone, and donor radical + H on the intended catechol oxygen. Each pair is accepted only if both geometries converge, both complexes remain associated, the heavy skeletons are preserved, and the sole bond change is the mapped H. Failed or re-isomerized endpoint pairs do not seed a pathway.

For a qualifying pair, we align on dopamine heavy atoms, interpolate a seven-image IDPP path, and use an improved-tangent elastic band followed by climbing-image refinement. A converged band maximum is still not a saddle: Sella refinement, an appreciable H-transfer imaginary mode, and two converged IRCs with the intended atom mapping are required.

**Method:** spin-polarized tblite 0.8.0 **GFN2-xTB/ALPB water**, default xTB quadrature, neutral dopamine semiquinone, one requested thread per pair. Allyl perthiol is neutral and ascorbate is monoanionic. Up to four orientation jobs ran independently, subject to memory/disk checks. Endpoint force threshold 0.020 eV/Å, climbing-image threshold 0.033 eV/Å, saddle threshold 0.017 eV/Å, central finite differences of 0.01 Å for modes. All displayed energy changes are electronic, not free energies. See raw states for measured process peak RSS and wall time.

| Donor | Start tilt | Reactant H distances: donor / oxygen (Å) | Product H distances: donor / oxygen (Å) | Outcome |
|---|---:|---|---|---|
| allylSSH | 0 | 4.201 / 0.971; not converged | 3.527 / 0.968; converged | endpoint gate failed; no NEB launched |
| allylSSH | 0 (wide start) | 4.112 / 0.971; not converged | 3.527 / 0.968; converged | endpoint gate failed; no NEB launched |
| allylSSH | 1 | 3.420 / 0.970; not converged | 2.533 / 0.971; converged | endpoint gate failed; no NEB launched |
| allylSSH | 1 (wide start) | 2.539 / 0.973; not converged | 2.533 / 0.971; converged | endpoint gate failed; no NEB launched |
| ascH | 0 | 1.005 / 1.633; converged | 1.807 / 0.982; converged | failed appreciable H-transfer mode gate |
| ascH | 1 | 0.999 / 1.597; converged | 1.928 / 0.976; converged | failed appreciable H-transfer mode gate |

Converged band, ascH tilt 0: highest image +0.02 kcal/mol above the associated reactant. This is a band result, not a verified transition-state energy.

Converged band, ascH tilt 1: highest image +0.07 kcal/mol above the associated reactant. This is a band result, not a verified transition-state energy.

## Cell-free falsification plan, not performed

1. Test the preparative sulfur condition, the ascorbate comparator, and a matched vehicle/no-donor control on the same dopamine-derived starting material. Run donor-only controls so donor oxidation products are not attributed to semiquinone by default.
2. Measure disappearance of the assigned semiquinone signal **together with** formation of dopamine/catechol, tetrasulfide, quinone/adducts, and secondary oxidized products. Compare oxygenated and oxygen-limited conditions to separate a change in oxygen-dependent chemistry from the initial handoff, and check that the sulfur mass balance closes.
3. Call it chemical chain interruption only if loss of semiquinone co-occurs with lower integrated secondary oxidation versus the matched control and the mass balance supports the proposed products. A rapid disappearance with more secondary products would support radical relocation, not detoxification. Ascorbate is a mechanistic control, not a proof of delivery or cellular effect.

No wet-lab experiment, uptake inference, medicine recommendation, or rate measurement was performed. The [underlying sulfur-radical-fate calculations](../RADICAL_FATE.md) only motivate which products to distinguish.

[Inputs, scripts, and numerical output](evidence.json).

## What changed after releasing the constraints

Four allyl-perthiol reactant seeds (two original and two wider approaches) moved the mapped H to oxygen during unconstrained optimization, rather than retaining an accepted donor-bound minimum; their endpoint checks failed. This does **not** establish a barrierless reaction: optimization steps are not dynamical trajectories, and a donor-bound basin may exist outside the sampled orientations or may be missed by this electronic model. Neither ascorbate climbing-band maximum survived unconstrained refinement with the required appreciable H-transfer imaginary mode. Do not quote the small band rises as barriers.
