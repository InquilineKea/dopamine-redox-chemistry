# 10. Donor screening campaign and the scavenger-selectivity criterion

*Plan, not results. No calculation in this document has been run. Structures are verified; every barrier, rate and ranking it refers to is prospective.*

---
Built 2026-12-21. Every structure here was parsed with RDKit and its
molecular formula checked against the named compound; nothing is shipped unverified.
BPDE was dropped because the SMILES I wrote did not reproduce C20H14O3.

## What is in the set

| file | rows | contents |
|---|---:|---|
| `donor_screen_set.csv` | 63 | H/e- donors across 11 structural classes, with donor site and rationale |
| `electrophile_set.csv` | 17 | exposome- and endogenously-derived electrophiles, with reactive site and chemistry |
| `nucleophile_target_set.csv` | 9 | DNA and protein nucleophile model fragments, with the adduct each forms |
| `reactivity_matrix_pairs.csv` | 103 | the mechanistically relevant electrophile x nucleophile cells |

Donor classes: catechol (11), monophenol (9), thiol (9), RSS (7), selenium (5), carbonyl-trap (5), nitroxide (4), indolic (4), hydroquinone (3), enediol (3), control (3).

## Cost, scaled from this repository's own measured runs

The cost model is fitted to three completed wB97M-V/def2-SVP single points in
`orca_run_ledger.csv` (12,756 / 49,015 / 88,610 XC points at 1.909 / 29.785 / 133.619 s
on one core), giving t ~ pts^2.17, with 4,252 XC points per atom. Hessian cost is
scaled from the two completed r2SCAN-3c frequency jobs (1539.5 s on 8 processes = 3.42
core-hours at 37 atoms).

| arm | work | cost |
|---|---|---:|
| A | r2SCAN-3c opt + Hessian, both redox states, 63 donors | 212 core-h |
| A | wB97M-V/def2-TZVPD single points on those geometries | 15 core-h |
| B | r2SCAN-3c reactant complex + saddle + product, 103 pairs | 701 core-h |
| | **total** | **928 core-h** |

That is 1.2 days of wall time on 32 cores. The campaign is not
compute-limited.

## What the campaign is actually testing

A scavenger only protects a target if it out-competes that target for the electrophile
at achievable concentrations. At 310 K a 10 uM drug competing against a 1 mM protein
cysteine needs a 100-fold rate advantage, which is 2.84 kcal/mol of barrier;
against 5 mM glutathione it needs 3.83 kcal/mol.

So the decisive window is roughly 2.8-4.3 kcal/mol. The method error measured in this
repository against DLPNO-CCSD(T) is 9.4 and 12.0 kcal/mol. The criterion sits two to four
times inside the current error bar, which is why the correlated-reference arm is
load-bearing rather than decorative: without it the screen cannot resolve the quantity
it exists to measure.

## Known limits

**The protein columns are intrinsic reactivity only, and that is not a marginal caveat.**
Whether a given residue actually gets adducted decomposes into three additive terms, and
quantum chemistry in continuum water supplies only the first:

| term | size | what computes it |
|---|---:|---|
| intrinsic barrier of the functional group | the computed quantity | QM (this campaign) |
| protonation state in situ (Cys pKa 5 -> 10 at pH 7.4) | 0 - 3.69 kcal/mol | Poisson-Boltzmann / constant-pH MD |
| accessibility and electrophile residence time (10x - 1000x local conc.) | 1.42 - 4.26 kcal/mol | MD |

For reference, free cysteine at pKa 8.3 is only 11% thiolate at pH 7.4, worth
1.35 kcal/mol on its own. The scavenger-selectivity decision window this
campaign exists to resolve is 2.84 - 3.83 kcal/mol. **Each of the two terms QM
cannot compute is the same size as, or larger than, the entire window.** A barrier for
methylglyoxal attacking a capped arginine in water is therefore one additive term out of
three, and not the dominant one; it does not predict which sites are adducted, and should
not be reported as if it did. The 5 protein rows in `nucleophile_target_set.csv` and the
75 matrix cells that use them are marked accordingly.

