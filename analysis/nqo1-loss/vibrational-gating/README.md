# Does donor–acceptor compression gate HAT?

**Compression lowers the local conditional electronic barrier in both reference systems. It is not yet established that rare compressed geometries dominate the rate.** The only common local window that can be defended from each pair of Hessians does not contain its below-2σ compression tail. Extrapolating the barrier into that tail would answer with an assumption rather than data.

![Harmonic spread, local distance slices and the saved H-transfer path](results/gating.svg)

> **Atom-map correction:** The original SQA distance projection used neighboring carbon index 8 instead of donor oxygen index 9 (zero-based). All SQA distances, thermal projections, local widths, and derived tails were recomputed with verified O–H–O labels. CGA, the original electronic benchmarks and the mass-reweighted frequencies are unchanged.

## Which systems were actually tested?

| ID | System | Existing evidence |
|---|---|---|
| CGA | Chlorogenic acid + dopamine semiquinone | r²SCAN-3c reactant and saddle Hessians, bidirectional IRC and hybrid single points. Neutral doublet associated complex. |
| SQA | Ascorbate + *o*-benzosemiquinone radical anion | r²SCAN-3c reactant and saddle Hessians and hybrid single points. Charge −2, doublet. **This is a reference, not leukoaminochrome.** |
| LACA | Ascorbate + leukoaminochrome-o-semiquinone model | Actual charge−2 target with ten semilocal H···O scan points and three hybrid re-scores, but no validated target saddle, target Hessian pair or separate O···O grid. No target thermal spread, conditional width, KIE or rate reported. |

## 1. What actually moves at 310.15 K?

The projected harmonic covariance of the **associated reactant complex** yields the following widths for (R=d(O_D,O_A)). Translation and rotation are removed. The classical covariance uses (k_BT/lambda); the quantum harmonic version adds oscillator occupation. Numbers below use the 25 cm⁻¹ reactant cutoff, with 15 and 50 also tested.

| System | Reactant R (Å) | Saddle R (Å) | Classical / quantum σ_R (Å), H | Saddle-distance compression | Gaussian fraction at or below saddle R |
|---|---:|---:|---:|---:|---:|
| CGA | 2.749 | 2.398 | 0.162 / **0.167** | **2.11 σ** | **1.75%** |
| SQA reference | 2.659 | 2.395 | 0.139 / **0.145** | **1.82 σ** | **3.40%** |

These are Gaussian harmonic **population proxies**, not measured populations or reactive fractions. H→D changes quantum σ_R by less than 0.0001 Å in both, even though its effect on the unstable H-transfer mode is large. The biggest individual classical gating contribution is near 98 cm⁻¹ in CGA (23%) and 197 cm⁻¹ in SQA (43%); several additional modes matter. The 25→50 cm⁻¹ cutoff changes the SQA σ from 0.145 to 0.141 Å, a useful warning against treating the harmonic population as exact. No explicit solvent or non-equilibrium sampling was performed.

## 2. Conditional heights and widths

For a small imposed displacement of (R), solve the linear constraint on the two projected electronic Hessians. Use the signed saddle compliance (retaining its unstable direction) and subtract the energy of the **reactant distorted to the same (R)**. This is a quadratic projection, not a set of newly optimized constrained DFT transition states. The figure deliberately plots only the shared window within 0.225 Å of both anchors.

| O···O comparison | Conditional electronic height, r²SCAN-3c Hessian model | Difference on compression |
|---|---:|---:|
| CGA 2.60 → 2.55 Å | 11.70 → 9.24 kcal/mol | **−2.46 kcal/mol** |
| SQA 2.55 → 2.50 Å | 6.36 → 4.32 kcal/mol | **−2.04 kcal/mol** |

The stored CSV extends the quadratic calculation for inspection; rows far from either anchor are extrapolations, not supported barriers. A constant hybrid energy offset is included only as a labeled diagnostic and **does not produce hybrid slopes, widths or a hybrid PMF**. Existing associated-complex barriers are 6.77 vs about 15.7 kcal/mol for CGA and 3.17 vs 11.50 for the SQA reference (semilocal vs hybrid fixed-geometry electronic estimates). None of those values is an activation free energy, and the quadratic slice is not directly comparable to a rate from separated reagents.

At fixed saddle (R), the local parabolic full width at 1 kcal/mol below the saddle is **0.307 Å CGA / 0.502 Å SQA** along (q=r(D–H)-r(A–H)). On the **saved relaxed CGA IRC**, the 1 kcal/mol width is **0.423 Å**, growing to **0.581 Å** at 2 kcal/mol below the top. These are widths in the stated reaction coordinate, not O···O distances or measured tunneling lengths. A fixed-(R) width's value away from the saddle cannot be inferred from constant local curvature.

## 3. Does the tail carry the rate? What changes with D?

The local barrier slopes are roughly **49** (CGA) and **41** (SQA) kcal mol⁻¹ Å⁻¹ over the small comparisons above. As a deliberately simplified sanity check, for a Gaussian reactant population weighted by a *globally linear* barrier, more than half of flux would come from below −2σ when the barrier slope exceeds (2k_BT/σ), about **7.4 and 8.5** here. Both local slopes exceed that diagnostic threshold. **But the slope is not established in the rare tail.** The shared window contains none of the nominal below−2σ tail, so the zero tail contribution returned inside that window is a coverage failure, not evidence of zero rare configurations or flux. A 1.75% population could dominate only if the transmission-weighted rate there is sufficiently enhanced; a saddle distance alone establishes neither the enhancement nor dominance.

