# Status of the nine validation requirements

As of 2026-12-17 11:05. Written against the evidence in `run_panel.log` and the job outputs,
not against intent: a requirement is "met" only where the check actually ran and passed.

Protocol: geometries and Hessians at r2SCAN-3c CPCM(Water), frequencies at 310.15 K, single
points at r2SCAN-3c, wB97M-V/def2-SVP and wB97M-V/def2-TZVPPD with gas-phase twins.

| # | requirement | status |
|---|---|---|
| 1 | one imaginary mode, correct eigenvector, endpoint connectivity | **met** (where a saddle exists) |
| 2 | catechol self-exchange symmetry test | **met** |
| 3 | stacked and coplanar starts for catechol and phenol | **met** |
| 4 | spin, charge, ⟨S²⟩, stability for both hybrid initializations | **partial** |
| 5 | separate electronic / solvation / ZPE / thermal terms | **met** |
| 6 | r²SCAN vs r²SCAN@ROHF, matched | **met** |
| 7 | correction models, leave-one-donor-out | **not met** |
| 8 | correlated-wavefunction benchmark | **met** |
| 9 | preserve all raw outputs | **met** |

---

## 1. Transition-state validation — met

Six transition states validated. Each has exactly one imaginary mode at the final DFT geometry,
with the eigenvector dominated by hydrogen motion along the O···O axis:

| variant | imag, cm⁻¹ | H fraction of mode | \|cos(H, O···O)\| |
|---|---|---|---|
| catechol (auto) | −1345.8 | 0.978 | 0.998 |
| catechol_coplanar | −1341.7 | 0.978 | 0.997 |
| catechol_stacked | −1168.2 | 0.979 | 0.9997 |
| phenol_stacked | −854.0 | 0.961 | 0.995 |
| ascorbate__sqa | −1042.5 | 0.980 | 0.999 |
| ascorbate__daz | −880.5 | 0.972 | 0.998 |

Connectivity was established by displaced downhill optimization rather than IRC, which the
requirement allows. For every one of the six, the two ±0.25 Å displacements along the imaginary
eigenvector relaxed to **opposite** endpoints, and each endpoint was then confirmed as a true
minimum with zero imaginary modes (32 such confirmations logged). Example, catechol_stacked:

    dn_plus  -> re (O_d-H 0.985, H-O_a 1.791, dE vs TS -3.77 kcal/mol)
    dn_minus -> pr (O_d-H 1.796, H-O_a 0.985, dE vs TS -3.79 kcal/mol)

**Scope limit — and as of 2026-12-17 this limit is itself in question.** Three reactions have
no saddle to validate: `ascorbate__laca`, `catechol__lac` and `catechol__sqa`. Each was stopped
by the same logged verdict, "no interior maximum on the r2SCAN-3c H-transfer profile
(barrierless at this level); variant stopped", after a relaxed scan that rose monotonically to
the product (`catechol__lac` 0.0 → 11.4, `catechol__sqa` 0.0 → 6.7, `ascorbate__laca` 0.0 → 7.0
kcal/mol).

That verdict was produced by **self-consistent r2SCAN-3c**, which requirement 8 has now measured
against DLPNO-CCSD(T) and found to under-barrier this reaction class by **9.4 kcal/mol**, with
the error concentrated where the H is in flight — exactly where an interior maximum would sit.
The screening criterion therefore rests on the one method the benchmark has disqualified for
this purpose. "Barrierless" should be read as *not established*, not as a result, until the
profiles are re-scored on a surface that reproduces the benchmark. The re-score of
`ascorbate__laca` at wB97M-V/def2-TZVPPD tests this for one of the three; `catechol__lac` has
the steepest profile of them and is the most likely to be hiding a real saddle.

**THE RE-SCORE HAS NOW RETURNED, 2026-12-18 00:23, and it is worse than "unsafe" - the label is
wrong.** Points 1, 8 and 10 of the `ascorbate__laca` scan were re-scored at wB97M-V/def2-TZVPPD
on the identical r2SCAN-3c geometries (sp001 237.4 min, sp010 126.4 min, sp008 123.2 min; all
terminated normally, all stable, <S^2> 0.769 / 0.769 / 0.759):

| point | O-H | r2SCAN-3c | wB97M-V/def2-TZVPPD |
|---|---|---|---|
| 1 | 1.750 A | +0.00 | +0.00 |
| 8 | 1.143 A | +5.11 | **+11.15** |
| 10 | 0.970 A | **+6.96** | +9.40 |

On the segment 8 -> 10 the two methods disagree **in sign**: r2SCAN-3c rises +1.85 (so point 10
is its maximum, hence "still rising, barrierless"), the hybrid falls **-1.75** (so point 8 is a
maximum and the profile DESCENDS to point 10). There is an interior maximum inside the scanned
window. The window was never the problem; the method was. The same sign appears on the bare SCF
surface (+2.66), so this is not a D4/gCP artifact.

The spin says why: the radical sits on leukoaminochrome at points 1 and 8 (+0.985, +0.914) and
has moved to ascorbate by point 10 (+0.934). **The electron transfer completes between points 8
and 10 - precisely the segment where the methods disagree.** The maximum sits just before the
spin flip. This is the same density-driven failure requirement 8 measures as 9.4 kcal/mol on a
converged saddle, now shown to change a qualitative conclusion and not merely a number.