The cheapest way to make those columns interpretable is **not** more QM. Run pKa prediction
on the structures first (seconds per site); a site predicted near pKa 10 is unreactive
whatever its intrinsic barrier says, and can be deleted before any barrier is computed.
Accessibility needs MD, which in this project is the reserved and currently empty
`md_ensemble` layer, not an extension of the QM stack.

**Where the QM is sound.** Arm A compares small molecules against small molecules in bulk
water - candidate donor against glutathione against free cysteine. All three carry the same
solvation treatment, so the two terms above either vanish or cancel. That is the one place
in this campaign where quantum chemistry is both necessary and sufficient, and it is the
part that should carry the conclusions.

**Other limits.**

- Arm B saddles are carbonyl additions and Michael additions, not hydrogen atom transfer.
  The eight validated saddles in `HESSIAN_LEDGER.md` are clean because HAT is a stiff,
  localised coordinate (-854 to -1346 cm-1, 96-98% H participation). Arm B saddles will be
  softer, more solvent-coupled and far more likely to fail validation. The real cost of
  Arm B is its failure rate, not its core-hours.
- DNA rows are free bases, not nucleosides in duplex DNA. Closer to the computed model than
  the protein rows, but still without stacking, backbone or sequence context.
- Nitroxides act by radical trapping, not H donation; MNAH acts by hydride transfer. They
  are in the donor set as mechanism discriminators and should not be ranked on BDE.
- The method error measured in this repository against DLPNO-CCSD(T) is 9.4 and 12.0
  kcal/mol, which is 2.5x to 4.2x the decision window. Extending the correlated
  reference set from two anchors to six or eight across the structural classes is a
  precondition for the screen, not a refinement of it.


## Amendment: the existing correlated anchors are not clean

Written after reading `01_repo_full_audit.md`, which documents problems with the two
DLPNO-CCSD(T0) reference barriers this campaign was going to calibrate against. They are
recorded here because they change what the correlated arm has to do, not merely how much
of it to run.

The two anchors are catechol (`5.47` r2SCAN-3c vs `14.88` DLPNO, TightPNO, `+9.41`) and
phenol stacked (`8.11` vs `20.143`, NormalPNO, `+12.03`). Three problems:

1. **Severe UHF spin contamination, and it does not cancel.** All six open-shell DLPNO runs
   sit at UHF `<S^2> = 1.238-1.580` against a pure-doublet `0.750`. Worse than the absolute
   value is the *difference across each barrier*: `0.114` between reactant and saddle for
   catechol, `0.235` for phenol. A contamination error that differed by nothing would cancel
   in the subtraction; one that moves by `0.1-0.2` does not. No ROHF check exists.
2. **The two anchors use different PNO settings.** Catechol is TightPNO, phenol stacked is
   NormalPNO. They are not a matched pair and should not be averaged or quoted as a single
   method error.
3. **`T1 = 0.02320` in `sq_dlpno.out`, above the 0.02 single-reference threshold.** The
   species flagged is exactly the one where multireference character would be expected.

On top of that, the DFT side of the comparison is not a single well-defined number.
At the symmetric catechol saddle `r2SCAN-3c` delocalises the spin (`0.5054 : 0.5059`) while
`wB97M-V` breaks symmetry (`0.9962 : 0.0072`), and that difference alone flips the CPCM
solvation contribution by `7.7 kcal/mol` (`+2.6` vs `-5.1`). Phenol has two stable
`wB97M-V` SCF solutions `3.734 kcal/mol` apart.

**What this means for the campaign.** The selectivity criterion needs roughly
2.8-3.8 kcal/mol of resolution. The SCF-solution ambiguity on phenol alone is
`3.734` kcal/mol, which consumes the entire window before any method error is counted. So
the correlated arm is not a matter of adding more DLPNO points to a sound baseline - the
baseline itself has to be rebuilt:

- match PNO settings across every reference pair, and state which;
- add an ROHF or broken-symmetry-corrected reference and report `<S^2>` before and after;
- report `T1` and `D1` per run and treat anything above 0.02 as requiring a multireference
  check rather than a footnote;
