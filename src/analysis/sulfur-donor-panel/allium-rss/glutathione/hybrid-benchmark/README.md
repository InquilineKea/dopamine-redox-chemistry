# Onion sulfur transfer: the proton bookkeeping survives a hybrid DFT check

The oxidized-minus-unoxidized sulfur-attack contrast depends on whether the departing group retains a proton. In the formal correction shown here, the common glutathione-containing terms cancel: the remaining balanced exchange is `RS− + MeSOH → RSH + MeSO−`, where R is E- or Z-1-propenyl. Positive numbers mean that assigning the proton to the leaving group shifts the relative product-energy contrast against attack at the oxidized sulfur. This is not the full branch contrast, a pKa, or a rate.

| Model | E (kcal/mol) | Z (kcal/mol) |
| --- | ---: | ---: |
| GFN2-xTB / ALPB water | +4.55 | +4.28 |
| PBE / 6-31+G / ddCOSMO water | +27.33 | +29.10 |
| COACH (VV10 + D4-ATM) / 6-31+G / ddCOSMO water | +28.89 | +30.67 |
| ωB97M-V / 6-31+G / ddCOSMO water | +28.78 | +30.42 |
| Skala 1.1 rev1 (+ D3) / 6-31+G / ddCOSMO water, compact XC grid | +29.11 | +30.47 |

The twelve new restricted, density-fitted hybrid single points converged in PySCF 2.15.1. DFT geometries were fixed at the original GFN2-xTB/ALPB-water fragment minima. COACH and ωB97M-V agree within 0.25 kcal/mol for both cycles. That agreement checks functional sensitivity at fixed geometry and solvation; it does not validate the continuum, proton populations, rates, or a glutathione product ranking. The magnitude (roughly 30 vs 4 kcal/mol) is not a correction to add blindly to the full xTB route.

![Model-labeled comparison](onion_exchange_with_skala.png)

## Skala CPU replication

All six aqueous fragment single points converged with **Skala 1.1 rev1 / 6-31+G / ddCOSMO water**, using the same geometries and an unpruned compact (30,110) XC grid. The D3 correction shipped with the model was enabled. A denser parallel trial exceeded VM memory and was excluded. The compact result checks agreement in this calculation, not grid convergence or general model validity. The published H₂ smoke test reproduced to ~4×10⁻⁹ Eh on CPU (gas, def2-TZVP, 1.4 Å).

[Skala numerical comparison](exchange_with_skala.csv) · [Skala method and checkpoint checksum](skala-method.txt) · [CPU inputs and numerical logs](skala_cpu_reproducibility.zip) · [Skala integration documentation](https://microsoft.github.io/skala/pyscf/singlepoint.html)

## Why a saddle matters

[Readable reaction post](why_a_saddle_matters.md) · [Numerical results](exchange_comparison.csv) · [Reproducibility bundle](onion_COACH_DFT_reproducibility.zip)

![Archived path curves, explicitly not saddles](sulfur_paths_not_saddles.png)

These paths are archived seven-image GFN2-xTB/ALPB-water calculations with full glutathione thiolate. The highest Z-onion image is the product endpoint, +11.36 kcal/mol relative to encounter. The allicin path reached an interior peak but did not meet the projected-force convergence criterion (0.271 eV/Å residual). Neither is a validated transition state. The discriminating evidence would be a stationary structure with one appropriate negative-curvature mode, followed by an IRC reaching the intended basins in both directions.

Method sources: [COACH paper](https://arxiv.org/abs/2603.23466) · [COACH implementation](https://github.com/JiashuLiang/COACH/tree/b9fbd8e5f2b34237e93e8581308f07a2b0927b7a) · [Original glutathione benchmark](../README.md).
