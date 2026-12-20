# What to measure next: synthetic study-design benchmark

**Result:** Measuring aminochrome alone missed all 16 simulated cases in which both aminochrome and leukoaminochrome fed the radical. Adding leukoaminochrome alone identified 2/16. Adding the radical identified 16/16 at both simulated noise levels. The two distinct GST products added little to that specific classification at the default noise level, but made the held-out predictions substantially better and helped distinguish storage from exit at higher noise.

## Method

Three candidate families: **storage only** (no nonoxidative leuko exit and no leuko → radical branch), **leuko exit** (exit allowed, direct leuko → radical disabled), and **two routes** (exit and direct leuko → radical allowed). In all three, aminochrome can feed the radical, and the upstream and downstream GST paths have distinct measured products.

For each family, generate 16 synthetic sets from modest random variation in the model rates. Each set has two declared NQO1 scenarios (reference and 5%, not fitted to individuals), six sampling times after a normalized DOQ pulse, and additive independent Gaussian noise. The default per-point standard deviation is 0.004 + 0.05 × signal; a stress run doubles it. All units are normalized or arbitrary. The same paired draws are used across panels and across noise levels. Fit each candidate family with the measured training channels only, starting from two points in log-parameter space. Rank by BIC with known pointwise weights. The held-out challenge switches the simulated initial pulse from DOQ to **aminochrome**. It scores predictive RMSE against the latent simulator truth across the same five molecule/product readouts for every training panel, not against biological data. The upstream conjugate is zero by construction in this held-out pulse; upstream parameter error is separately evaluated against simulator truth.

## Results

| DOQ-pulse training panel | Correct family / 48, default | Correct family / 48, 2× noise | Median held-out RMSE, default | Median held-out RMSE, 2× |
|---|---:|---:|---:|---:|
| Aminochrome only | 30 | 25 | 0.06802 | 0.10828 |
| + leukoaminochrome | 33 | 27 | 0.06655 | 0.08787 |
| + separate radical measurement | 48 | 44 | 0.01404 | 0.02943 |
| + both GST products | 48 | 48 | 0.00466 | 0.00931 |

For the two-route generating family alone, the counts are **0, 2, 16, 16** at default noise and **0, 0, 16, 16** at double noise (each out of 16). At double noise, the core-plus-radical panel's remaining errors misclassified leuko exit, not the second radical source. The two GST products reduced median held-out RMSE about **3×** relative to the core-plus-radical panel at either noise setting. This comparison adds measurements; it is **not a cost-matched assay comparison**.

### Commit to a measurable first experiment

1. Distinguish aminochrome, leukoaminochrome and **leukoaminochrome-o-semiquinone** with chemistry-specific assignment and recovery controls. If radical identity or recovery fails, say the two-route mechanism remains unresolved; do not substitute total ROS and claim the mechanism was identified.
2. Use the aminochrome-start challenge as a held-out test after fitting the DOQ-start time courses. Keep NQO1 activity and the distinct upstream/downstream GST conjugates separate. If material is limited, prioritize a validated radical readout before adding broad profiling.
3. Re-evaluate on independent preparations. This benchmark is an optimistic recovery test among candidate models from the same linear generator; it does not cover model misspecification, uncertain residual NQO1 activity, realistic correlation/censoring in assay errors, or unidentified intermediates. No cells, animals, or human samples were tested here.

## Replay

```sh
python design.py
DESIGN_NOISE=2 DESIGN_OUT=results/noise_2x python design.py
python design_plot.py
```

[Default per-trial outcomes](results/design_trials.csv) · [Double-noise outcomes](results/noise_2x/design_trials.csv) · [Code](design.py)