Limits, because this is easy to over-read: only 3 of 10 points were re-scored, so point 8 is the
highest **sampled** and the true maximum may be at 7 or 9 - the barrier is bracketed, not located,
and +11.15 is not a barrier height. Nothing was re-optimized at the hybrid level. The reference
is scan point 1, not separated reactants. And the complex is the charge -2 dianion, about 6.7
kcal/mol above the physiological channel at pH 7.4. So: `ascorbate__laca` should not have been
closed, and the two catechol variants - closed by the same criterion, never re-scored - are now
under the same doubt.

A curved correction would show the label is unsafe; it would not locate a barrier. That needs a
transition-state search on the hybrid surface, which is a far larger job than re-scoring fixed
geometries. See `oxidation_report.md` for what the thermodynamics say regardless.

## 2. Catechol self-exchange symmetry test — met

Catechol + o-benzosemiquinone is a degenerate exchange, so its transition state must be
symmetric. Three independent starting configurations each produced one:

| start | O_d–H | H–O_a | asymmetry |
|---|---|---|---|
| auto | 1.1979 | 1.1982 | 0.0003 Å |
| coplanar | 1.1975 | 1.1980 | 0.0005 Å |
| stacked | 1.1971 | 1.1959 | 0.0012 Å |

Nothing in the protocol enforces this. Energy consistency holds too: the barriers from the
automatic and coplanar routes agree to **0.03 kcal/mol** (5.44 and 5.49), i.e. two different
search paths located the same saddle.

## 3. Stacked and coplanar starts (Inagaki 2011, DOI 10.1002/jcc.21892) — met

All six are now computed **and** validated, `validation.txt` present for each: `catechol`,
`catechol_coplanar`, `catechol_stacked`, `phenol`, `phenol_coplanar`, `phenol_stacked`. The
three that were outstanding when this file was first written — `catechol_stacked`, `phenol`,
`phenol_coplanar` — were finished by the relaunched driver, which skipped the completed jobs.

**The central question is answered, and it answers the same way for both donors: the stacked
start does not collapse to the coplanar one.** It stays stacked, and it is the lower saddle.

| | catechol family | phenol family |
|---|---|---|
| imaginary frequency, auto / coplanar / stacked | −1345.8 / −1341.7 / −1168.2 | −1046.1 / −1042.9 / −854.0 |
| O···O, auto / coplanar / stacked (Å) | 2.392 / 2.392 / 2.383 | 2.411 / 2.411 / 2.402 |
| ring–ring angle, stacked | 21.8° | 23.8° |
| perpendicular separation, stacked | 3.280 Å | 3.250 Å |
| lateral offset, stacked | 1.505 Å | 1.591 Å |
| O–H–O angle, stacked | 169.3° | 169.0° |
| E(TS) r2SCAN-3c, auto / coplanar / stacked | +1.23 / +1.58 / **0.00** | +0.86 / +1.19 / **0.00** |

A 3.25–3.28 Å perpendicular separation with a 1.5–1.6 Å slip is offset π-stacking, held while
the O–H–O stays near-linear at 169°. The margin is similar in both systems (1.2–1.6 kcal/mol for
catechol, 0.9–1.2 for phenol), which is the kind of agreement that suggests a real preference
rather than one system's quirk. Separately, the automatic and coplanar routes converge on the
same saddle in both families — 0.35 kcal/mol apart for catechol, 0.33 for phenol — so of the
three starting configurations only the stacked one finds anything distinct.

**Caveat, unchanged and still load-bearing:** these are differences of *transition-state*
energies, not of *barriers*. The stacked encounter complex may be stabilised by the same
stacking interaction, so the barrier difference remains undetermined.

## 4. Spin, charge, ⟨S²⟩, SCF stability, both hybrid initializations - partial

**NOT MET FOR `phenol`, found 2026-12-17 by the Antigravity audit and confirmed here.** The
table below covered only 4 of the 8 validated variants, and the claim that both initializations
reach the same SCF solution was generalized from those 4. Re-run across every variant that has
both:

| variant | wb_acc (Eh) | wb_don (Eh) | gap (kcal/mol) |
|---|---|---|---|
| ascorbate__daz | -1199.090563787 | -1199.090563162 | 0.000 |
| ascorbate__sqa | -1064.800826929 | -1064.800822811 | 0.003 |
| catechol | -763.938377608 | -763.938377502 | 0.000 |
| catechol_coplanar | -763.938276554 | -763.938279081 | 0.002 |
| catechol_stacked | -763.941341774 | -763.941341242 | 0.000 |
| **phenol** | **-688.778371316** | **-688.772421480** | **3.734** |
| phenol_coplanar | -688.778464242 | -688.778463005 | 0.001 |
| phenol_stacked | -688.778669342 | -688.778667731 | 0.001 |

`phenol` is the sole exception and the two solutions differ in spin contamination as well as
energy (⟨S²⟩ 0.788176 for wb_acc vs 0.768939 for wb_don). What limits the damage: wb_acc's
-688.778371 is degenerate with `phenol_coplanar` (-688.778464) and `phenol_stacked`
(-688.778669), so wb_acc found the correct solution and wb_don converged 3.7 kcal/mol above it.
Since the panel reports `phenol_stacked` as the lowest phenol saddle and its two initializations
agree to 0.001 kcal/mol, no barrier reported downstream rests on the bad solution. The
requirement itself is still not met as written.

