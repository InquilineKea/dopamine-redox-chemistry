# Polarized-basis check: allyl perthiyl oxygen addition vs recombination

The same four coordinates come from the [published radical-fate study](../RADICAL_FATE.md). Each geometry file is byte-hashed against its archived coarse-basis PBE record. No geometry was reoptimized. R is the **allyl perthiyl radical**, allyl–S–S•, not the allyl carbon radical. Triplet O2 and isolated R doublet are the separated reactants for the doublet adduct. A covalent adduct still has an unpaired electron. The dimer is closed-shell diallyl tetrasulfide.

| Method | R• + O2 → doublet adduct | 2 R• → closed-shell dimer |
|---|---:|---:|
| GFN2-xTB/ALPB water | −56.21 | −36.55 |
| PBE/6-31+G / ddCOSMO water / XC grid 0 | +25.76 | −20.20 |
| PBE/def2-SVPD / ddCOSMO water / XC grid 1 | +14.26 | -29.90 |
| PBE0/def2-SVPD / ddCOSMO water / XC grid 1 | +23.06 | incomplete or rejected |

Electronic differences, kcal/mol relative to separated reactants. For reproducibility, these are PySCF 2.14.0 unrestricted calculations for open-shell states and restricted for the dimer, basis def2-SVPD and DF-J (def2-universal-jfit), ddCOSMO ε 78.3553, Lebedev order 7 / lmax 3, XC grid level 1, one CPU thread per point, 420 MB configured, 190 s per-point cap, SCF tolerances 3e−8 Eh / 1e−4 and 75 cycles. Pointwise actual grid counts, measured process peak RSS, wall times, state checks and geometry hashes are in the ledger. Comparing PBE with PBE0 at def2-SVPD isolates the XC-functional choice within this protocol; comparing polarized-basis PBE with the prior PBE changes the basis **and** grid. Neither comparison measures an activation barrier, standard free energy, spin crossing, radical concentration, or rate. A favorable oxygen adduct does not establish propagation; a favorable dimer does not establish termination in an actual mixture.

| Species | Method | Accepted | ⟨S²⟩ (open shell) | Actual XC points | Peak RSS (MiB) | Wall (s) |
|---|---|---|---:|---:|---:|---:|
| cell_O2 | PBE | True | 2.0043337065799873 | 10360 | 146.6 | 0.9 |
| cell_O2 | PBE0 | True | 2.009923450172673 | 10360 | 151.2 | 1.0 |
| cell_allylS4allyl | PBE | True | RKS | 81064 | 528.2 | 144.2 |
| cell_allylSS_rad | PBE | True | 0.7521951712305288 | 40536 | 395.2 | 26.3 |
| cell_allylSS_rad | PBE0 | True | 0.754993231975142 | 40536 | 397.3 | 65.7 |
| cell_allyl_O2_adduct | PBE | True | 0.7517130139205435 | 50896 | 494.9 | 60.2 |
| cell_allyl_O2_adduct | PBE0 | True | 0.7553585282054343 | 50896 | 498.3 | 160.7 |

[Inputs, raw energy/state records, and complete runner](evidence.json).

**Outcome:** Both polarized-basis functionals put covalent oxygen addition uphill. PBE additionally puts recombination downhill. The PBE0 dimer job hit the 190 s wall cap, so no hybrid dimer energy is reported. The signed oxygen-addition result is therefore reproduced at the two tested DFT functionals; the thermochemistry of the dimer is corroborated by the two PBE profiles, not independently by the hybrid. Competition between these pathways remains unresolved kinetically.
