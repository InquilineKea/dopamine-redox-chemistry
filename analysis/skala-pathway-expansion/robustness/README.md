# Dopamine-o-quinone ring closure: three actual structures

![Open optimized endpoint, saddle candidate, closed optimized adduct](closure_archived_evidence.png)

These are archived **GFN2-xTB/ALPB water electronic energies**, with the independently optimized open endpoint set to zero. The N···C distance changes from **3.20 Å** to **2.10 Å** at the saddle candidate, then **1.50 Å** at the closed adduct. Relative to the open endpoint, the candidate is **+2.11 kcal/mol** and the closed adduct is **−8.39 kcal/mol**. The archived **+2.88 kcal/mol** number used an earlier open starting geometry instead. Do not combine those two reference choices.

The saddle candidate has one xTB imaginary mode, **−89.48 cm⁻¹**. Downhill runs went in the expected geometric directions but both hit their step limits; the endpoints shown here were optimized separately. This is evidence for a ring-closing candidate, not a completed two-direction IRC. The closed adduct retains the relevant N–H and C–H bonds. It is not a validated proton-transfer product, nor does this plot model dopamine oxidation, aminochrome formation, or biochemical rates.

## How to test whether this result survives

1. Rescore identical, atom-matched structures with **Skala 1.1 rev1+D3 / 6-31+G / ddCOSMO water**, using unpruned compact (30 radial × 110 angular) and intermediate (40 × 146) grids. Compare against **ωB97M-V / 6-31+G / ddCOSMO water**, (55 × 194) XC grid, standard level-3 VV10 grid. These are fixed-geometry electronic energies, not new optimized saddles or free energies.
2. Compare atom- and charge-balanced polysulfide product sums across methods before spending on barrier searches. A lower product sum does not imply which bond reacts first. Conservatively treat method/conformer-dependent near-ties as unresolved.
3. If the ring-closing candidate is still elevated at hybrid DFT, reoptimize the saddle at the validated level, check the imaginary displacement and follow it in both directions. Treat the two-water proton relay as a separate matched system and compare matched protonation states; do not subtract raw energies across different H or water counts.

Reproduce the plot: extract the public input bundle from the parent directory, place `closure_evidence.py` alongside `broad/` and `reference/` and run it with NumPy and Matplotlib. It checks the source geometry hashes and reads the raw electronic energies from the archived XYZ comments.