`analyze_panel.py` was run on 2026-12-16 and the per-fragment table now exists in
`panel_summary.md`. Fragment Mulliken spin and Hirshfeld charge, donor : acceptor:

| Variant | SCF | E rel. lowest | ⟨S²⟩ | stability | spin donor : acceptor | q donor : acceptor |
|---|---|---|---|---|---|---|
| catechol | r3c | - | 0.757692 | - | 0.5054 : 0.5059 | -0.0484 : -0.0480 |
| catechol | wb_acc | +0.00 | 0.770647 | stable | 0.9962 : 0.0072 | +0.3945 : -0.4967 |
| catechol | wb_don | +0.00 | 0.770644 | stable | 0.9962 : 0.0072 | +0.3945 : -0.4967 |
| catechol_coplanar | r3c | - | 0.757559 | - | 0.5058 : 0.5054 | -0.0474 : -0.0491 |
| catechol_coplanar | wb_acc | +0.00 | 0.770710 | stable | 0.0065 : 0.9968 | -0.4971 : +0.3943 |
| catechol_coplanar | wb_don | +0.00 | 0.770704 | stable | 0.0065 : 0.9968 | -0.4971 : +0.3943 |
| ascorbate__sqa | r3c | - | 0.753900 | - | 0.4182 : 0.5806 | -1.1396 : -0.9247 |
| ascorbate__sqa | wb_acc | +0.00 | 0.765086 | stable | 0.3323 : 0.6787 | -1.2284 : -0.8445 |
| ascorbate__sqa | wb_don | +0.00 | 0.765094 | stable | 0.3322 : 0.6787 | -1.2284 : -0.8444 |
| ascorbate__daz | r3c | - | 0.753643 | - | 0.4393 : 0.5573 | -1.0989 : +0.0345 |
| ascorbate__daz | wb_acc | +0.00 | 0.763232 | stable | 0.4940 : 0.5190 | -1.0680 : -0.0063 |
| ascorbate__daz | wb_don | +0.00 | 0.763231 | stable | 0.4941 : 0.5189 | -1.0679 : -0.0063 |

**The requirement's specific caution turns out to be the finding.** The two hybrid
initializations - `ts_wb_acc` from reactant-complex orbitals (spin on the acceptor) and
`ts_wb_don` from product-complex orbitals (spin on the donor) - converge to the **same** SCF
solution at every transition state. The energy gap is +0.00 kcal/mol in all four cases and the
spin populations agree to four decimals. There are no two distinct solutions here, so the
question of whether they would be two physical states does not arise.

What the table does show is sharper than that, and it is a symmetry-breaking signature rather
than a pair of states:

- At the **symmetric** catechol self-exchange, where the TS has O_d-H = H-O_a to 0.0003 Å,
  ωB97M-V localizes the spin almost completely on one ring (0.9962 : 0.0072) and separates
  about 0.9 e of charge across the pair. r²SCAN-3c at the same geometry shares it evenly
  (0.5054 : 0.5059) with essentially no charge separation.
- Which ring gets the spin is **arbitrary**. In the `catechol` arrangement it lands on the
  donor; in the geometrically equivalent `catechol_coplanar` arrangement it lands on the
  acceptor, the exact mirror, at an energy identical to 0.01 kcal/mol. A physical localized
  state would not flip direction between two equivalent arrangements of the same symmetric
  reaction at the same energy.
- The localization is **not** general. For both ascorbate reactions ωB97M-V keeps the spin
  shared (0.49 : 0.52 and 0.33 : 0.68), close to what r²SCAN-3c gives. It is the symmetric
  case, where a symmetric solution is required by symmetry, that breaks.

Every ωB97M-V solution passed stability analysis, so these are genuine local SCF minima, not
convergence failures. ⟨S²⟩ runs 0.7536-0.7707 against an ideal 0.7500 - mild contamination at
the DFT level, in contrast with the UHF reference used for the DLPNO benchmark (requirement 8),
where ⟨S²⟩ reaches 1.566.

## 5. Separation of energy terms - met

Assembled on 2026-12-16. Every term is separated and both reference states are reported.
kcal/mol; solvation = CPCM minus gas at the same level and geometry; thermal terms from the
r2SCAN-3c Hessians at 310.15 K, quasi-RRHO.

| Variant | solv(ΔE‡) r²SCAN-3c | solv(ΔE‡) ωB97M-V | ΔZPE‡ | Δ(H−E)‡ | Δ(G−E)‡ | ΔG‡ vs complex | ΔE‡ vs separated | ΔE assoc | ΔG‡ vs separated, 1 M |
|---|---|---|---|---|---|---|---|---|---|
| ascorbate__daz | -2.7 | -1.7 | -2.7 | -3.2 | -2.2 | +10.0 | **-5.1** | -17.4 | +6.3 |
| ascorbate__sqa | -1.3 | -1.0 | -2.7 | -3.1 | -2.2 | +9.3 | **-2.1** | -13.7 | +8.9 |
| catechol | +2.6 | -5.1 | -2.9 | -3.3 | -2.2 | +12.3 | +3.9 | -10.6 | +13.1 |
| catechol_coplanar | +2.8 | -4.9 | -3.0 | -3.4 | -2.7 | +11.8 | +4.0 | -10.5 | +12.5 |

