# Dopamine changes what can move

**A matched six-structure pilot separates oxygen chemistry from ring closure.** Oxidation shifts and concentrates the C–O distance motion. Ring closure removes a soft way of changing the N···C distance, without eliminating all soft modes. This is an exploratory semiempirical result, not a DFT or experimental spectrum.

![Selected frequency and coordinate projections](../../../docs/dopamine-curvature.svg)

## The four neutral species

Dopamine → dopamine-o-quinone (DOQ) → **leukoaminochrome** → aminochrome. DOQ and leukoaminochrome have the same formula, C₈H₉NO₂, but the former is an open-chain quinone and the latter is a closed-ring catechol. Aminochrome is the oxidized closed-ring quinone. See [experimental pathway kinetics](https://pubmed.ncbi.nlm.nih.gov/6097187/) and [pH-dependent thermochemistry and electrochemistry](https://pubmed.ncbi.nlm.nih.gov/29787272/).

| Structure | Internal modes | Below 100 cm⁻¹ | 100–300 cm⁻¹ | Lowest (cm⁻¹) | C–O distances (Å) |
|---|---:|---:|---:|---:|---|
| Dopamine | 60 | 2 | 5 | 40.64 | 1.364, 1.371 |
| DOQ | 54 | 2 | 6 | 38.49 | 1.227, 1.222 |
| Leukoaminochrome | 54 | 0 | 5 | 108.29 | 1.368, 1.383 |
| Aminochrome | 48 | 2 | 2 | 57.75 | 1.243, 1.226 |

The amine-protonated dopamine and DOQ controls had 63 and 57 modes with minima at 43.97 and 36.92 cm⁻¹. All six selected structures had zero imaginary modes and the expected 3N−6 modes. The four neutral mode totals differ because the species have different hydrogen counts. A mode histogram is not a collection of independent samples or an experimental spectrum.

## What the eigenvectors add

At a stationary point H = ∇²V. The mass-weighted Hessian separates the motions into normal modes. For a distance q, we project its mass-weighted gradient onto each normal mode and normalize the squared projections to sum to one. These weights show which modes change that distance to first order. They are **not** IR intensities, thermal amplitudes, or reaction probabilities.

- **Oxidation, open chain:** the strongest individual dopamine C–O contributions occur near 1,161 and 1,213 cm⁻¹. For DOQ the two dominant contributions for one carbonyl are 1,600 and 1,633 cm⁻¹ (41% and 36%); the other puts 69% in the 1,647 cm⁻¹ mode. Protonated DOQ retains the carbonyl band but the weights change.
- **Oxidation, closed ring:** leukoaminochrome spreads its two phenolic C–O motions among mixed modes. Aminochrome puts 66% and 75% of the corresponding carbonyl projections in modes at 1,548 and 1,613 cm⁻¹, respectively. In the separate [ORCA thermochemistry record](../../record/comproportionation.md), the reported aminochrome C=O lengths are 1.2262 and 1.2425 Å. The close geometric agreement does not validate the xTB frequencies.
- **Ring closure:** in the selected DOQ structure, the nitrogen is 3.03 and 4.47 Å from the two carbons adjacent to the side-chain attachment. Modes below 300 cm⁻¹ carry 41% and 35% of the respective squared distance projections. Dopamine also has substantial projection there (41–43%). For aminochrome the closed N–C distance is 1.331 Å; its principal projection lies at 1,642 cm⁻¹ (42%), and effectively none is below 300 cm⁻¹. The ring still has low-frequency motion, but that motion scarcely stretches this bond. The closest carbon changes between our neutral and ammonium DOQ snapshots; these snapshots are not a conformer ensemble or a reactivity ranking.

## What this says about V, and what it doesn't

A Hessian samples local curvature, not the height or shape of the full potential. The four optimized neutral DOQ starts ended at relative electronic energies of 0.000, 0.009, 0.963, and 1.057 kcal/mol. Closely spaced solutions may be duplicates or symmetry equivalents; the list is not a count of distinct basins or a Boltzmann analysis. For cross-redox energies, use a balanced reaction and a defined reference for proton/electron exchange. To compare kinetics, validate a saddle or path; a short N···C distance or a low-frequency mode is not a barrier measurement.

The [archived CGA/dopamine-semiquinone HAT system](https://github.com/InquilineKea/cga-dopamine-semiquinone-hat) illustrates the distinction without being any of these monomers. Its encounter and saddle Hessians both have 13 positive modes below 100 cm⁻¹, but its saddle has a 1,391i cm⁻¹ H-transfer mode. The hybrid re-score raises the electronic barrier from 6.77 to about 15.7 kcal/mol on the archived geometry pair; it does not supply a hybrid Hessian. Similarly, the [ascorbate reference KIE](../../record/kie_hessians/ascorbate__sqa/KIE_RESULT.md) belongs to ascorbate + *o*-benzosemiquinone, not aminochrome or leukoaminochrome.

**Best next calculation:** repeat the neutral DOQ and aminochrome Hessians at a matched DFT level, using more than one DOQ conformer. Then check whether a validated DOQ → leukoaminochrome cyclization saddle follows the low-frequency approach motion, or a different coordinate involving solvent/protons. The current analysis resolves neither the cyclization barrier nor a cellular pathway.

## Replay

Software: xTB 6.6.1, [GFN2-xTB](https://doi.org/10.1021/acs.jctc.8b01176) with [ALPB water](https://doi.org/10.1021/acs.jctc.1c00471), closed-shell settings for all six pilot structures. RDKit ETKDGv3 (seed 731) and MMFF94s provided and presorted starting geometries. Up to four starts per species were optimized with xTB's `verytight` setting; only the lowest found got a numerical Hessian. The data cover a small, bounded search, not a global minimum guarantee.

- [Summary CSV](summary.csv), [coordinate projections](projections.txt), and six JSON files with signed frequencies and within-species energies.
- [Original Cartesian matrices, starting geometries and optimized XYZs](xtb-matrices.tar.gz). SHA-256: `3878d18ba969b74f705bd8ff0ff8ed21aba051ef975c911300df834af939387c`.
- [Starter/optimizer script](pilot.py) and [independent projection script](modes.py). To replay the archived matrices with Python and NumPy from this directory:

```sh
tar -xzf xtb-matrices.tar.gz
sha256sum -c SHA256SUMS.txt
python modes.py
```

The projection script reproduced the archived xTB frequencies within 0.002 cm⁻¹. Indices printed in the projection report are one-based and refer to each system's own XYZ ordering. Do not compare matrix indices across species without atom mapping.
