# Dopamine oxidation and cyclization: calculated saddle, pathway extension, and Hessian audit

[Visual atlas of 40 normal modes](../primary-mode-atlas/).

[Reproducibility bundle](reproducibility.zip) · [Conditioning and sparsity](hessian_conditioning.csv) · [Transfer errors](hessian_transfer_scores.csv) · [Ranked spectra](eigenmode_spectra.csv) · [Energy grid](surface.csv)

[View the published saddle figure](../mode-gallery/follow-up-visuals/dopaminequinone-real-saddle.png).

![Modelled hydrogen positions in the failed proton-transfer band](dopamine-two-transfer-pilot.png)

![Cross-metabolite stiffness transfer benchmark](dopamine-hessian-transfer.png)

## 1. True local electronic-energy surface
961 direct GFN2-xTB/ALPB-water single points, on a 31 × 31 grid of two mass-weighted normal-mode displacements on the archived neutral dopaminequinone ring-closure saddle. The axes are the 89.481i and 86.467 cm−1 modes; all other directions are frozen. No energy was taken from the analytic toy model. The two optimised endpoint structures shown are from the earlier local descent/reoptimization workflow, not on this little fixed-mode grid. Neither the grid nor earlier frozen hybrid single points and hybrid force checks establish a hybrid-DFT saddle or a solvent free-energy surface.

## 2. What happens after C–N closure?
The first two-water endpoint pair is archived. The first mapped proton relay ends with the C10–H19 bond retained, and the highest interior image checked in that older band had no imaginary mode. This follow-up optimized a staged final two-water endpoint from it: C10–H19 = 1.113 → 4.575 Å, O6–H19 = 4.409 → 0.968 Å, O8–H24 stayed short (0.988 → 0.969 Å), and both ring C–O distances in the final structure were 1.374 and 1.367 Å. The new endpoint has leukoaminochrome-like connectivity, with maximum force 0.0195 eV/Å. The -28.036 kcal/mol electronic endpoint gap uses the same two-water cluster stoichiometry at the preceding proton-shifted endpoint as its reference.

The plain NEB remained unconverged (0.231 eV/Å band force), and an earlier climbing trial hit SCC failure. Tracking H19 to **every** heavy atom identified a serious failure: at images 2–5 the nearest heavy atom was 2.860, 4.555, 5.564, and 3.771 Å away, respectively. The 137.7i cm−1 mode at image 1 is 87.65% H21 (water H) in the mass-weighted norm and is not H19 transfer; C10–H19 was still 1.114 Å, and its mode projection was effectively nil. Nobody should infer a barrier, a barrierless route, or a rate from either band. A better next step would seed distinct mapped, solvent-assisted transfers while preserving plausible bonds, then verify same-level saddles and endpoints.

## 3. Balanced redox-exchange endpoint energies
DOQ + leukoaminochrome → dopamine + aminochrome was -19.33 kcal/mol at neutral GFN2-xTB/ALPB water and -17.18 kcal/mol at frozen-geometry omegaB97M-V/def2-SVP/C-PCM water. All four neutral hybrid SCFs converged. For matching N-protonated DOQ and dopamine with neutral closed-ring partners, xTB was -21.74 kcal/mol; that branch was not rescored at hybrid level. This is a balanced comparison of separated species within each charge/method combination. It does not represent a reaction path, standard free energy, electron-transfer activation energy, or population average. No oxygen competition or effects on cellular toxic flux were calculated.

## 4. Hessian reuse and numerical conditioning
Six xTB Cartesian Hessians were evaluated by centered 0.007 Å force differences and symmetrization. The raw values are eV/Å². For cross-molecule transfer the eleven common bond stretches were mapped on the heavy skeleton; each direction produces unit bond extension keeping the two-atom center of mass fixed. The stiffness matrix is V H V^T, with rows of V holding those directions. This is a deliberately restricted and generally nonorthogonal descriptor, not an entire Cartesian Hessian or vibrational spectrum. Source descriptors were copied without training on the target. Same-redox neutral pairs showed 11–12% relative Frobenius error vs 28–35% when copying across catechol/quinone oxidation state. Same-redox gets the oxidized-vs-reduced C–O stiffness right much more often; sidechain behavior was not improved uniformly. The two N-protonation transfers showed 5–6% error. These are six structures, not independent chemical validation.

