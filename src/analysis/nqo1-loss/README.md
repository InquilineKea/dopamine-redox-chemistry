# Dopamine after NQO1 loss
## A computational project with a corrected pathway, executable tests, and a falsification plan

**Question.** When the NQO1 two-electron return route is weak or absent, does aminochrome exposure rise? Does the ring-closed leukoaminochrome-o-semiquinone radical necessarily rise with it?

**Answer from the model, not from human measurements:** No, the two pools need not move together. In this linear pulse model, aminochrome exposure increases when reducing aminochrome makes an effective route out of its pool unavailable. Whether the radical moves in the same direction depends on which species feeds it. If leukoaminochrome only stores material temporarily and eventually returns it to aminochrome, NQO1 can delay exposure without changing lifetime aminochrome exposure.

![Separating aminochrome and radical exposure](results/Scenario_Results.png)

**New measurement benchmark:** [which readouts distinguish the routes?](DESIGN_BENCHMARK.md) · [Watch the corrected movie](media/Dopamine_in_Motion_NQO1_and_Radical.mp4) · [Download the model and full results](NQO1_Dopamine_Project.zip)

> **Assay follow-up:** [chemically specific radical assay brief and software](radical-assay/README.md). The design is not a validated biological assay.

> **DFT follow-up:** [one-electron attachment pilot](one-electron-pilot/README.md), with structures, converged PBE energies, and recorded limits. Not a measured rate.

> **Vibrational gating:** [distance-dependent HAT pilot and reproducibility package](vibrational-gating/README.md). The leukoaminochrome target remains separate from the ascorbate reference.

### 1. Pathway and evidence