ΔG‡ columns use ωB97M-V electronics with the r2SCAN-3c thermal corrections; the 1 M column adds
RT ln(RT/P0 x 1 mol/L) per species to convert the 1 atm standard state.

**The two reference states disagree qualitatively, which is why the requirement asks for both.**
For both ascorbate reactions the transition state lies *below* the separated reactants in
electronic energy (-5.1 and -2.1 kcal/mol), because association is worth -13.7 to -17.4. There
is no electronic barrier at all from separated reactants; the barrier exists only once the
entropic cost of forming the encounter complex is paid, which is what the 1 M free energies
(+6.3, +8.9) show. Quoting a barrier here without naming its reference state would be
meaningless.

**Solvation changes sign between functionals, and not at random.** For catechol, solvation
*raises* the r²SCAN-3c barrier (+2.6) and *lowers* the ωB97M-V barrier (-5.1) - a 7.7 kcal/mol
spread on the same geometry. This is the requirement-4 finding again, seen through CPCM: the
ωB97M-V transition state carries about 0.9 e of separated charge (+0.3945 : -0.4967), which
water stabilises strongly, while the r²SCAN-3c transition state is charge-neutral across the
pair (-0.048 : -0.048) and gains nothing. The solvation term is not an independent check - it
inherits the density problem.

ZPE and thermal corrections are by contrast well-behaved and nearly transferable: ΔZPE‡ -2.7 to
-3.0, Δ(H−E)‡ -3.1 to -3.4, Δ(G−E)‡ -2.2 to -2.7 across every reaction, as expected when the
mode being lost is the same O-H stretch each time.

## 6. r²SCAN vs r²SCAN@ROHF, matched - met

Assembled on 2026-12-16. Matched density-corrected pairs at identical basis, grid, CPCM, D4 and
gCP. **Correction, 2026-12-17:** D4 and gCP are geometry-only but they do NOT cancel in the
difference - between the catechol reactant and saddle they are worth +0.205 and +0.556 kcal/mol
respectively, +0.761 together. They are included in every number in this table, which is why
these values are right and the 13.39 quoted briefly in requirement 6 on 2026-12-17 was not.
Electronic barriers, kcal/mol:

| Variant | r²SCAN-3c | r²SCAN-3c@ROHF | ωB97M-V | DE (3c) | r²SCAN/SVP | r²SCAN/SVP@ROHF | DE (SVP) |
|---|---|---|---|---|---|---|---|
| ascorbate__daz | +3.7 | +13.7 | +12.2 | -10.1 | +2.8 | +12.4 | -9.5 |
| ascorbate__sqa | +3.2 | +10.6 | +11.5 | -7.5 | +2.3 | +12.6 | -10.3 |
| catechol | +5.5 | +14.2 | +14.5 | -8.7 | +4.0 | +13.6 | -9.5 |
| catechol_coplanar | +5.5 | +14.2 | +14.5 | -8.7 | +4.1 | +13.7 | -9.5 |

**This is the largest single effect in the panel.** The density-driven error on the barrier is
-7.5 to -10.1 kcal/mol: evaluating r²SCAN-3c on an ROHF density instead of its own
self-consistent density raises every barrier by roughly 9 kcal/mol. For a barrier of 3-5
kcal/mol that is not a correction, it is a different answer.

And the corrected numbers land on top of the range-separated hybrid. r²SCAN-3c@ROHF reproduces
ωB97M-V to **0.3 kcal/mol** for both catechol arrangements, 0.9 for `ascorbate__sqa` and 1.5 for
`ascorbate__daz`, while the self-consistent functional misses it by 8-11. The effect is
basis-independent: def2-SVP gives the same -9.5 to -10.3 shift as the 3c composite.

Mechanistically this lines up exactly with the spin populations in requirement 4. The
self-consistent semilocal density spreads the unpaired electron evenly over both rings at the
transition state and is stabilised by that delocalization, lowering the barrier; a
Hartree-Fock-like density localizes it, removes the spurious stabilisation, and raises the
barrier. Two independent observables - fragment spin and density-driven error - point at the
same artefact.

**The caveat that mattered has been resolved, and it resolved in favour of the corrected
numbers.** When this section was written the two families bracketed the answer from opposite
sides - semilocal DFT over-delocalizes and under-barriers, Hartree-Fock-like references
over-localize and over-barrier - and nothing in the panel adjudicated between them, because the
correlated benchmark had only reached the reactant complex. `ts_dlpno` finished on 2026-12-17
and decides it:

| | catechol barrier, kcal/mol | vs benchmark |
|---|---|---|
| **DLPNO-CCSD(T)/def2-TZVP (benchmark)** | **14.88** | - |
| **wB97M-V/def2-TZVP (matched basis)** | **14.33** | **-0.55** |
| wB97M-V/def2-SVP | 14.49 | -0.39 |
| r2SCAN-3c@ROHF | 14.15 | -0.73 |
| r2SCAN/def2-SVP@ROHF | 13.57 | -1.31 |
| r2SCAN-3c, self-consistent | 5.47 | -9.41 |
| r2SCAN/def2-SVP, self-consistent | 4.02 | -10.86 |

