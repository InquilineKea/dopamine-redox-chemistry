# Recombination scan for allyl perthiyl radicals

Reaction: 2 allyl–S–S• → allyl–S–S–S–S–allyl. The newly formed bond is the **middle S–S bond**. The frozen scan splits the archived closed-shell product across that bond and translates one intact fragment along the bond vector, without relaxing orientations or internal coordinates. It tests one entrance geometry, not a minimum-energy path. The 5 Å triplet, where available, is a convenient common reference for this orientation; it is not an infinite-separation free energy.

A broken-symmetry (BS) singlet guess is built from separately converged localized fragment doublets with opposite spin polarization. BS is an unrestricted determinant, not an exact spin eigenstate. A triplet is started with parallel fragment spin, and restricted closed-shell is a near-bond comparator only. Rejecting a collapsed BS root does not prove a singlet state is absent. In particular, spin crossing, orientational sampling, diffusion and solvent free energies are not included.

**PySCF 2.14.0 PBE/6-31+G; DF-J, def2-universal-jfit; ddCOSMO water ε 78.3553, lmax 3, Lebedev 7; XC grid level 0; 500 MB configured; one CPU thread per point.** Thresholds 3e−8 Eh and 1e−4; 65 SCF cycles, 190 s wall cap per dimer point. See raw records for actual grid count, peak RSS, wall time, geometry hashes and fragment Mulliken spin.

| Distance Å | Requested state | E − E(triplet at 5 Å), kcal/mol | ⟨S²⟩ | Fragment spin | Review gate |
|---|---|---:|---:|---|---|
| 2.10 | BS | — | 0.000 | -0.00 +0.00 | collapsed/unassigned |
| 2.10 | RKS | -13.72 | — | — | accepted |
| 2.60 | BS | — | 0.000 | -0.00 +0.00 | collapsed/unassigned |
| 2.60 | T | +14.35 | 2.001 | +1.00 +1.00 | accepted |
| 3.40 | BS | -5.13 | 0.410 | +0.63 -0.63 | accepted |
| 3.40 | T | +0.85 | 2.002 | +1.00 +1.00 | accepted |
| 5.00 | BS | -0.09 | 0.992 | +0.99 -0.99 | accepted |
| 5.00 | T | +0.00 | 2.002 | +1.00 +1.00 | accepted |

No rate, verified transition state, or mechanism is inferred from a rigid distance scan. [Raw points, geometries, and runner](evidence.json).
