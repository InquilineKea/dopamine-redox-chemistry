# H/D kinetic isotope effect, `ascorbate__sqa`

Computed 2026-12-18 on the workstation that holds the Hessians, from the files
in this directory. Nothing was recomputed in ORCA. Scripts: `kie.py` (parsing,
projection, isotopic frequencies) and `eckart.py` (tunnelling and the KIE).

> **Scope: this is the model system, not leukoaminochrome.** `ascorbate__sqa` is
> C12H11O8, charge -2, doublet - ascorbate monoanion donating its enol O-H to an
> ***o*-benzosemiquinone radical anion**. There is no nitrogen anywhere in these
> files. The panel's leukoaminochrome variants are `lac` and `laca`, and
> `ascorbate__laca` produced **no r2SCAN-3c saddle at all** (its scan was logged
> barrierless), so no Hessian and no KIE exist for it. The model is the only
> place in the panel where a saddle survived to be differentiated twice. See
> [HESSIAN_EXPLAINER.md](../../../HESSIAN_EXPLAINER.md) sections 1 and 10.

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

---

# Update: re-scored with wB97M-V barriers

The section above reports Eckart as unusable because the r2SCAN-3c barrier
nearly vanishes after zero-point correction.  That is fixable without new
calculations: wB97M-V/def2-SVP single points at these same geometries were
already in the panel (`re_wb.out`, `ts_wb_acc.out`, `ts_wb_don.out`,
`pr_wb.out`).  Script: `kie_hybrid.py`.

|  | r2SCAN-3c | wB97M-V | shift |
|---|---:|---:|---:|
| forward barrier | 3.17 | **11.50** | **+8.33** |
| reverse barrier | 6.02 | 14.81 | +8.79 |

**The +8.33 kcal/mol shift is an independent echo of this repository's headline
result.**  That number was 9.41 for the catechol self-exchange against
DLPNO-CCSD(T).  Here, on a different reaction in the same family and against a
hybrid rather than a correlated reference, the same functional is low by a
similar amount in the same direction.  It is not a second benchmark - there is
no correlated reference on this reaction - but it is a second instance.

The two broken-symmetry saddle solutions differ by 0.0026 kcal/mol, so they are
degenerate as the symmetry requires, and the choice between them is immaterial.

## The tunnelling correction now works

| iso | V1 (ZPE) | V2 (ZPE) | nu* | kappa_Eckart | kappa_Wigner |
|---|---:|---:|---:|---:|---:|
| H | **8.820** | 11.974 | 1042.53 | 3.061 | 1.975 |
| D | 9.645 | 12.886 | 791.39 | 1.871 | 1.562 |

The ZPE-corrected barrier for H rises from 0.488 to **8.820 kcal/mol**, well
clear of kT = 0.616, so there is a real barrier to tunnel through.  Eckart now
exceeds Wigner (3.061 against 1.975), which is what should happen at
`h.nu/kT = 4.84`, where Wigner is known to understate tunnelling.

## Revised answer

| | 298.15 K | 310.15 K | 323.15 K |
|---|---:|---:|---:|
| semiclassical | 4.30 | 4.08 | 3.88 |
| with Wigner | 5.49 | 5.16 | 4.85 |
| **with Eckart** | **7.38** | **6.68** | **6.07** |

**Quote 6.7 at body temperature.**  Tunnelling contributes a factor of 1.64,
and kappa_H = 3.06 means roughly two thirds of the hydrogen flux at 310 K goes
through the barrier rather than over it.

## What is still r2SCAN-3c here

Only the barrier was re-scored.  **The geometry, the zero-point energies and
`nu*` are all still r2SCAN-3c's**, because that is all the stored Hessians can
give.  That matters more than it sounds: a functional that misplaces the barrier
height by 8 kcal/mol has probably also moved the saddle along the reaction
coordinate, and `nu*` sets the tunnelling directly.  A saddle optimised at
wB97M-V with its own Hessian would settle it.  Until then, treat 6.7 as a
hybrid-barrier estimate on an r2SCAN-3c saddle, not a converged prediction.

The semiclassical value of 4.08 is unchanged by any of this, because it never
depended on the barrier.

---

For what the Hessian actually contains, why `nu*` needs the whole matrix, and a
measured breakdown of Wigner vs Bell vs Eckart on this barrier, see
[HESSIAN_EXPLAINER.md](../../../HESSIAN_EXPLAINER.md).  The numbers there are
printed by [`hessian_anatomy.py`](hessian_anatomy.py) in this folder.