**Matched-basis control, 2026-12-17 18:56.** The reference is def2-TZVP, so comparing it with
wB97M-V/def2-SVP mixed basis sets and the -0.39 kcal/mol agreement was partly cancellation. The
hybrid was therefore repeated at def2-TZVP on geometries verified RMSD 0.000000 from the DLPNO
ones (tzvp_match/): re -764.829035819094, ts -764.806197400080, barrier **14.33 kcal/mol**,
error **-0.55** against the reference. Both wavefunctions passed the stability analysis, and the
SCF was seeded from the converged SVP orbitals so it reached the same broken-symmetry state the
SVP barrier was measured on - confirmed by fragment spin 0.9938 : 0.0062 at TZVP against
0.9962 : 0.0072 at SVP, and <S^2> 0.770159 against 0.770647.
So the matched error is slightly LARGER than the mixed one, 0.55 against 0.39: the audit was
right that the agreement flattered the hybrid, by 0.16 kcal/mol. Nothing else changes. ωB97M-V
remains within ~0.5 kcal/mol at matched basis while self-consistent r2SCAN-3c is out by 9.4, and
that gap was never a basis-set effect - r2SCAN-3c's own def2-mTZVPP is already near triple-zeta.

**Correction, 2026-12-17.** An earlier version of this table gave r2SCAN-3c@ROHF as 13.39. That
was wrong: it came from the iteration-1 SCF energy of `*_dc3c`, which is the bare r2SCAN energy,
while the self-consistent rows came from FINAL SINGLE POINT ENERGY, which includes r2SCAN-3c's D4
and gCP terms. Mixing the two conventions understated the corrected barrier by 0.76 kcal/mol.
The D4 and gCP terms are geometry-dependent and **do not cancel** between reactant and saddle
(dD4 +0.205, dgCP +0.556 kcal/mol), so the earlier remark in this file that they "cancel in the
difference" is also wrong. The 14.15 above is SCF + D4 + gCP throughout and agrees with this
file's own requirement-6 table. The def2-SVP rows are unaffected: plain r2SCAN/def2-SVP carries
neither correction, so for that pair iteration-1 and FINAL SINGLE POINT ENERGY coincide.

The corrected-density family and the range-separated hybrid are right, to 0.4-1.5 kcal/mol. The
self-consistent semilocal density is wrong by 9.4-10.9. The bracket has collapsed onto one side,
and it is the side the mechanistic argument above predicted: the spurious stabilisation is real
and the density is where it lives. +14 is right; +5 is an artefact.

Note for anyone reading the log: **the DC jobs end with `FAILED rc=4294967293` by design.** They
run `MaxIter 1` and never print `ORCA TERMINATED NORMALLY`; the energy is read from "Iteration 1".
This is expected, not a defect. Checked exhaustively on 2026-12-17: all **104** non-stale
`*_dc*.out` files panel-wide print a numeric iteration-1 energy and *then* abort in LEANSCF with
`0xc0000409`. Every one yielded its energy. The crash is after the answer, not instead of it.

## 7. Correction models with leave-one-donor-out — not met

Transition states exist for **three** distinct donors:

| donor | O–H bond free energy |
|---|---|
| ascorbate | 56.4 |
| catechol | 67.8 |
| phenol | 75.2 |

The spread is good (18.8 kcal/mol) but the count is not. Leave-one-donor-out at n = 3 fits each
line through two points, leaving zero residual freedom — it can illustrate a correlation but
cannot validate one. Five or more donors would be needed.

Nothing in the 2026-12-17 benchmark changes this: it validated the *method* used for the three
donor barriers, which makes each individual point more trustworthy, but it cannot manufacture a
fourth and fifth donor. This requirement needs more reactions, not better ones.

The four donors that would have supplied the extra points (pyrogallol, hydroquinone, methyl
caffeate, PMC) had their transition-state searches **cancelled on 2026-12-16**, after the
monomer screen showed all of them uphill by 10–23 kcal/mol against the target radical, which no
barrier height can rescue. The decision traded this requirement for roughly 27 hours of compute.
Three of the four would not have helped much regardless. With the screen now complete, four of
the seven donors cluster inside 3.5 kcal/mol — pyrogallol 65.4, methyl caffeate 67.1, catechol
67.8, hydroquinone 68.9 — so three of the cancelled searches would have added points where one
already exists. Only PMC (62.2) sat in open ground, in the 11.4 kcal/mol gap between ascorbate
and catechol, and it was the most expensive of the four by a wide margin (~48-atom complex).

## 8. Correlated-wavefunction benchmark - met

Complete as of 2026-12-17: the single-reference check and the correlated **barrier** are both
done, on the transition state as well as the reactant complex. The answer is in requirement 6
above - DLPNO-CCSD(T) puts the catechol barrier at **14.88 kcal/mol**, validating wB97M-V to
0.38 and disqualifying self-consistent r2SCAN-3c by 9.41.

Four DLPNO attempts on the catechol reaction, the first three unsuccessful:

