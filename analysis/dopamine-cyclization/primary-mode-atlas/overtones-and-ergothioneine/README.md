# Dopamine-pathway overtones and ergothioneine redox chemistry

**Method correction:** The initial screen was reported as PBE but actually used PySCF's default **LDA/VWN**. The energies were computed; the label was wrong. The initial numerical results are preserved here with corrected labels, not presented as PBE. The follow-up explicitly set PBE and PBE0. [Full correction](METHOD_CORRECTION.md).

- [Overtone data and raw potentials](overtone-reproduction.zip) · [Overtone table](all_overtone_levels.csv) · [Two-mode hinge test](hinge_resonance.json)
- [Initial LDA screen and reproduction files](legacy-lda-reproduction.zip) · [LDA reaction scores](legacy-lda-reaction-scores.csv)
- [Relaxed follow-up and hybrid reproduction files](relaxed-hybrid-reproduction.zip) · [H-transfer comparisons](reaction_comparison.csv) · [Corrected direct electron transfer](corrected_et.csv) · [Restricted encounter scans](dry_contact_probe.csv)

## Overtones: 34 of 36 passed the stated numerical checks

![Calculated overtone positions and shifts](dopamine-overtone-predictions.png)

Each result comes from a direct GFN2-xTB/ALPB energy scan along a saved normal mode and a one-dimensional vibrational solve with other modes held fixed. The dopaminequinone carbonyl overtone is **3,304 cm⁻¹**, versus **3,292 cm⁻¹** by doubling the original harmonic frequency. The dopamine hinge gives **362 cm⁻¹** versus **342 cm⁻¹**. For the leukoaminochrome O–H stretch the shift is larger: **6,426** versus **6,996 cm⁻¹**. These are frequency estimates, not calculated intensities or observed peaks.

A direct two-mode scan tested an apparent hinge overtone coincidence with another harmonic fundamental. Treating both modes anharmonically instead placed the two coupled levels near **364 and 415 cm⁻¹**. The cross-weight of these two states was below **0.1%** in this model; it did not support a strong resonance. The water-coupled estimate is for a trial geometry, not a validated minimum.

## Ergothioneine: what survived the corrected comparison?

![Relaxed H-transfer and restricted encounters](egt-relaxed-hat-comparison.png)

All values below are isolated-endpoint **electronic** energy changes in kcal/mol, not free energies or activation barriers. PBE and PBE0 use 6-31+G* with ddCOSMO water on spin-polarized GFN2-xTB/ALPB-relaxed structures.

| N1–H transfer to neutral radical | Initial frozen LDA/VWN | Relaxed-geometry PBE | Relaxed-geometry PBE0 |
|---|---:|---:|---:|
| Open-chain dopamine semiquinone | −0.03 | +4.55 | +4.51 |
| Ring-closed leukoaminochrome semiquinone | +8.63 | +13.16 | +12.21 |

The open-chain radical remains the more favorable acceptor, but the earlier near-zero result did not survive the improved calculation. The harmonic xTB zero-point adjustments were smaller than 0.1 kcal/mol. On the matched open-chain radical, corrected, fixed-solute **PBE electron donation** was **+34.16 kcal/mol**; the full nine-system LDA screen was not repeated at PBE. The donor was the PubChem thione zwitterion (CID 5351619), so N–H transfer tests do not assume a free S–H. N2 was relaxed and screened at spin-polarized xTB but did not complete the same corrected DFT ladder; there is no established DFT N1/N2 ranking. The dry approach probes had at least one unconverged image per scan and do not define transition states. No claim of biological rescue or measured kinetics is made.

![Original frozen-geometry screen with corrected LDA/VWN label](legacy-lda-screen.png)

[Back to the animation and spectral atlas](../).
