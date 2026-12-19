# After hydrogen transfer: allyl perthiol and modafinil radical fate

## Is an allyl-perthiol H-transfer saddle verified?

No. The first two searches on neutral dopamine and leukoaminochrome semiquinones reached the force threshold but did not show an appreciable imaginary H-transfer mode. The tighter/shorter-approach retries are listed separately. A force-converged stationary candidate need not be a saddle. If an IRC is missing or its two branches do not reach opposite verified H connectivity, no transfer barrier is reported.

| Target | Pass | Force converged | Imaginary vibrational estimates, cm⁻¹ (magnitude >1) | Donor–H / acceptor–H Å | IRC |
|---|---|---|---|---|---|
| DA_SQ | allyl_saddles | True | 22.2, 17.2, 11.1, 7.5 | 1.340 / 1.930 | not validated |
| LAC_SQ | allyl_saddles | True | 28.7, 6.6 | 1.410 / 1.504 | not validated |
| DA_SQ | allyl_saddles_compressed | True | 329.3, 14.8, 7.2 | 3.080 / 0.966 | forward: False; reverse: False |
| LAC_SQ | allyl_saddles_compressed | True | 20.6, 16.8, 8.9, 3.4 | 1.414 / 1.487 | not validated |

Model: Sella 2.6.0, spin-polarized tblite 0.8.0 GFN2-xTB/ALPB water, default numerical quadrature, one requested BLAS thread, fixed mass-weighted diagnostic >80i cm⁻¹ for an appreciable mode, finite-difference Hessian at 0.01 Å offsets. Modes below the gate are reported rather than hiding softness or small imaginary features. These are not DFT saddles. See exact geometry, model settings, Hessian payload and measured loads in each record.

- [allyl_saddles_allylSSH_DA_SQ.json](allyl_saddles_allylSSH_DA_SQ.json)
- [allyl_saddles_allylSSH_LAC_SQ.json](allyl_saddles_allylSSH_LAC_SQ.json)
- [allyl_saddles_compressed_allylSSH_DA_SQ.json](allyl_saddles_compressed_allylSSH_DA_SQ.json)
- [allyl_saddles_compressed_allylSSH_LAC_SQ.json](allyl_saddles_compressed_allylSSH_LAC_SQ.json)

## What might the donor radical do next?

| Candidate endpoint | GFN2-xTB ΔE (kcal/mol) | PBE ΔE (kcal/mol) |
|---|---:|---:|
| allyl radical captures oxygen (doublet covalent endpoint) | -56.2109 | 25.7576 |
| allyl radical transfers an electron to O2 at fixed separated geometries | 25.2854 | pending/rejected |
| mod radical captures oxygen (doublet covalent endpoint) | -71.9156 | pending/rejected |
| mod radical transfers an electron to O2 at fixed separated geometries | 5.5693 | pending/rejected |
| Two allyl perthiyl radicals recombine to diallyl tetrasulfide | -36.5469 | -20.2023 |


The modafinil radical in this comparison is the **carbon-centered benzhydryl** radical, not sulfur-centered. The allyl perthiyl radical is a distinct sulfur-centered species. Both O2 addition candidates were checked for the intended heavy connectivity. Reaction with molecular oxygen may continue radical chemistry: a doublet covalent adduct retains one unpaired electron. Allyl perthiyl self-recombination to a **closed-shell** diallyl tetrasulfide is a different candidate endpoint. Even a downhill recombination product doesn't show which branch wins; oxygen concentration, radical concentration, spin accessibility, barriers and subsequent chemistry matter. Neither rate nor protection is inferred. The O2 adduct and separated electron-transfer channels should not be conflated.

Lookup exact model, measured resources and incomplete entries in [the species and contrast ledgers](README.md). PBE, when reported, is PySCF 2.14.0 PBE/6-31+G DF-J/ddCOSMO water grid level 0; requested one CPU thread, 420 MB configured. All reaction differences here are electronic, not free energies.

[Reproduction code, seeds and run status](radical-fate-scripts.json).

[Accepted PBE oxygen-adduct and recombination records](fate-dft-final.json). Under this PBE profile the recombination product is electronically downhill, while oxygen addition is uphill. The oxygen-adduct sign disagrees with xTB, and neither calculation supplies a rate.

**Follow-up:** [Matched polarized-basis PBE/PBE0 check](polarized-basis/README.md), using the identical archived geometry files. This page retains the original coarse-basis results for comparison.