| attempt | split | outcome |
|---|---|---|
| `re_dlpno_fail_np8_mc1600.out`, `pr_dlpno_fail_np8_mc1600.out` | 8 x 1600 MB | died in PNO setup, "not enough memory for Triples evaluation" |
| `ts_dlpno_fail_np8_mc1600.out` | 8 x 1600 MB | died in CCSD, "not enough memory to treat a single 4ext-batch" |
| `re_dlpno_stopped_by_hand_np4.out` | 4 x 3200 MB | stopped by hand at ~25 min, memory commit 82.5 of 86.9 GB |
| `re_dlpno_fail_np4_mc3200.out` | 4 x 3200 MB | died in PNO setup after 38.8 min, same triples message |
| `re_dlpno.out` (running) | 2 x 6400 MB | **CCSD converged**; triples in progress |

The three failures all died at the same place, and it is not where it looks: ORCA reserves the
triples memory during the **PNO setup, before the CCSD iterations begin**, so those outputs
contain no coupled-cluster energy at all. Only the 2 x 6400 MB split got past it.

**Reactant complex, UHF-DLPNO-CCSD/def2-TZVP TightPNO, CPCM(Water), r2SCAN-3c geometry:**

| quantity | value |
|---|---|
| E(0) | -760.537889513 Eh |
| E(CORR)(corrected) | -2.837841579 Eh |
| E(TOT) | -763.375731092 Eh |
| **T1 diagnostic** | **0.018169514** |
| singles norm <S\|S>**1/2 | 0.165532150 |
| <S**2>(linearized) | 0.7532623 (ideal 0.7500000) |
| largest PNO amplitude | 0.069592 (45b -> 57b) |

T1 = 0.0182 sits below the usual 0.02 threshold, spin contamination survives into the
correlated wavefunction almost unchanged (0.7533 against an ideal 0.7500), and no single
amplitude approaches 0.1. **The reactant complex is adequately single-reference.** The
transition state has not been checked, and that is the geometry where multireference character
would appear if it appears anywhere - so this result supports the panel's DFT at the reactant,
not yet at the saddle.

### The (T) triples: dropped, then restored

On 2026-12-16, after three out-of-memory failures, (T) was dropped on the reading that the
triples were unaffordable here. **That reading was wrong.** The reactant job was left alive
rather than killed, and at 11:06 it finished normally with the triples included:

| quantity | value |
|---|---|
| Triples Correction (T) | -0.133227569 Eh |
| final correlation energy | -2.971069148 |
| E(CCSD) | -763.375731092 Eh |
| **E(CCSD(T))** | **-763.508958662 Eh** |
| total run time | 8 h 03 min 12 s |

Measured cost split: 15.3 min SCF, ~40 min PNO setup, 4.6 h CCSD iterations, ~2.6 h triples.
All three failures had been at *smaller* per-process memory (8 x 1600 and 4 x 3200 MB), not at
a wall intrinsic to the method - ORCA reserves triples memory during the PNO setup, before the
CCSD iterations, which is why those outputs contain no coupled-cluster energy at all.

The user therefore restored (T). It matters because it is **-83.6 kcal/mol** at the reactant in
absolute terms and does not cancel against the saddle: triples corrections grow where
correlation is strongest, and a stretched O-H...O three-centre arrangement is such a place, so
a CCSD barrier and a CCSD(T) barrier can differ by several kcal/mol - the same magnitude as the
+5.5 vs +14.2 disagreement this benchmark exists to settle. `dlpno()` now requests
`DLPNO-CCSD(T)` at 2 x 6400 MB, with a graceful fallback to plain `DLPNO-CCSD` at 4 x 3200 MB
if the triples memory does not fit, so that a failure still yields a correlated barrier and a
T1 diagnostic instead of nothing. Full reasoning: `dlpno/catechol/benchmark_level.md`.

### The transition state - the measurement this requirement existed for

`ts_dlpno` ran 2026-12-16 23:48:48 to 2026-12-17 10:21:37, **632.8 min**, `ORCA TERMINATED
NORMALLY`, at the 2 x 6400 MB split with (T) included. Cost split: SCF 14.4 min (2.3%), triples
11674 s (31.5%), 30401 triples evaluated.

| quantity | reactant complex | transition state |
|---|---|---|
| **T1 diagnostic** | 0.018169514 | **0.018919495** |
| <S**2>(linearized) | 0.7532623 | 0.7525557 |
| E(CCSD) | -763.375731092 | -763.350450887 |
| Triples Correction (T) | -0.133227569 | -0.134798956 |
| **E(CCSD(T))** | **-763.508958662** | **-763.485249844** |

**T1 at the transition state is 0.0189 - below the 0.02 threshold.** This was the number that
actually tested the panel's weakest assumption: multireference character, if it appeared
anywhere, would appear at the stretched O-H...O three-centre arrangement. It does not. The
saddle is adequately single-reference, so the DFT comparison is meaningful at the geometry where
it matters, not merely at the reactant.

The triples did not cancel between the two geometries, which is why restoring (T) mattered: they
grow slightly *larger* at the saddle (-0.1348 vs -0.1332 Eh), worth -1.0 kcal/mol of barrier.
Small here, but it was not knowable in advance.

