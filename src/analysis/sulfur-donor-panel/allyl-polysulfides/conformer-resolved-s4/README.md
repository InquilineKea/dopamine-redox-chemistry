# The S4 contrast, with the conformer actually handled

**This directory retracts the sign of Result 1.** The published diallyl S4 +
methylthiolate contrast, and the double hybrid in `../revdsd-double-hybrid/`
that appeared to confirm it, both rest on a conformer that is not the minimum.
Fixing that moves the number by 3.3 kcal/mol and changes its sign.

## What was wrong

The archived panel sampled four ETKDG seeds per species. A 400-seed search at
the same level (GFN2-xTB/ALPB water, this time seeding each search with the
archived geometry so it is ranked on identical footing) finds:

| species | distinct conformers | archived rank | archived above minimum |
|---|---:|---:|---:|
| AA_Me1 | 16 | **6** | **+1.39 kcal/mol** |
| AA_Me2 | 30 | 3 | +0.01 |
| AA_tail3 | 33 | 10 | +0.03 |
| AA_tail4 | 69 | 4 | +0.17 |

Three of four were effectively at their minima. `AA_Me1` was not, and it is one
of the two species on the left-hand side of the contrast. The error is one
dihedral: the C=C-C-S torsion sits at **-131.6 deg** in the archived structure
and **+69.7 deg** in the true minimum. The archived search missed the gauche
conformer, which is the arrangement an allyl sulfide is expected to prefer -
from there the sulfur lone pair can hyperconjugate into the alkene.

ETKDG saturated well before 400 seeds (15 to 69 distinct structures survived
pruning), which suggests repeated sampling of the same basins, not proof of a global minimum.

## Why xTB could not be used to pick the conformer

Moving `AA_Me1` to gauche lowers it by 1.39 kcal/mol at GFN2-xTB but **3.22 at
revDSD-PBEP86-D4/2021** - the correlated method rewards the gauche arrangement
more than tight binding does, consistent with a hyperconjugative origin.

In the **earlier, narrower scout**, the two methods already disagreed about which `AA_tail3` conformer wins. The expanded band below supersedes the scout's rank-six and 1.55 kcal/mol figures (full-band winner: xTB rank 10; xTB-pick penalty: 1.65 kcal/mol).
 xTB's top five are a near-degenerate family (spread 0.01 kcal/mol); at
revDSD every one of them sits about **1.55 kcal/mol above** the structure xTB
ranked **sixth**. A whole conformer family is mis-ranked. So choosing on xTB
energies and scoring at revDSD is not a valid protocol here, and the first
attempt at this (-2.41 kcal/mol, in `../revdsd_s4_newgeom` terms) is reported
below only to show why it was discarded.

## Result

Every conformer within **2.0 kcal/mol** of the xTB minimum, per species - 15,
21, 30 and 46 structures, **112 single points** - re-scored at
revDSD-PBEP86-D4/2021 / def2-TZVPPD / CPCM(Water), conformer then chosen and
Boltzmann-weighted on the **correlated** energies at 310.15 K:

| protocol | contrast, kcal/mol |
|---|---:|
| published: five DFT methods, 4-seed xTB geometry | +1.07 to +2.31 |
| revDSD on that same archived geometry | +2.21 |
| revDSD on xTB's 400-seed pick *(invalid, see above)* | −2.41 |
| GFN2-xTB, 400 seeds, its own minimum | −3.77 |
| revDSD over the six lowest xTB conformers *(superseded, too narrow)* | −0.85 min / −1.12 ensemble |
| **revDSD, conformer chosen at revDSD** | **−1.08** |
| **revDSD, ensemble free energy over the band** | **−0.56** |

An earlier version of this directory used only the six lowest xTB conformers
and reported −0.85 / −1.12. That window was too narrow: for `AA_tail3` the
winner sat at rank 6, its very edge. Widening to 2.0 kcal/mol moved the
ensemble by 0.56 kcal/mol, so the six-conformer figure was not converged. Where
revDSD's winner now sits inside the widened window:

| species | conformers in band | xTB rank of revDSD's best | xTB's own pick is off by |
|---|---:|---:|---:|
| `AA_Me1` | 15 | 1 | +0.00 |
| `AA_Me2` | 21 | 3 | +0.01 |
| `AA_tail3` | 30 | **10** | **+1.65** |
| `AA_tail4` | 46 | **17** | +0.32 |

Both winners now sit well inside the window rather than at its edge, which is
the convergence test the six-conformer band failed.

## What to conclude

**The S4 contrast is not resolved at this level of theory.** Handled properly
it sits within about one kcal/mol of zero, and the entire 2.8 kcal/mol swing
from +2.21 to −0.56 came from conformer selection, not from the method. The
claim that DFT reverses xTB's sign at S4 was an artifact of one torsion in one
species.

Both converged figures are smaller in magnitude than revDSD's own accuracy for
relative conformer energies, so the right statement is that **the contrast is
sign-ambiguous**, not that it is negative. Across methods the spread -
+1.07 to +2.31 for the hybrids, about zero for revDSD on proper sampling,
−3.77 for xTB - exceeds the quantity being measured.

What survives is the **trend**: the contrast becomes less negative as the chain
grows from S2 to S4, in every method tried. The *sign at S4* should not be
quoted in either direction.

## Limits of this directory

- The band is every conformer within 2.0 kcal/mol at **xTB**, so the window is
  drawn on the cheap method. revDSD's winner now sits inside it for all four
  species, but 23 of `AA_tail4`'s 69 conformers fall outside and were never
  scored; one of them could re-enter once correlated energies are applied. At
  2.0 kcal/mol each excluded structure would carry at most about 4% Boltzmann
  weight at 310 K, so the **minimum** is the safer of the two numbers and the
  **ensemble** retains some residual uncertainty. The sign is not safe either
  way; the point of this directory is that it never was.
- Every number is a single point on a GFN2-xTB geometry. Nothing here is
  optimized at DFT, and no Hessian or free-energy correction is applied.
- The duplicate filter is a translation-only heavy-atom RMSD at 0.25 A, used
  to drop near-identical structures. It is not a Kabsch fit and no geometric
  claim rests on it.
- Not a barrier, not a rate, and not a claim about protection in a cell.

Reproduce: `conf_search.py <outdir> 400`, then `run_band.sh`, then
`analyse_band.py`.

`conf_search.py` deletes nothing. Each xtb optimization keeps its own directory
under `<outdir>/scratch/<species>/<tag>/`, so a run stays inspectable
afterwards; clear that tree yourself when you are done with it. An earlier
version of this script used `tempfile.mkdtemp` plus `shutil.rmtree`, which
deleted a concurrently running job's in-flight temp file and killed it. The
numbers above are unaffected - the embedding seed is fixed and only scratch
handling changed.
