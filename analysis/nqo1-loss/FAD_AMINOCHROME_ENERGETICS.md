# Flavin → aminochrome: reaction labels and energy scale

**Best available estimate for the human two-electron exchange: close to thermoneutral, about −0.35 kcal/mol in a cross-study model.** This is not a measurement of the reaction in the NQO1 active site. We have a measured donor-side midpoint and a voltammetric proxy on the acceptor side. The uncertainty in the proxy and its pH correction is enough that even the sign is not established for the enzyme-bound pair. A matched pH 7 comparison to *rat* NQO1 gives about −3.0 kcal/mol, not the human value.

**New:** [individual-step calculations on a free lumiflavin proxy](flavin-one-electron/README.md) split electron-only and proton-coupled endpoints. They do not resolve the human enzyme-bound one-electron potentials.

## Reaction labels

For the formal proton bookkeeping below, Q is aminochrome, QH₂ is leukoaminochrome, and Q•⁻ is one formal microstate of the cyclic leukoaminochrome-o-semiquinone. Flavin labels specify the redox core; they omit its spectator phosphate charges. Protonated and anionic radical states may require separate treatment at a given pH.

| Label | Direction | Energetic status |
|---|---|---|
| **FAD-0 · recharge** | NADH + H⁺ + bound FAD → NAD⁺ + bound FADH₂ (or NADPH/NADP⁺) | The P187S slowdown numbers are kinetic, not ΔG. |
| **FAD-2 · two-electron return** | bound FADH₂ + Q → bound FAD + QH₂ | Cross-study proxy near zero in human NQO1; no matched active-site ΔG. |
| **FAD-1a · hypothetical radical-pair formation** | bound FADH₂ + Q → bound FADH• + Q•⁻ + H⁺ | ΔG°′ = −F(E′[Q/Q•⁻] − E′[FADH•/FADH₂]); individual matched one-electron potentials not established. |
| **FAD-1b · hypothetical radical-pair closure** | bound FADH• + Q•⁻ + H⁺ → bound FAD + QH₂ | ΔG°′ = −F(E′[Q•⁻/QH₂] − E′[FAD/FADH•]); individual matched one-electron potentials not established. |
| **OQ-1 · open-chain semiquinone** | dopamine-o-quinone + e⁻ → dopamine semiquinone (formal unprotonated reduction step) | This is a different acceptor/couple from aminochrome; neither its potential nor the open-chain 2e benchmark supplies a cyclic 1e potential. |

FAD-1a and FAD-1b sum to FAD-2 as a thermodynamic cycle at fixed pH. These are bookkeeping alternatives, **not two obligatory intermediates**. The two-electron midpoint fixes the average of the two conditional one-electron potentials, not their separation. A small net ΔG can hide an uphill first electron. [Human NQO1 work](https://doi.org/10.1111/febs.70511) saw a transient anionic flavin semiquinone under photoreduction; that is not evidence of its release or obligatory formation during aminochrome turnover. [Cyclic radical experimental precedent](https://pubmed.ncbi.nlm.nih.gov/7551811/) concerns a different, one-electron reductase.

## How the estimate was calculated

1. **Donor:** human WT NQO1-bound FAD/FADH₂, **−125 ± 3 mV vs SHE**, 25 °C, pH 7.4, equilibrium estimate with indigo disulfonate in HEPES. [Rivero et al., Table 2](https://doi.org/10.1111/febs.70511)
2. **Acceptor proxy:** a [dopamine cyclic voltammetry study](https://doi.org/10.1007/s10008-016-3416-z) in pH 7 phosphate assigned the follow-on cyclic couple to aminochrome/leukoaminochrome, with peaks **−0.30 and −0.37 V vs SCE**. Their average, converted using **+0.2412 V vs SHE** for SCE at 25 °C, is **−93.8 mV vs SHE**. This is a peak midpoint on the electrode, not a clean solution equilibrium titration; follow-on chemistry and surface effects can shift it. [SCE conversion](https://www2.sci.u-szeged.hu/physchem/indexh_html_files/fuggelek_eng.pdf#page=2)
3. **pH alignment:** assuming ideal 2 H⁺/2 e⁻ Nernst behavior over pH 7.0–7.4, subtract 23.7 mV to get **−117.5 mV**. Subtract the human donor potential: ΔE ≈ **+7.5 mV**. Then ΔG°′ = −2FΔE ≈ **−1.45 kJ/mol (−0.35 kcal/mol)**. This is an illustrative transformed standard-state estimate for enzyme-bound donor vs an electrode-derived acceptor, not a measured pocket-to-pocket free energy or a barrier. Different species, buffer, binding and proton uptake can change the result.
4. **Sensitivity:** 10 mV changes a 2e comparison by 0.46 kcal/mol; a 1e comparison by 0.23 kcal/mol. The [rat donor](https://pubmed.ncbi.nlm.nih.gov/7836380/) is −159 ± 3 mV at pH 7.0 and 25 °C, giving ~−3.0 kcal/mol against the pH 7 electrode proxy without pH extrapolation. It is a separate species comparison.

The repository's [aminochrome gas-phase attachment pilot](one-electron-pilot/README.md) gives **1.206 eV of vertical attachment energy** for the added electron, not a solution reduction potential or an FAD-to-quinone ΔG. Model: PySCF 2.15.1, PBE/6-31+G density fitted, gas phase, XC grid 0, neutral fixed geometry for both charge states. See linked original results for point-level resources. The estimates here come from electrochemistry and unit conversion; no new DFT or kinetic calculations were performed.
