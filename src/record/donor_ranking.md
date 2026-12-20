# Antioxidant ranking: O-H bond free energies and radical-quenching driving forces

Free energies at 310.15 K, CPCM(water), on r2SCAN-3c geometries. kcal/mol.
Absolute bond free energies: G(ArO.) + G(H.) - G(ArOH), with the H atom computed here.

## O-H bond free energy of each donor

A weaker bond (smaller number) = the donor gives up its hydrogen more easily
= a better reducing agent for a radical.

| donor | r2SCAN-3c | wB97M-V/def2-SVP | wB97M-V/def2-TZVPPD | imag modes |
|---|---|---|---|---|
| catechol (o-diphenol reference) | 67.8 | 71.6 | 71.6 | 0/0 |
| phenol (tyrosine-like) | 75.2 | 80.0 | - | 0/0 |
| pyrogallol (gallate / EGCG ring) | 65.4 | 69.9 | - | 0/0 |
| hydroquinone (para-diphenol) | 68.9 | 73.7 | - | 0/0 |
| methyl caffeate (chlorogenic acid) | 67.1 | 71.2 | - | 0/0 |
| PMC (alpha-tocopherol / Trolox core) | 62.2 | 67.6 | - | 0/0 |
| ascorbate monoanion | 56.4 | 57.2 | 58.2 | 0/0 |

## Can each donor reduce the radical? (negative = yes, spontaneous)

donor-H + radical -> donor radical + reduced radical.  This is the difference of the
two O-H bond free energies, so the H-atom term cancels exactly and the CPCM errors
partly cancel with it.

### vs leukoaminochrome o-semiquinone (neutral)

| donor | r2SCAN-3c | wB97M-V/def2-SVP | wB97M-V/def2-TZVPPD |
|---|---|---|---|
| catechol (o-diphenol reference) | +14.2 | +12.4 | +12.7 |
| phenol (tyrosine-like) | +21.6 | +20.8 | - |
| pyrogallol (gallate / EGCG ring) | +11.9 | +10.7 | - |
| hydroquinone (para-diphenol) | +15.3 | +14.5 | - |
| methyl caffeate (chlorogenic acid) | +13.6 | +12.0 | - |
| PMC (alpha-tocopherol / Trolox core) | +8.6 | +8.4 | - |
| ascorbate monoanion | +2.9 | -2.0 | -0.7 |

### vs leukoaminochrome o-semiquinone anion (pH 7.4)

| donor | r2SCAN-3c | wB97M-V/def2-SVP | wB97M-V/def2-TZVPPD |
|---|---|---|---|
| catechol (o-diphenol reference) | +15.3 | +12.4 | +14.5 |
| phenol (tyrosine-like) | +22.7 | +20.7 | - |
| pyrogallol (gallate / EGCG ring) | +13.0 | +10.6 | - |
| hydroquinone (para-diphenol) | +16.4 | +14.5 | - |
| methyl caffeate (chlorogenic acid) | +14.6 | +12.0 | - |
| PMC (alpha-tocopherol / Trolox core) | +9.7 | +8.4 | - |
| ascorbate monoanion | +3.9 | -2.0 | +1.1 |

### vs o-benzosemiquinone (reference radical)

| donor | r2SCAN-3c | wB97M-V/def2-SVP | wB97M-V/def2-TZVPPD |
|---|---|---|---|
| phenol (tyrosine-like) | +7.4 | +8.4 | - |
| pyrogallol (gallate / EGCG ring) | -2.3 | -1.7 | - |
| hydroquinone (para-diphenol) | +1.1 | +2.1 | - |
| methyl caffeate (chlorogenic acid) | -0.7 | -0.4 | - |
| PMC (alpha-tocopherol / Trolox core) | -5.6 | -4.0 | - |
| ascorbate monoanion | -11.4 | -14.4 | -13.4 |

## Reading this

- A donor only helps if its own O-H bond is WEAKER than the one being formed.
- These are driving forces, not rates. A favourable number does not promise a low
  barrier, and that is the one thing only a transition-state search can give.
- Every reaction here is charge balanced except where a donor carries its own charge
  (ascorbate is a monoanion); those rows keep the charge on both sides too.
- Ascorbate vs leukoaminochrome is THERMONEUTRAL WITHIN METHOD ERROR, not favourable.
  The three methods disagree on the sign (neutral +2.9 / -2.0 / -0.7; anion +3.9 /
  -2.0 / +1.1) and def2-TZVPPD, added 2026-12-16 to settle it, landed between the
  other two and straddling zero.  So def2-SVP's negative value was partly a missing-
  diffuse-function artefact, but correcting it does not make the reaction go.  A gap
  this small is decided by concentration and pH, not by a better functional.

## Electrochemically anchored thermochemistry, added 2026-12-17

Raw CPCM BDFEs in the tables above carry a solvation error that does **not** cancel between a
localized oxyanion (ascorbate monoanion) and a neutral catechol. The panel's own data measures
that error, because one cross-reaction in it has a known experimental value.

**The calibration.** From the wB97M-V/def2-TZVPPD column above, catechol 71.6 and ascorbate 58.2:

| | kcal/mol |
|---|---|
| computed, AscH⁻ + CatH• → Asc•⁻ + CatH₂ (58.2 − 71.6) | **−13.40** |
| experimental, −23.06 × (1.062 − 0.696) V | **−8.44** |
| **calibration residual on raw CPCM** | **−4.96** |

**Applied to the reaction that matters.** BDFE(leukoaminochrome) = 71.6 − 12.7 = 58.9:

| AscH⁻ + lac_sq → Asc•⁻ + leukoaminochrome | kcal/mol | reading |
|---|---|---|
| raw CPCM (58.2 − 58.9) | **−0.7** | thermoneutral, marginally favourable |
| anchored (raw − residual) | **+4.3** | **uphill** |

**The sign of the conclusion flips.** Ascorbate appearing able to reduce the leukoaminochrome
semiquinone by HAT is an artifact of bare CPCM under-solvating the ascorbate oxyanion.

**Why the disputed reference constant does not matter here.** Warren/Tronic/Mayer 2010 used
C_G(H₂O) = 57.6 kcal/mol; the 2022 revision to a 1 M standard state gives 52.8, a shift of 4.8.
Every absolute BDFE moves by exactly that, and every *difference* is unchanged, because C_G
appears on both sides of BDFE_A − BDFE_B:

| anchor convention | BDFE catechol | BDFE AscH⁻ | BDFE lac | ΔG |
|---|---|---|---|---|
| Mayer 2010 (C_G = 57.6) | 82.1 | 73.6 | 69.4 | **+4.2** |
| Mayer 2022, 1 M (C_G = 52.8) | 77.3 | 68.8 | 64.6 | **+4.2** |

Identical. And the residual route above (+4.3) never uses C_G at all, so two independent
derivations agree to 0.1 kcal/mol. The 4.8 kcal/mol literature dispute is real but irrelevant to
every driving force in this panel; it matters only if an absolute BDFE is quoted.

**Provenance, stated explicitly.** Panel data: 71.6, 58.2, 12.7 (wB97M-V/def2-TZVPPD, this
work). Literature, NOT verified in this session and not to be presented as ours: the potentials
1.062 V and 0.696 V, the pKa 5.0, and both values of C_G. The *structure* of the argument - that
C_G cancels, and that a measured residual on a known reaction can be transferred to a chemically
matched one - is independent of whether those literature numbers are exactly right. The residual
itself (−4.96) depends only on the two potentials, not on C_G.