- for every DFT comparison at a symmetric saddle, converge and report *both* SCF solutions,
  since a single reported number conceals a `3.7 kcal/mol` choice.

Until that is done, `+9.41` and `+12.03` should be described as the spread between two
method families with unresolved spin treatment, not as a calibrated method error. The
campaign can still run Arm A on relative BDEs within a consistent method, which is much
less exposed to this problem than absolute barriers are; what it cannot yet do is convert
those into absolute competition rates against glutathione.


## Second amendment: the first amendment overstated the problem

Correcting the section above, after reading `FINDINGS.md` and `requirements_status.md`
rather than the audit alone. The spin contamination is real and already documented
repository-wide; what the audit's "no ROHF check exists" line reflects is the state at
`4c14a15`, and it is now stale. Requirement 6 in `requirements_status.md` is marked **met**.

The catechol comparison, all at the same geometry:

| method | barrier (kcal/mol) | vs DLPNO-CCSD(T0) |
|---|---:|---:|
| r2SCAN-3c, self-consistent | 5.47 | -9.41 |
| wB97M-V, matched basis | 14.33 | -0.55 |
| **r2SCAN-3c on ROHF orbitals** | **14.15** | **-0.73** |
| DLPNO-CCSD(T0)/def2-TZVP, TightPNO | 14.88 | - |

Changing the orbitals at fixed functional and fixed geometry moves the barrier by
**8.68 kcal/mol**. The 9.41 figure is therefore a density-driven self-interaction error,
not a functional error, and `FINDINGS.md` already names density sensitivity as the
strongest explanation tested.

**This reverses the conclusion of the first amendment, and it is the most consequential
number for this campaign.** The selectivity criterion needs 2.84-3.83 kcal/mol of
resolution. A self-consistent semilocal barrier misses by 9.41 and cannot resolve it. The
same functional on ROHF orbitals misses by 0.73, and a matched-basis hybrid by 0.55 - both
comfortably inside the window, with roughly fourfold margin. The screen is not blocked on
an expensive correlated campaign. It is blocked on an orbital choice that costs nothing.

So the critical path is neither more DLPNO points nor a rebuilt baseline:

1. Settle the composite-terms question `REVIEW_BRIEF.md` raises about the ROHF evaluation -
   whether dispersion and gCP were applied consistently, since an earlier pass gave 13.39
   against 14.15. Until that is closed the 0.73 figure is not safe to build on.
2. Reproduce the density fix on a second independent system, ideally one of the sulfur or
   selenium donors rather than another phenol, to show it is not catechol-specific.
3. Only then screen, with the validated protocol, and keep correlated points for spot
   checks rather than calibration.

`FINDINGS.md` is right to be cautious that ROHF is a practical alternative density and not
the exact one, and that agreement does not cleanly separate functional error from density
error. That caution is about mechanism. It does not weaken the practical point: a protocol
that lands within 0.73 kcal/mol of the reference at semilocal cost is what makes this
campaign affordable, and establishing it is worth more than any other calculation listed
in this document.


## Third amendment: the critical path in the second amendment was already walked

Both steps the second amendment called the critical path were done before it was written.

1. The composite-terms question is closed, in `requirements_status.md` dated 2026-12-17.
   `13.39` was the iteration-1 SCF energy of `*_dc3c`, i.e. bare r2SCAN; the self-consistent
   rows came from `FINAL SINGLE POINT ENERGY`, which carries D4 and gCP. Those are
   geometry-dependent and do not cancel between reactant and saddle - `dD4 +0.205`,
   `dgCP +0.556`, `+0.761` together, and `13.39 + 0.761 = 14.15`. The `0.73` figure is sound.
2. The density fix is reproduced across two donor classes, not one. `panel_summary.md` and
   `requirements_status.md` carry `@ROHF` for `catechol` (+8.7), `catechol_coplanar` (+8.7),
   `ascorbate__daz` (+10.0) and `ascorbate__sqa` (+7.4 kcal/mol) - a catechol and an enediol,
   consistent in sign and magnitude.