| Reaction or routing | Status |
|---|---|
| Open-chain dopamine-o-quinone (DOQ) → **leukoaminochrome** → **aminochrome** | Upstream cyclization then oxidation; the first arrow does not depend on NQO1. The model starts with a DOQ pulse. [Experimental pathway kinetics](https://pubmed.ncbi.nlm.nih.gov/6097187/) and [pH-sensitive chemistry](https://pubmed.ncbi.nlm.nih.gov/29787272/). |
| **Aminochrome → leukoaminochrome** | NQO1-mediated two-electron route, distinct from the upstream route. [Cell-model evidence](https://pmc.ncbi.nlm.nih.gov/articles/PMC4833033/). |
| **Aminochrome → leukoaminochrome-o-semiquinone radical** | One-electron branch. This is a distinct chemical species, not leukoaminochrome and not the earlier open-chain dopamine semiquinone. It has been studied as a neurotoxic species in experimental models. [Primary study](https://pubmed.ncbi.nlm.nih.gov/15193303/). |
| **Leukoaminochrome → same radical** | Optional effective oxidative route; its contribution to net cellular flux is unknown. It is deliberately off in the core run and separately tested rather than silently included. [Primary redox study](https://pubmed.ncbi.nlm.nih.gov/9038184/). |
| **DOQ → 5-S-glutathionyl-dopamine** | Published upstream GSTM2 chemistry. [Primary study](https://pubmed.ncbi.nlm.nih.gov/10903891/). |
| **Aminochrome → 4-S-glutathionyl-5,6-dihydroxyindoline** | Published downstream GSTM2 chemistry; distinct from the upstream product. [Primary study](https://pubmed.ncbi.nlm.nih.gov/9038184/). |

Other removal and return rates are effective bookkeeping terms, not identified enzymes or claims of net ROS production. Prior NQO1 P187S homozygote tissue work supports considering a near-null regime, but neither the **illustrative 5% setting** nor any model output measures residual activity in an individual, tissue or neuron. [Genotype–phenotype study](https://pubmed.ncbi.nlm.nih.gov/10208650/).

### How bound FAD lets NQO1 reduce aminochrome

**NQO1 (DT-diaphorase) uses its own bound FAD to reduce aminochrome back to leukoaminochrome.** NADH or NADPH first reduces the bound FAD. The reduced flavin then passes two reducing equivalents to aminochrome, regenerating FAD without releasing a free semiquinone in that step. FAD is the reusable relay, not a freely circulating reagent. [NQO1 catalytic study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7554937/) · [Aminochrome study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4833033/)

**The P187S bottleneck appears to be recharging the flavin.** In one purified-enzyme study, that step was about **300× slower with NADH and 70× slower with NADPH**, based on bimolecular rate constants. Once the flavin was reduced, it still reduced **benzoquinone and menadione** within the instrument’s ~5 ms dead time. Those were model quinones: the slowdown numbers aren’t aminochrome-specific and do not measure cellular flux. [P187S kinetics study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4612375/)

That makes **NQO1 the two-electron bypass** and **GSTM2 the trapping route**. NQO1 returns aminochrome to the unconjugated catechol; GSTM2 makes the distinct product 4-S-glutathionyl-5,6-dihydroxyindoline, which resisted reoxidation under the published test conditions. Avoiding the radical on one turnover and trapping the quinone in a more oxidation-resistant product are different wins. [GSTM2 product study](https://pubmed.ncbi.nlm.nih.gov/9038184/)

**Reaction energies:** [Labeled flavin–aminochrome exchange and both semiquinones](FAD_AMINOCHROME_ENERGETICS.md). See the donor midpoint, cyclic voltammetry proxy, and the still-unresolved one-electron steps.

### 2. Computation and results

One unit of DOQ enters a linear, mass-conserving network. Rate constants and time are dimensionless for interpretation (per arbitrary model time unit). AUC is the modeled concentration-fraction integral, not exposure in a person. Lifetime AUC and finite follow-up at model time 12 are reported separately. WT denotes the model reference rate of 0.8; near-null uses 0.04. No rate was fit to biological data.

| Scenario | Aminochrome lifetime AUC | Radical lifetime AUC | Upstream leuko formation |
|---|---:|---:|---:|
| Reference WT | 0.441 | 0.334 | 0.667 |
| 5% NQO1, other rates held fixed | 0.612 | 0.463 | 0.667 |
| 0% NQO1 | 0.624 | 0.473 | 0.667 |
| 5% NQO1 + doubled late GSTM2 term | 0.408 | 0.309 | 0.667 |
| 5% NQO1 + doubled early GSTM2 term | 0.556 | 0.421 | 0.606 |
| WT, no leuko exit or leuko → radical | 0.971 | 0.736 | 0.667 |
| 5% NQO1, same storage-only assumption | 0.971 | 0.736 | 0.667 |
| WT, additional leuko → radical pathway | 0.391 | 1.077 | 0.667 |
| 5% NQO1, same additional pathway | 0.563 | 0.976 | 0.667 |

1. **Reducing the return route leaves upstream formation intact.** In the baseline, going from reference to 5% increases both integrated pools about **39%**, but has no effect on the 0.667 upstream branch yield.
2. **Storage is different from exit.** In the storage-only limit, early aminochrome AUC (through model time 12) rises from **0.797 to 0.922** even though lifetime AUC is unchanged. A short observation can mistake delayed exposure for true removal.
3. **The radical can move in the opposite direction.** With the optional oxidative route enabled at 0.25 and everything else held fixed, the same NQO1 reduction increases aminochrome AUC **44.0%** while decreasing radical AUC **9.4%**. This is a counterexample to assuming one measures the other, not a prediction that the radical decreases in vivo.
4. **Early and late GST terms have different fingerprints.** Doubling the modeled upstream term lowers delivery to the closed-ring pool; doubling the downstream term does not. The two corresponding conjugates provide a way to distinguish those explanations experimentally. The rate doublings are sensitivity controls, not proposed treatment effects.

#### Why the direction can flip

Write `n` for the NQO1 rate, `o` for the effective leuko → aminochrome rate, `l` for other leuko exit, `s` for leuko → radical, `r` for aminochrome → radical, `g` for downstream GSTM2, `p` for other aminochrome removal, and `b, e` for radical return and terminal exit. Let `U` be upstream leuko delivered from DOQ. Define:

```
β = b + e
α = g + p + r·e/β
δ = o + s·b/β
j = o + s + l
AUC(aminochrome) = U·δ / (j·α + n·(j − δ))
AUC(radical)    = [r·AUC(aminochrome) + s·AUC(leuko)] / β
AUC(leuko)      = (n + α)·AUC(aminochrome) / δ
```

For positive parameters in this network, the direction of the radical response to **increasing** NQO1 is given by the sign of **s(g + p) − rl**. The balance is between radical production from the recycled leuko pool and diversion from the aminochrome pool. There is no general biological law hiding in this equation: it depends on first-order, constant, independent rate terms with no feedback or enzyme saturation.

### 3. Tests executed

- **245** baseline parameter combinations (7 residual-NQO1 fractions × 7 leuko exit rates × 5 downstream GST rates) and a **961**-point two-route map.
- **Nine automated tests**, including randomized checks over **240** rate sets, conservation, non-negativity, numerical agreement between adaptive integration and matrix exponentials, quadrature agreement, terminal branch accounting, the complete NQO1-loss and storage-only limits, and the conditional radical sign.
- No animal, cell or human experiments; no new DFT/CCSD calculations in this project pass. The [six archived xTB monomer Hessians](https://github.com/InquilineKea/dopamine-redox-chemistry/tree/main/src/analysis/dopamine-curvature) support structure and mode comparisons only. The [archived DFT](https://github.com/InquilineKea/dopamine-redox-chemistry) supports one matched barrier benchmark and a scan discrepancy. Neither supplies rates for this model. The [corrected movie](media/Dopamine_in_Motion_NQO1_and_Radical.mp4) is explanatory; see the [held-out synthetic benchmark](DESIGN_BENCHMARK.md) for the next computational test.

### 4. Next experimental stages, in order

1. **Verify the two entrances to leukoaminochrome.** Compare time-resolved precursor and product identity in defined reference systems starting from DOQ versus aminochrome. Confirm what can form without NQO1 and what tracks the two-electron return. Include source-free blanks and controls for redox interconversion during collection or measurement.
2. **Discriminate the branches.** Compare matched WT, P187S/P187S, NQO1 knockout and WT add-back reference systems. Use a perturbation of GSTM2 with an inactive comparator; distinguish the two glutathionyl products by measurement rather than treating total adduct signal as protection. Include direct NQO1 activity measurement, not solely RNA or total protein.
3. **Measure residence time and products together.** Primary endpoint: preregistered fixed-window aminochrome AUC under matched substrate exposure. Co-primary mechanistic readout: a chemically specific measure for the named radical, with assignment and interference controls; report it separately. Measure leukoaminochrome and both GST conjugates on the same time axis. A nonspecific ROS probe cannot identify the branch.
4. **Try to falsify the model before expanding it.** A WT add-back that changes the upstream DOQ cyclization directly would challenge separation of the branches. Identical early and late trajectories with a large measured exit route would challenge the modeled role of recycling. If the radical is not distinguishable or fitted branch rates are non-identifiable, report failure to discriminate rather than claiming a mechanism.
5. **Fit only measured rates, then hold something out.** Fit candidate networks including no-leuko-exit and optional leuko-radical routing, test predictions on a held-out perturbation and repeat on independent preparations. Keep model clocks, sampling uncertainty, and genotype versus enzyme activity explicit. Do not infer neuronal toxicity, personal exposure or clinical intervention efficacy from this model.

### Replay

```sh
python3 -m pip install -r requirements.txt
python3 model.py
python3 test_model.py
python3 plot.py
```

[Summary](results/summary.json) · [Trajectories](results/trajectories.csv) · [Baseline grid](results/sweep.csv) · [Optional radical route grid](results/radical_route_sweep.csv) · [Test log](test-log.txt)