Sparsity is the fraction of raw Cartesian entries below stated absolute thresholds or below a relative threshold. Conditioning is reported for raw Cartesian and rigid-motion-projected Cartesian and mass-weighted matrices. For an indefinite matrix the projected condition number uses absolute eigenvalues. Discarded Frobenius norm is norm(H removed)/norm(H), not percentage of squared norm. Zeroing entries smaller than 0.1 eV/Å² created a spurious negative mode at the dopaminequinone minimum, which was positive definite on its original internal subspace.

## Reproduce
From the unpacked root, use Python with numpy, ase, tblite, matplotlib, and (for hybrid only) pyscf and its libxc build. Versions used included ASE 3.30, TBLite 0.8 and PySCF 2.15.1. Set OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=2 for xTB; hybrid script uses three PySCF threads. Run:
- python data_branches/extend.py exchange relay2 surface
- python data_branches/hessian_transfer.py (reuses raw Hessians included; remove copies to recompute)
- python data_branches/conditioning.py
- python data_branches/render.py
- python data_branches/render_transfer.py
- PYTHONPATH=. python data_branches/exchange_hybrid.py <name> data_branches/<name>.xyz --no-grad for DA, DOQ, LEUCO and AC. The script logs an extra display distance using indices 0,10; do not interpret it as the N–C coordinate in species whose atom order differs. Only the energies are used here.
- Failed climb logs are included. The rerun deliberately saves the plain band without repeating the failed climb.

Existing public mode gallery: https://github.com/InquilineKea/dopamine-redox-chemistry/tree/main/src/analysis/dopamine-cyclization/mode-gallery/follow-up-visuals
Primary literature on the coupled exchange channel in a dopamine oxidation model: https://pmc.ncbi.nlm.nih.gov/articles/PMC6275323/

## 5. What the Frobenius norm does and does not say

For a matrix H it is the Euclidean length of its flattened entries: sqrt(sum_ij H_ij²). For a real symmetric Hessian, its square also equals the sum of the squared eigenvalues. The transfer figure uses ||H_source_projected − H_target_projected||_F / ||H_target_projected||_F: the numerator is the size of the mismatch, not an error bar or a frequency error. The pruning ledger uses ||H_removed||_F / ||H_full||_F. These ratios refer to different representations (11-dimensional local-stretch descriptor versus full raw Cartesian Hessian); spectral percentages below describe the internal mass-weighted Hessian and are fractions of its **squared** norm.

## 6. Eigenmode falloff

![Ranked vibrational spectra and cumulative squared Frobenius fraction](eigenmode-falloff.png)

Of the four neutral minima and the ring-closure saddle, the largest five modes account for 53–69% of squared Frobenius norm; seven to eleven modes account for 90%. The highest frequencies are around 3,450–3,500 cm⁻¹; around 1,080–1,105 cm⁻¹ at the median; and 39–109 cm⁻¹ for the softest mode at the neutral minima. Both two-water images reach smaller soft frequencies (26–33 cm⁻¹) and need 12 modes to capture 90%. These are finite-molecule shoulders and tails, not evidence of a power law. Ranking by absolute eigenvalue gives the same order as ranking by absolute frequency; cumulative squared Frobenius fraction weights each frequency to the fourth power. The soft and imaginary modes carry little global matrix norm but are essential for the reaction mechanism. Never validate a saddle on a truncated stiff-mode block.

### Tunneling context at 310 K

Wigner's leading-order estimates from the archived frequencies are 1.007 for the 89.5i cm⁻¹ ring-closure saddle and 2.74 / 2.02 for the **separate** chlorogenic-acid to dopamine-semiquinone H/D transfer saddle (1391.5i / 1068.5i cm⁻¹). The H crossover is ~319 K, so its Wigner number is a diagnostic, not a defensible rate multiplier at 310 K. These are not KIE predictions. Eckart requires consistent forward/reverse barrier heights and curvature on the same validated path; neither water-assisted proton step currently qualifies. [Wigner expansion](https://pubs.aip.org/aip/jcp/article-pdf/doi/10.1063/1.1946740/15369929/054108_1_online.pdf#page=5) · [Eckart inputs](https://onlinelibrary.wiley.com/doi/10.1002/jcc.23470).