What is actually open, in cost order:

- **Cheap.** `catechol_stacked` and `phenol_stacked` have no `@ROHF` row. Two single points
  on existing geometries; takes the protocol to six variants across two classes.
- **Not cheap.** No sulfur or selenium saddle exists in this repository. `record/validation/`
  holds exactly the eight phenol/catechol/ascorbate files; the sulfur material is scans and
  landscapes, one of them named `sulfur_paths_not_saddles.png`, and
  `cys-saddle-continuation-evidence.json` is a continuation rather than a validated saddle.
  A third donor class therefore needs a transition-state search first, which is the expensive
  and failure-prone step, not a cheap confirmation.

Noted for whoever reads this next: three successive amendments in this document each
corrected the one before it, and in each case the correction came from reading further into
this repository rather than from any new calculation. The repository was ahead of the
analysis every time. Check `requirements_status.md` and `panel_summary.md` before concluding
that something has not been done.


## Fourth amendment: the density fix does not transfer to phenol stacked

Computed, not inferred. Details and provenance in
[`phenol-stacked-rohf-density-check.json`](phenol-stacked-rohf-density-check.json).

`raw_benchmark/phenol_pair/{re,ts}.xyz` is the `phenol_stacked` variant - its H-transfer
descriptors match `validation/phenol_stacked.txt` to seven significant figures. Repeating
the density swap there, in PySCF at def2-SVP where neither D4 nor gCP applies:

| variant | self-consistent | on ROHF orbitals | lift | residual vs DLPNO |
|---|---:|---:|---:|---:|
| catechol (their numbers) | 4.02 | 13.57 | +9.55 | -0.73 at 3c |
| phenol_stacked (computed here) | 6.91 | 13.29 | **+6.38** | **about -5.4, estimated** |

Setup check: self-consistent def2-SVP 6.907 plus catechol's basis offset of +1.45 gives
8.36 against the published r2SCAN-3c 8.11, within 0.25 kcal/mol. `<S^2>` came out 0.774
and 0.771, near-clean doublets, so the self-consistent solution is the delocalised one,
matching catechol at 0.7577. The mechanism is the same; the magnitude is not.

**The density effect is real and confirmed on a second variant, and it is not a method.**
The lift differs by 3.17 kcal/mol between the two systems, and it closes about 92 percent
of catechol's gap against about 55 percent of phenol's. Of the four variants carrying an
`@ROHF` row, only catechol has a correlated reference at all - both ascorbate rows have
none - so the 0.73 agreement rests on one system, and the second system with a benchmark
is not rescued.

This matters directly for the campaign. A residual near 5 kcal/mol sits outside the
2.84-3.83 kcal/mol selectivity window. On this evidence the screen is **not** unlocked by
the density fix, and the second amendment's claim that it is should be read as holding for
catechol only.

**Triple-zeta check, computed.** The first of those assumptions is now removed. At
def2-TZVPP (619 basis functions against 265) the ROHF-orbital barrier is **14.216**
kcal/mol, only `+0.93` above the def2-SVP value, so the residual is not a basis-set
artifact. With D4+gCP it is **14.977** against the DLPNO reference of 20.143, a residual of
**-5.17 kcal/mol**. The earlier estimate of -5.40 agreed within 0.23.

The only borrow left is phenol's own D4+gCP contribution, taken as catechol's `+0.761`,
and the conclusion does not depend on it: at 0.0 the residual is -5.93, at 2.0 it is -3.93.
The selectivity window is 2.84-3.83 kcal/mol, so the residual sits 1.3x to 1.8x outside it
across that whole range. The density fix closes about **57 percent** of phenol's 12.03
kcal/mol gap against about **92 percent** of catechol's 9.41.

What still stands between this and the ORCA ledger: PySCF with DF-J and a PySCF grid, gas
phase, no CPCM. Given that symmetry breaking is worth a 7.7 kcal/mol CPCM swing on
catechol, a solvated check is the next thing that could move this number, in either
direction.