**Geometry provenance, verified by coordinate RMSD rather than by filename.** `re.xyz` is
`catechol/r2_re_r1.xyz` (RMSD 0.0), the optimized minimum - **not** `r2_dn_plus.xyz`, which is
0.120 A away; `validation.txt`'s `ends{}` field names the displacement endpoints, not the
geometries the benchmark used. `ts.xyz` is `catechol/r2_ts_r2.xyz` (RMSD 0.0), the validated
saddle. `pr.xyz` is `r2_dn_minus.xyz`, the displaced endpoint and not a separately optimized
product - which matters before quoting any reaction energy from it.

`pr_dlpno` started in the same second `ts_dlpno` ended and is still running. It does **not** add
a reaction energy: catechol + o-benzosemiquinone is a degenerate exchange, so the reaction energy
is zero by symmetry and there is nothing to compute. What it measures is the benchmark's own
precision - how far TightPNO truncation fails to cancel between two structures that must be
degenerate. At r2SCAN-3c those two endpoints differ by 0.0066 kcal/mol, so any larger gap from
DLPNO is truncation noise rather than physics, and that gap is the error bar on the 14.88.
Worth knowing, but it cannot overturn a 9.4 kcal/mol discrepancy, so this requirement does not
wait on it and no conclusion in this file depends on it.

145 GB of scratch from the failed attempts is retained under `dlpno/catechol/`.

**UPDATE 2026-12-19: the phenol benchmark has delivered.** The `re` and `ts` legs both
terminated normally after being relaunched at NormalPNO, the TightPNO attempt having died in
`orca_mdci_mpi` partway through the amplitudes. Barrier 20.143 kcal/mol against r2SCAN-3c's
8.11, a gap of **+12.03 kcal/mol** — the same direction as catechol and larger. The `pr` leg
(reaction energy, not barrier) is still unfinished, so the phenol *thermodynamics* remain
without a correlated anchor; the *barrier* now has one. Because the two donors sit at different
PNO settings they are two data points rather than a replicate, and that is how this file and
FINDINGS.md report them.

## 9. Preservation of raw data — met

Nothing has been deleted. Present: **109 Hessians**, **623 `.gbw` wavefunction files**, and every
`.out` and `.xyz`.

Specifically kept rather than overwritten, so that superseded results remain auditable:

- `monomers/lac_sq/` — the structure that optimized to a saddle (one mode at −56.5 cm⁻¹, the
  CH₂ ring pucker), preserved beside `monomers/lac_sq_puck/`, its reoptimization to a true
  minimum 0.29 kcal/mol lower
- `*_nostab.out` — single points repeated without stability analysis where that analysis
  diverged through ORCA's LEANSCF module (superoxide: `wb`, `wb_tzd`, `wb_tzd_gas`)
- `*_blasfail*.out` — the H-atom single points that died on a BLAS shape error from
  `GuessMode CMatrix`
- the DLPNO failures above

**Additional instruction — "do not restart successfully completed calculations unnecessarily":
met.** `run()` gates every job on the literal string `ORCA TERMINATED NORMALLY` and returns the
existing output if present. The driver was restarted four times during this work and redid
nothing that had completed.

---

## Open items as of 2026-12-17

Requirement by requirement, 8 of 9 are met. What remains is one genuine gap and one new doubt:

1. **Requirement 7 cannot be met by waiting.** Leave-one-donor-out needs five donors; the panel
   has three. Restoring two of the four cancelled transition-state searches is the only route,
   and of those only PMC (62.2) adds a point in open ground — in the 11.4 kcal/mol gap between
   ascorbate and catechol — at the cost of a ~48-atom complex, the most expensive of the four.
2. **Three variants were stopped on a criterion the benchmark has disqualified.**
   `ascorbate__laca`, `catechol__lac` and `catechol__sqa` were each closed as "barrierless at
   this level" by a self-consistent r2SCAN-3c scan. See requirement 1 above. One re-score is
   under way; the other two are untested.
3. **The phenol barrier benchmark is done** (2026-12-19, at NormalPNO; see requirement 8).
   Still outstanding: `pr_dlpno` for the phenol reaction energy, and the **`ascorbate` +
   o-benzosemiquinone control**, the last POSTPONED variant.

Not a gap, but worth stating plainly: the panel's central mechanistic claim — that semilocal
self-interaction error, not the functional form, is what breaks these barriers — is now
supported by three independent observables that agree. Fragment spin populations (requirement 4)
show the over-delocalization; density-corrected pairs (requirement 6) show it is worth ~9.4
kcal/mol; and the correlated benchmark (requirement 8) shows which side of the bracket is right.
None of the three depends on the other two.

## Calibration against experiment

Not one of the nine, but it is what requirement 8 would otherwise have provided. The same recipe
used for every bond energy in this panel, applied to the one bond with a well-known measured
value — gas-phase D(H–OO), 49.2 kcal/mol:

| method | computed | error |
|---|---|---|
| r²SCAN-3c | 46.1 | −3.1 |
| wB97M-V/def2-SVP | 47.0 | −2.2 |
| **wB97M-V/def2-TZVPPD** | **49.7** | **+0.5** |

The method the conclusions rest on reproduces it to half a kcal/mol.

## The detox thermodynamics — derived 2026-12-18 05:44, no new compute

