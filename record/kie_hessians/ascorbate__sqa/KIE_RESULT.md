# H/D kinetic isotope effect, `ascorbate__sqa`

Computed 2026-12-18 on the workstation that holds the Hessians, from the files
in this directory. Nothing was recomputed in ORCA. Scripts: `kie.py` (parsing,
projection, isotopic frequencies) and `eckart.py` (tunnelling and the KIE).

## Answer

| | 298.15 K | 310.15 K | 323.15 K |
|---|---:|---:|---:|
| semiclassical (no tunnelling) | 4.30 | **4.08** | 3.88 |
| with Wigner tunnelling | 5.49 | **5.16** | 4.85 |

**Report this as an r2SCAN-3c KIE of roughly 4 without tunnelling, or 5 with a
Wigner correction, at body temperature.** A normal primary H/D effect for
hydrogen-atom transfer.

Eckart tunnelling was also implemented and **should not be used here** - see
below. It returns 3.41, with an inverse tunnelling ratio, for a reason that is
a property of the barrier rather than of the method.

## The Eckart result is not usable, and the reason matters

| | V1 (ZPE-corrected) | V2 | nu* | kappa_Eckart | kappa_Wigner |
|---|---:|---:|---:|---:|---:|
| H | **0.488** | 3.192 | 1042.53 | 1.409 | 1.975 |
| D | 1.314 | 4.104 | 791.39 | 1.689 | 1.562 |

`kT` at 310.15 K is **0.616 kcal/mol**. The zero-point-corrected forward barrier
for H is **0.488 kcal/mol - below kT**. There is effectively no barrier left to
tunnel through, so an Eckart correction is not meaningful, and the inverse
ratio (kappa_H < kappa_D) is an artefact of D retaining a larger barrier rather
than a physical statement.

Electronic barriers are forward 3.17 and reverse 6.02 kcal/mol; the H transfer
costs so much zero-point energy at the saddle (the O-H stretch becomes the
reaction coordinate) that ZPE correction almost erases the forward barrier.

**This is the same pathology this repository already documents.** r2SCAN-3c
underestimated a catechol HAT barrier by 9.41 kcal/mol against DLPNO-CCSD(T),
and the failure is density-driven and specific to this kind of transfer. Here
the barrier is so low that the tunnelling treatment collapses. A correlated or
hybrid saddle would very likely give a real barrier, a usable Eckart kappa, and
a larger tunnelling contribution than Wigner gives.

Prefer the **semiclassical** number. It depends on frequencies and zero-point
energies, not on the barrier height, so it is the part of this calculation least
exposed to the method's known failure. The Wigner value is also barrier-free -
it uses only `nu*` - so it is similarly robust, but Wigner is derived for small
`h.nu/kT` and here `h.nu/kT = 4.84`, where it understates tunnelling.

## Validation performed

- **The machinery reproduces ORCA's own frequencies**, from the same Cartesian
  Hessian, for all three structures: max deviation **0.0002 cm-1** across 87
  modes each. This is the check that the projection and mass-weighting are right.
- **Stationary points are what they should be**: reactant complex 0 imaginary
  modes, product complex 0, saddle exactly 1 (at -1042.53 cm-1).
- **The Eckart implementation reduces to Wigner** in the shallow-barrier limit,
  ratios 1.000 / 1.001 / 1.005 at 80 / 150 / 250 cm-1 - the limit where the two
  must agree. A symmetric barrier gives P(E=V1) = 0.5035, near the required 1/2.
- **`nu*_H/nu*_D = 1.3173`** against sqrt(2) = 1.4142 for pure hydrogen motion,
  consistent with atom 18 carrying 13.3x the displacement of any other atom but
  not quite all of it.

Two bugs were caught by these checks rather than shipped: the projection
initially discarded the imaginary mode as if it were a rotation (dropping the
six lowest signed eigenvalues instead of the six smallest in magnitude), and the
Eckart `2.pi.d` term initially carried a denominator it should not have, which
drove transmission to zero even above the barrier.

## Scope

Charge **-2** channel, not the physiological one, roughly 6.7 kcal/mol above it.
Harmonic throughout, continuum solvation, one conformer. Rigid-rotor harmonic
oscillator partition functions; the rotational contribution is 1.0000 because
the moment-of-interia ratios cancel between saddle and reactant complex to four
figures. No variational transition state, no multidimensional tunnelling.