## Fifth amendment: the hybrid was the candidate all along

Four amendments chased a density correction. The method this campaign would actually screen
with was in `FINDINGS.md` from the start and did not get examined.

| method, catechol | barrier | vs DLPNO 14.88 |
|---|---:|---:|
| wB97M-V/def2-TZVP | 14.33 | **-0.55** |
| wB97M-V/def2-SVP | 14.49 | **-0.39** |
| r2SCAN-3c@ROHF | 14.15 | -0.73 |
| r2SCAN-3c, self-consistent | 5.47 | -9.41 |

The hybrid is inside the 2.84-3.83 kcal/mol decision window with roughly sevenfold margin,
and the `0.16 kcal/mol` spread between its two basis sets says it is basis-insensitive here,
so def2-SVP is a usable proxy. Priced from this repository's own measured timings,
`wB97M-V/def2-TZVPD` single points over 63 donors in both redox states come to about **15
core-hours** - a rounding error against Arm A's 212.

The hybrid also has the same weakness the density route turned out to have: **it rests on
catechol alone**. `phenol_stacked` has a correlated reference at 20.143 and its hybrid
barrier has never been computed against it. That one calculation is binary. Inside about
1 kcal/mol on both benchmarked systems and the screen runs on the hybrid, cheaply, and the
whole density investigation in the amendments above becomes a mechanistic footnote rather
than a critical path. A miss comparable to the density route's -5.17 and neither cheap
method is screen-grade, in which case the cost model in this document is wrong and the
campaign needs repricing around a correlated or double-hybrid tier.

Two self-consistent single points on geometries already deposited. It should have been the
first thing asked today, before any density work.


## Sixth amendment: the hybrid misses too, and that implicates the reference

Computed. Record in [`phenol-stacked-hybrid-check.json`](phenol-stacked-hybrid-check.json).

| variant | wB97M-V | r2SCAN@ROHF | agree within | DLPNO | both methods vs reference |
|---|---:|---:|---:|---:|---:|
| catechol | 14.49 | 14.15 | 0.34 | 14.88 | **-0.56** |
| phenol_stacked | **15.65** | 14.98 | 0.67 | 20.14 | **-4.83** |

The binary test came back negative: the hybrid misses phenol by **-4.49**, barely better than
the density route's -5.17. Neither cheap method is screen-grade on the evidence of two systems.

But look at the shape of it rather than the size. A range-separated hybrid with nonlocal
correlation and a semilocal functional evaluated on ROHF orbitals are about as
differently-constructed as two DFT routes get. On catechol they agree within 0.34 **and**
agree with the reference. On phenol they agree within 0.67 **and the reference does not**.
Two independent methods converging while the benchmark sits 4.8 away is more easily read as
one bad benchmark than as two correlated failures - and the phenol reference carries the
worst defects in the set: `NormalPNO` as a fallback after `TightPNO` failed twice in the
open-shell amplitude code, the largest UHF `<S^2>` at 1.580/1.345, and the largest
non-cancelling shift across the barrier at 0.235.

That is a hypothesis, not a finding. It competes with the reading that `phenol_stacked` is a
pi-stacked pair with genuine multireference character that both single-reference routes
miss, which the `T1 = 0.0232` flag on the related monomer would support. A third reading is
that something in the PySCF setup is wrong; the r2SCAN pipeline cross-checked to 0.25
kcal/mol against the published self-consistent value, but **the hybrid has no internal
control at all**, because no catechol geometry is deposited anywhere in this repository to
reproduce 14.49 against.

**One calculation separates them.** A `TightPNO` or ROHF-reference `DLPNO-CCSD(T)` rerun on
the phenol pair. If 20.143 falls toward 15.5 the reference was the problem and both cheap
methods are fine. If it holds, both genuinely fail and the campaign needs repricing around a
correlated or double-hybrid tier.

It is already listed as remaining P0 work in `FOLLOW_UP_PLAN.md`, and this document spent
five amendments arguing it was unnecessary. The day's calculations have made it the
critical path.