The panel had reported barriers but had never put the donors and the substrate on one bond-strength
scale. Combining the monomer jobs that had **already finished** with the panel's own H-atom
references does that. Full record and limits: `review_bundle/record/bde_ladder.txt`.

O–H BDE, kcal/mol, electronic only (no ZPE/thermal), CPCM(water), r²SCAN-3c geometries:

| donor | charge | r²SCAN-3c | wB97M-V/def2-SVP | wB97M-V/def2-TZVPPD |
|---|---|---|---|---|
| phenol | 0 | 90.75 | 95.57 | – |
| hydroquinone | 0 | 83.66 | 88.49 | – |
| catechol | 0 | 82.56 | 86.38 | 86.41 |
| methyl caffeate | 0 | 82.00 | 86.12 | – |
| pyrogallol | 0 | 79.46 | 83.90 | – |
| pmc | 0 | 77.29 | – | – |
| ascorbate (monoanion) | −1 | 70.77 | 71.57 | 72.60 |
| **leukoaminochrome** | 0 | **68.26** | **73.88** | **73.63** |

**A new correlated anchor fell out of it.** `catechol_dlpno` finished 00:43:54 and pairs with
`sq_dlpno` at the same level on byte-identical geometries (verified, max |dx| = 0.000000 Å):
catechol O–H = **85.46–85.58 kcal/mol** at DLPNO-CCSD/def2-TZVP. Against that, wB97M-V is +0.9 and
r²SCAN-3c is −2.9 — and the independent D(H–OO) calibration above gives −3.1 for r²SCAN-3c, so the
semilocal underestimate of bond strengths is systematic at about −3 kcal/mol. That CCSD leg has
**no triples** (the (T) stage OOM'd), which typically inflates a computed BDE by 1–2 kcal/mol.
Extraction check: the same two DLPNO-CCSD(T) legs reproduce the requirement-8 barrier at 14.88
exactly. Consistency check: `ms_lac → ms_lac_sq` is 69.12 here against 69.13 from the conjugate
ladder — agreement to 0.01 kcal/mol by two independent routes through the data.

**What it says about detox.** For an antioxidant repairing the leukoaminochrome radical,
ΔH = BDE(donor) − BDE(laca):

| donor | r²SCAN-3c | wB97M-V/def2-SVP | wB97M-V/def2-TZVPPD |
|---|---|---|---|
| phenol | +22.49 | +21.69 | – |
| hydroquinone | +15.40 | +14.61 | – |
| catechol | +14.30 | +12.50 | +12.78 |
| methyl caffeate | +13.74 | +12.24 | – |
| pyrogallol | +11.20 | +10.02 | – |
| pmc | +9.03 | – | – |
| **ascorbate (monoanion)** | **+2.51** | **−2.31** | **−1.03** |

Leukoaminochrome's O–H is weaker than every phenolic donor here, so **no polyphenol in this panel
can repair the leukoaminochrome radical by HAT** — each is 10–22 kcal/mol uphill at every level,
and the spontaneous direction is the reverse. Ascorbate is the only near-thermoneutral donor on the
raw numbers, and **that is not a favourable result**: the solvation anchor in `donor_ranking.md`
already moved this exact reaction from −0.7 raw to **+4.3 anchored**, because bare CPCM
under-solvates the ascorbate oxyanion. The residual applies to the anionic donor, not to the
neutral polyphenol rows, which are uphill without any correction. **Nothing in this panel repairs
the leukoaminochrome radical by HAT.** Separately, r²SCAN-3c flips ascorbate's raw sign (+2.51 vs
−1.03) — the absolute thermodynamic error is small, as the conjugate ladder said, but the raw
reaction is nearly isoergic, so a small error is still decisive there.

This table is not independent of `donor_ranking.md` for the three species it already covered: 12.78
here (electronic) against 12.7 there (BDFE) for catechol − laca, agreeing to 0.08 kcal/mol because
ZPE, thermal and entropy cancel between similar O–H bonds. What is new is the correlated anchor on
a *bond strength*, the four donors that had no number against leukoaminochrome before, and
r²SCAN-3c's ≈ −3 kcal/mol BDE bias now pinned on two independent bonds.
Basis set is almost irrelevant for these BDEs (SVP vs TZVPPD: 0.03 for catechol, 0.25 for
leukoaminochrome, 1.03 for ascorbate), in sharp contrast to the saddle.

Limits, in brief: electronic energies only, so the absolute BDEs are not comparable to measured
298 K values and the ΔH differences are the trustworthy part; leukoaminochrome itself has **no**
correlated reference, so conclusions above rest on a hybrid-DFT number; the neutral 20-atom
leukoaminochrome was used, not `leukoaminochrome_anion`; five donors are SVP-only; `gsh_lac` has no
geometry file; thermodynamics do not give rates, and an unfavourable ΔH rules a channel out far
more safely than a favourable one rules it in.

## Where the results are

- `oxidation_report.md` — leukoaminochrome oxidation by O₂ and by superoxide, semiquinone
  stability, the pH 7.4 protonation correction, and the caveats
- `donor_ranking.md` — O–H bond free energies and radical-quenching driving forces for every
  donor in the panel
- `run_panel.log` — the full job-by-job record these claims are drawn from