| Saddle | H imaginary frequency | D imaginary frequency | Local crossover H / D |
|---|---:|---:|---:|
| CGA | 1391i cm⁻¹ | 1068i cm⁻¹ | 319 / 245 K |
| SQA reference | 1043i cm⁻¹ | 791i cm⁻¹ | 239 / 181 K |

At 310 K CGA is near the H crossover but above the D value, so a low-order Wigner correction is particularly untrustworthy as a quantitative rate model. Reweighting the **same** CGA IRC with H or D changes the dimensionless path-action exponent from **1.56 to 2.05** at 1 kcal/mol below the top and **4.34 to 5.27** at 2 kcal/mol below it. This COM-corrected, one-dimensional electronic-path WKB diagnostic is not a thermal KIE; it neglects transverse zero-point shifts, coordinate-dependent solvent, multidimensional corner cutting, and full orientation alignment between IRC frames. H/D substitution here does not narrow the electronic potential.

## 4. Cheap method and spin checks before sampling

| Same archived RE/TS geometries | GFN2-xTB/ALPB water (kcal/mol) | Hybrid DFT comparator | xTB minus hybrid |
|---|---:|---:|---:|
| CGA | 5.60 | ~15.70 | **−10.10** |
| SQA reference | 3.57 | 11.50 | **−7.93** |

An exploratory ±2 kcal/mol absolute-height gate fails both. The comparison includes different solvent models and is **not** an isolated electronic-method decomposition. More importantly, neither mismatch justifies assuming an additive, distance-independent correction. No cheap enhanced sampling or quantum nuclear rate calculation was launched.

The archived CGA spin partitions move from about **0.002/1.000** (CGA/acceptor) at the reactant to **0.479/0.527** at the semilocal saddle to **1.001/0.002** at product. The hybrid can localize the unpaired electron on either ring in different, close-energy self-consistent solutions. Track both solutions, not just the largest atom population. In the LACA target, the three hybrid donor spin values are about **0.015, 0.087, 0.934**; the semilocal donor values at the same sample indices are about **0.018, 0.239, 0.661**. The last sampled energy segment rises by 1.85 kcal/mol semilocally and falls by 1.75 at the higher level. This is evidence of spin and shape sensitivity, not of electron-transfer timing or a rate-determining step. The LACA scan variable was H···O, not independently constrained O···O.

The reused [SimuBox projected-curvature records](meta/curvature_ROHF.json) give a gas-phase minimal-basis ROHF directional curvature of +434 kcal/mol/Å² compared to −210 for the archived solvated r²SCAN-3c local mode. The ROHF geometry is nonstationary on that surface. [Fixed-density r²SCAN exchange/correlation terms](meta/component_curvatures.json) are separate functional components, not a full DFT or coupled-cluster Hessian. Do not infer a correlation-only tunneling change from the disagreement.

> **Follow-up:** [fixed-distance attempts, ORCA input kit and microstate audit](follow-up/README.md). Six compact hybrid checkpoints did not converge. The charge −1 target panel is now staged separately from the dianion.

## Next calculation that could change the answer

Use a bounded hybrid check at **measured O···O distances**: for CGA, bracket the archived saddle distance and the reactant's two-sigma compression distance (about 2.42 Å), with a less-compressed overlap point around 2.58 Å. Check both localized solutions at each distance, use same-method constrained encounter/saddle calculations, and sample both sides of the H coordinate before reporting a width. For the actual LACA target, first recover or generate a validated saddle and both endpoint assignments; the reference SQA Hessians cannot stand in for it. Only consider a biased distance PMF or multidimensional tunneling calculation once a cheaper model reproduces **height changes, width changes and spin branch ordering**, not just one energy.

## Replay

This ran on SimuBox using existing archives. At start the system reported about 3.2 GiB available RAM and 3.9 GiB filesystem free; the resource scheduler admitted the replay with a 0.40 GiB RAM reservation and released it. No paid compute, library installs, or enhanced sampling. The [downloadable ZIP](HAT_Gating_Reproducibility.zip) includes the auditable scripts, raw xTB text logs, data and saved plot. Public ORCA files are fetched from pinned commits and checked by SHA-256.

```sh
bash fetch_inputs.sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python gating.py
python summarize.py
python plot.py
```

Requires Python with NumPy and Matplotlib plus xTB. [Full JSON](results/results.json) · [Common-window summary](results/finite_window_summary.csv) · [Saved CGA path](results/CGA_irc.csv) · [CGA distance slices](results/CGA_quadratic_distance.csv) · [SQA distance slices](results/SQA_quadratic_distance.csv).

Sources: [CGA archive](https://github.com/InquilineKea/cga-dopamine-semiquinone-hat/tree/a8898fb019d16f168f7512422622244997860ef9), [ascorbate reference and LACA audit](https://github.com/InquilineKea/leukoaminochrome-hat-panel/tree/663b1e25835c867295c9aed49dd865cc153e40f0/record), and [temperature-dependent KIE and gated-tunneling context](https://pmc.ncbi.nlm.nih.gov/articles/PMC2746013/).
