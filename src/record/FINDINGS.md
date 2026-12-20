# The quinone detox hypothesis, and what a DFT panel did to it

A long-form account of what this project set out to test, what it found, what it
failed to find, and which of the numbers you should actually believe.

Written 2026-12-18. Every number below is traceable to an ORCA output in this
repository or to a file named in the text. Where something comes from the
literature rather than from this work, it says so.

---

## 1. The hypothesis we started from

Dopamine is unstable in the oxidising cytosol. It oxidises to dopamine
*o*-quinone, which cyclises to **aminochrome** — the species most often named in
work connecting dopamine metabolism to the selective loss of nigral neurons in
Parkinson's disease.

The cell's recognised defence is **NQO1**, a two-electron quinone reductase. NQO1
reduces aminochrome straight to **leukoaminochrome**, and the appeal of a
two-electron step is that it is supposed to *skip the radical*: a one-electron
reduction would leave a semiquinone, which redox-cycles with O₂ and generates
superoxide, whereas a clean two-electron step should hand back a stable
hydroquinone and end the problem. That is the textbook detox story.

**The hypothesis this panel was built to test is that the story does not end
there.** Leukoaminochrome is an *o*-hydroquinone. Hydroquinones autoxidise. If
leukoaminochrome gives an H atom or an electron back to O₂, it regenerates the
semiquinone that NQO1's two-electron step was supposed to avoid — and NQO1
reduces it again, and the cycle runs, consuming NADH and producing reactive
oxygen species. The "detox" would then be a **futile cycle**, and NQO1 would be
not a terminal defence but a pump keeping a radical reservoir topped up.

Two questions follow, and both are chemistry questions a DFT panel can address:

1. **Does leukoaminochrome actually autoxidise, and by what?** O₂ directly, or
   superoxide, or neither?
2. **Can an antioxidant break the cycle** by repairing the leukoaminochrome
   semiquinone back to leukoaminochrome — a hydrogen-atom transfer from
   ascorbate or a dietary polyphenol?

Question 2 is the one with an obvious translational hook, and it is the one most
of the computational effort went into.

**Provenance note, stated here because it governs everything in this section.**
The biological framing above — NQO1's role, aminochrome's place in dopamine
metabolism, the link to Parkinson's — is literature context that was **not
verified in this session** and is not a result of this work. Nothing downstream
depends on it being exactly right. The chemistry below stands or falls on the
ORCA outputs.

---

## 2. What was actually computed

A panel of hydrogen-atom-transfer (HAT) reactions, each one

    donor-H  +  acceptor radical  →  donor radical  +  acceptor-H

run at several levels of theory, with transition states located and validated,
and benchmarked against a correlated wavefunction method. Governed by nine
pre-registered validation requirements (`record/requirements_status.md`): **7 are
met, 1 is partial** (requirement 4 — `phenol` converges to two ωB97M-V SCF
solutions 3.734 kcal/mol apart, though no reported barrier rests on the higher
one) **and 1 is not met** (requirement 7, which cannot be met with the donors
available and is marked unmet rather than quietly dropped).

**Systems:** 39 distinct species and complexes, 162 completed ωB97M-V jobs,
27.8 hours of ωB97M-V wall time alone — on 6 CPU cores during the day and 12 at
night, never the full 24.

- **Reaction complexes (26–40 atoms):** catechol self-exchange in three
  conformers (tilted, coplanar, stacked), phenol self-exchange in three,
  ascorbate + leukoaminochrome semiquinone (charge −2), ascorbate +
  *o*-benzosemiquinone anion, ascorbate + dopamine semiquinone zwitterion.
- **Leukoaminochrome family:** neutral, anion (the pH 7.4 form), neutral
  semiquinone, puckered semiquinone conformer, semiquinone anion, and a
  thioether conjugate (C₉H₁₁NO₂S) as a glutathione model.
- **Donors, each as a closed-shell/radical pair:** phenol, catechol,
  catecholate, hydroquinone, pyrogallol, methyl caffeate, PMC (the largest
  molecule in the panel, 36 atoms), ascorbate monoanion.
- **Oxygen chemistry:** O₂ (triplet), superoxide, HO₂•, HO₂⁻, and the bare H atom.

**Transition states were validated, not assumed.** Every located TS has exactly
one imaginary mode, between −854 and −1346 cm⁻¹, with the transferring hydrogen
carrying 96–98% of that mode and |cos(H displacement, O···O axis)| = 1.00.
Reactant and product complexes have zero imaginary modes. See
`record/validation/`.

---

## 3. What we found about detox

### 3.1 Leukoaminochrome's O–H bond is remarkably weak

This is the single fact the rest of the chemistry hangs on.

O–H bond dissociation energies, kcal/mol, electronic, CPCM(water), on r2SCAN-3c
geometries (`record/bde_ladder.txt`):

| species | charge | r2SCAN-3c | ωB97M-V/SVP | ωB97M-V/TZVPPD |
|---|---|---|---|---|
| phenol | 0 | 90.75 | 95.57 | – |
| hydroquinone | 0 | 83.66 | 88.49 | – |
| catechol | 0 | 82.56 | 86.38 | 86.41 |
| methyl caffeate | 0 | 82.00 | 86.12 | – |
| pyrogallol | 0 | 79.46 | 83.90 | – |
| catecholate | −1 | 76.10 | 80.42 | 79.15 |
| dopamine catecholate zwitterion | 0 | 75.78 | 80.37 | 78.73 |
| PMC | 0 | 77.29 | – | – |
| **leukoaminochrome** | 0 | 68.26 | 73.88 | **73.63** |
| **leukoaminochrome anion (pH 7.4)** | −1 | 67.17 | 73.95 | **71.87** |
| ascorbate | −1 | 70.77 | 71.57 | 72.60 |

Leukoaminochrome sits at the **bottom** of the phenolic range — about 13 kcal/mol
below catechol, and comparable to ascorbate, which is the reference "good
reducing agent" of the set. Deprotonating it to the physiological anion makes the
bond **weaker still** (73.63 → 71.87).

A weak O–H bond means two things at once: it is easy to oxidise (consistent with
the autoxidation hypothesis) and it is **hard to repair**, because any donor
trying to hand it an H atom must have a weaker bond still.

### 3.2 O₂ does not autoxidise it. Superoxide does.

From `record/oxidation_report.md`, free energies at 310.15 K, kcal/mol
(negative = spontaneous):

| reaction | r2SCAN-3c | ωB97M-V/SVP | ωB97M-V/TZVPPD |
|---|---|---|---|
| 1a. leukoaminochrome + O₂ → semiquinone + HO₂• | +8.9 | +13.8 | +10.7 |
| 1b. anion + O₂ → semiquinone anion + HO₂• (pH 7.4) | +7.8 | +13.8 | +9.0 |
| 2a. leukoaminochrome + O₂•⁻ → semiquinone + HO₂⁻ | −2.4 | +6.5 | −1.8 |
| 2b. anion + O₂•⁻ → semiquinone anion + HO₂⁻ (pH 7.4) | −3.4 | +6.5 | −3.5 |

and with the product written in its physiological form (H₂O₂ has pKa 11.6, so at
pH 7.4 it is >99.9% protonated; the 2.303·R·T·(pH − pKa) = −6.0 kcal/mol term
comes from the measured pKa, not from DFT, and is listed separately for that
reason):

| reaction | r2SCAN-3c | ωB97M-V/SVP | ωB97M-V/TZVPPD |
|---|---|---|---|
| 2a → H₂O₂ | −8.3 | +0.5 | −7.7 |
| 2b → H₂O₂ (pH 7.4) | −9.4 | +0.5 | −9.5 |

**Reading it.** Direct reaction with ground-state O₂ is uphill by 9–11 kcal/mol
at the trusted level, so leukoaminochrome does **not** spontaneously hand an H
atom to O₂. But reaction with **superoxide** is downhill by 7.7–9.5 kcal/mol once
the product is written as H₂O₂.

That is a mechanistically specific result, and it sharpens the hypothesis rather
than confirming it as stated. The futile cycle is **not** O₂-initiated — it needs
superoxide to already be present, and then it is self-sustaining, because the
semiquinone it produces is exactly the species that generates more superoxide.
It is a cycle with an ignition barrier, not a spontaneous drain. Whatever starts
the superoxide matters more than leukoaminochrome does.

Note the ωB97M-V/def2-SVP column disagrees in sign on reactions 2a/2b. That is
not noise — def2-SVP has no diffuse functions, and these reactions involve small
hard anions (superoxide, hydroperoxide). **For anions, trust the def2-TZVPPD
column.** This is the clearest example in the panel of basis set, rather than
functional, being the thing that breaks a result.

### 3.3 No polyphenol can repair the leukoaminochrome semiquinone

For an antioxidant repairing the radical, ΔH = BDE(donor) − BDE(leukoaminochrome):

| donor | r2SCAN-3c | ωB97M-V/SVP | ωB97M-V/TZVPPD |
|---|---|---|---|
| phenol | +22.49 | +21.69 | – |
| hydroquinone | +15.40 | +14.61 | – |
| catechol | +14.30 | +12.50 | +12.78 |
| methyl caffeate | +13.74 | +12.24 | – |
| pyrogallol | +11.20 | +10.02 | – |
| PMC | +9.03 | – | – |
| ascorbate | +2.51 | −2.31 | −1.03 |

Every polyphenol is **uphill by 10–22 kcal/mol, at every level tested**. The
spontaneous direction is the reverse: thermodynamically a polyphenol takes an H
atom *from* leukoaminochrome, pushing it back toward aminochrome. On this
channel, the polyphenols are not merely ineffective — they are on the wrong side.

At pH 7.4 both partners are anions, so the physiologically correct comparison is
catecholate against the leukoaminochrome anion: 79.15 − 71.87 = **+7.28 kcal/mol,
still uphill.** Smaller, but the sign does not change.

**This conclusion rests on three independent derivations that agree**, which is
why it is the most secure chemistry result in the panel:

1. **Raw bond strengths** (`record/bde_ladder.txt`), the table above.
2. **Reaction free energies** at 310.15 K with ZPE, thermal and entropy
   (`record/oxidation_report.md`, reactions 3a/3b): catecholate + leukoaminochrome
   semiquinone anion → +7.0 kcal/mol at ωB97M-V/def2-TZVPPD. The same number as
   the +7.28 above, by a completely different route, computed earlier and
   independently.
3. **Electrochemically anchored thermochemistry** (`record/donor_ranking.md`),
   below.

The four shared couples agree between routes 1 and 2 to within 0.3 kcal/mol:

| couple, vs catechol | bond strengths (electronic) | free energies (BDFE) |
|---|---|---|
| leukoaminochrome neutral | −12.77 | −12.7 |
| leukoaminochrome anion | −14.54 | −14.5 |
| catecholate | −7.25 | −7.5 |
| dopamine catecholate zwitterion | −7.68 | −7.4 |

That agreement is also the empirical justification for using cheap electronic
differences in place of full free energies: ZPE, thermal and entropy cancel
between similar O–H bonds. In this panel that is measured, not assumed.

### 3.4 Ascorbate was the one candidate, and anchoring kills it

Ascorbate is the only donor in the panel that comes out near thermoneutral — raw
numbers of −1.03 (TZVPPD) to −2.31 (SVP). It would be the obvious answer to
question 2.

It does not survive. Bare CPCM under-solvates a localised oxyanion relative to a
neutral catechol, and the panel's own data **measures** that error, because one
cross-reaction in it has a known experimental value
(`record/donor_ranking.md`):

| | kcal/mol |
|---|---|
| computed AscH⁻ + CatH• → Asc•⁻ + CatH₂ | −13.40 |
| from experimental potentials, −23.06 × (1.062 − 0.696) V | −8.44 |
| **residual on raw CPCM** | **−4.96** |

Transferring that residual to the chemically matched reaction of interest moves
AscH⁻ + leukoaminochrome semiquinone from **−0.7 raw** to **+4.3 anchored** —
uphill. The residual applies to the anionic donor; the neutral polyphenol rows
above need no such correction and are uphill already.

Two details that make this more trustworthy than it looks. First, the result is
independent of the disputed C_G(H₂O) reference constant: the 2010 value (57.6)
and the 2022 1 M revision (52.8) differ by 4.8 kcal/mol, but C_G appears on both
sides of every BDFE *difference*, so both conventions give **+4.2** identically,
and the residual route never uses C_G at all. Second, the two independent
derivations agree to 0.1 kcal/mol (+4.2 and +4.3). The literature dispute is real
and irrelevant here; it matters only if you quote an absolute BDFE.

The potentials (1.062 V, 0.696 V), the pKa 5.0, and both values of C_G are
**literature, not verified in this session**, and must not be presented as ours.

### 3.5 What this does to the hypothesis

Partly confirmed, substantially redirected, and one branch closed.

- **Confirmed:** leukoaminochrome is thermodynamically primed to be oxidised. Its
  O–H bond is the weakest in the panel and gets weaker at physiological pH. The
  premise that the two-electron product is not chemically inert is sound.
- **Redirected:** the autoxidation is **superoxide-driven, not O₂-driven**. A
  futile cycle requires an initiating oxidant that is not O₂. That changes what
  an intervention would have to target.
- **Closed:** the antioxidant-rescue branch. Not one donor in this panel —
  including ascorbate, including every polyphenol — can repair the
  leukoaminochrome semiquinone by hydrogen-atom transfer, at either pH, by any of
  three independent thermodynamic routes. **If polyphenols help in this system,
  it is not by this mechanism.**

That last point is a negative result, and it is the most useful thing here for
anyone designing an experiment, because it rules a mechanism out rather than
adding another plausible one.

---

## 4. What we found about the methods

This was supposed to be the supporting cast. It turned out to be the stronger
half of the project.

### 4.1 Semilocal DFT is wrong on these barriers by 9.41 kcal/mol

The catechol self-exchange is degenerate and symmetric, which makes it an almost
perfect test case: exact symmetry requires ΔE_rxn = 0, equal O–H distances at the
TS, and degenerate mirror-image SCF solutions — all of which the panel confirms
(ΔE_rxn = +0.01, TS solution gap +0.00).

Benchmarked against DLPNO-CCSD(T)/def2-TZVP TightPNO on the same geometries:

| method | barrier (kcal/mol) | error |
|---|---|---|
| **DLPNO-CCSD(T)/def2-TZVP (benchmark)** | **14.88** | – |
| ωB97M-V/def2-TZVP (matched basis) | 14.33 | −0.55 |
| ωB97M-V/def2-SVP | 14.49 | −0.39 |
| r2SCAN-3c (self-consistent) | 5.47 | **−9.41** |

### 4.2 The error is density-driven, and three independent observables say so

Not a guess — three measurements that do not depend on each other:

1. **Fragment spin populations.** At the ωB97M-V transition state the unpaired
   electron is localised, 0.9962 : 0.0072 across the two fragments. At the
   r2SCAN-3c transition state it is split 0.5054 : 0.5059 — the electron is
   smeared over both rings. That is self-interaction error made visible.
2. **Density correction.** Evaluating r2SCAN on a ROHF density instead of its own
   (`record/requirements_status.md`, requirement 6) recovers almost the whole
   gap: 5.5 → 14.2 kcal/mol. The functional form is not the problem; the density
   it builds for itself is.
3. **The correlated benchmark** says which end of that bracket is right: 14.88.

### 4.3 It is not basis set, and it is not dispersion

Both of the obvious objections were tested and both fail.

- **Basis set.** The benchmark row was def2-TZVP while the ωB97M-V comparison was
  def2-SVP, which an audit correctly flagged as flattering the hybrid. Rerunning
  ωB97M-V at the matched def2-TZVP (`tzvp_match/`, 2.0 h) moved the error from
  −0.39 to −0.55 — i.e. **0.16 kcal/mol, in the wrong direction for the
  objection**, against a 9.41 kcal/mol effect. The seeding was verified: fragment
  spin 0.9938 : 0.0062 vs 0.9962 : 0.0072 and ⟨S²⟩ 0.770159 vs 0.770647, so the
  same broken-symmetry state was compared and only the basis changed.
- **Dispersion and geometric counterpoise.** r2SCAN-3c is a composite
  (r2SCAN/def2-mTZVPP + D4 + gCP). If D4 or gCP were the culprit, the error would
  vanish on the bare SCF surface. It does not — the qualitative failure in §4.4
  holds on both the composite "Actual Energy" surface (+1.85) and the bare SCF
  surface (+2.66).

### 4.4 The error does not just mis-rank reactions. It deleted one.

This is the result that makes §4.1 matter to anyone running a screen.

Three variants were closed as **"barrierless at this level"** on self-consistent
r2SCAN-3c relaxed scans. Re-scoring three points of `ascorbate__laca` at
ωB97M-V/def2-TZVPPD, on the *identical unchanged geometries*
(`record/barrierless_scans/ascorbate__laca.txt`):

| point | O–H | r2SCAN-3c | ωB97M-V/def2-TZVPPD |
|---|---|---|---|
| 1 | 1.750 Å | +0.00 | +0.00 |
| 8 | 1.143 Å | +5.11 | **+11.15** |
| 10 | 0.970 Å | **+6.96** | +9.40 |

The closing segment **flips sign**: r2SCAN-3c rises +1.85 into point 10, the
hybrid falls −1.75 from point 8. So there *is* an interior maximum inside the
scanned window. The window was never the problem; the method was.

And the spin populations say why. The radical sits on leukoaminochrome at points
1 and 8 (+0.9853, +0.9135) and has moved to ascorbate by point 10 (+0.9336),
while the transferring hydrogen itself carries ~0.000 throughout. **The electron
transfer completes in exactly the segment where the two methods disagree**, and
the maximum sits just before it. The rate-determining event is the electron
arriving, not the proton moving — which is precisely the regime where a
self-interaction-prone functional over-delocalises and flattens the surface.

**A screening criterion built on self-consistent r2SCAN-3c did not mis-rank these
reactions. It closed them.**

### 4.5 The semilocal bond-strength bias is systematic at about −3 kcal/mol

Two independent bonds, two independent references:

| bond | reference | r2SCAN-3c | ωB97M-V/SVP | ωB97M-V/TZVPPD |
|---|---|---|---|---|
| D(H–OO) | 49.2, experimental | −3.1 | −2.2 | **+0.5** |
| catechol O–H | 85.46–85.58, DLPNO-CCSD | −2.9 | +0.9 | +0.9 |

The catechol anchor is new, from `catechol_dlpno` paired with `sq_dlpno` on
byte-identical geometries (verified, max |dx| = 0.000000 Å). It carries **no
triples** — the (T) stage ran out of memory and had to be dropped — and missing
triples typically inflates a computed BDE by 1–2 kcal/mol, so the true reference
is probably a little below 85.5 and ωB97M-V's agreement may be better than +0.9
suggests.

### 4.6 Where the methods do *not* fail

Worth stating, because a paper that only reports the failure is not honest about
the method.

A three-level ladder on the leukoaminochrome H-loss thermodynamics gives +381.20
(r2SCAN-3c), +383.21 (ωB97M-V/SVP), +384.74 (ωB97M-V/TZVPPD) kcal/mol in
solution — a **spread of 3.54**, against a 9.41 error on the barrier. Solvation
contributions agree to 1.01 kcal/mol across all three. Basis set is nearly
irrelevant for these bond strengths: SVP vs TZVPPD differ by 0.03 (catechol),
0.25 (leukoaminochrome), 1.03 (ascorbate).

**The density-driven failure concentrates at the saddle, not in the
closed-shell → radical thermodynamics.** Caveat: 3.54 is inter-method *spread*,
not a measured error, because there is no correlated reference for that step.

And one place where small is still fatal: r2SCAN-3c flips ascorbate's raw ΔH sign
(+2.51 vs −1.03). The absolute thermodynamic error is small, as above — but when
a reaction is nearly isoergic, a small error still decides the answer.

---

## 5. Cost

For anyone weighing the trade-off, measured on this hardware (6–12 cores, not 24):

| level | system | median | max |
|---|---|---|---|
| r2SCAN-3c | monomer | 0.6 min | – |
| ωB97M-V/def2-SVP | monomer (≤24 at) | 1.8 min | 7.5 |
| ωB97M-V/def2-SVP | complex (≥26 at) | 4.1 min | 24.8 |
| ωB97M-V/def2-TZVPPD | monomer (≤24 at) | 13.8 min | 67.2 |
| ωB97M-V/def2-TZVP | 27-atom complex | 59 min | 63.8 |
| ωB97M-V/def2-TZVPPD | 37-atom dianion | 126 min | 237.4 |
| DLPNO-CCSD | 14-atom monomer | 16.2 min | – |
| DLPNO-CCSD(T) | 26–27-atom complex | – | 339.5 (and crashed) |

Basis functions set the cost, not atom count: a 24-atom molecule with 688 basis
functions took 67 min, while a 37-atom complex with 392 took 25. SCF difficulty
matters as much as size — the three re-score points are the same system at the
same level and took 237.4, 126.4 and 123.2 min.

**The functional that got the barrier right is only ~3× the cost of the one that
got it wrong by 9.41 kcal/mol**, and both sit far below the correlated benchmark
they were validated against.

---

## 6. What we did *not* establish

Read this before quoting anything above.

**The biggest gap is the obvious one.** `aminochrome` itself was never built. It
is the species NQO1 actually reduces, and the comparison between aminochrome and
leukoaminochrome is the most interesting question in the whole project. It is
absent.

- **Requirement 7 is unmet and cannot be met by waiting.** Leave-one-donor-out
  correction models need five donors; the panel has three. No correction model
  was fitted.
- **Leukoaminochrome has no correlated reference of its own.** Every statement
  about its bond strength rests on hybrid DFT. The only CCSD anchor in the panel
  is on catechol, and it lacks triples.
- **Two of the three "barrierless" closures are still untested.**
  `catechol__lac` and `catechol__sqa` were closed on exactly the criterion §4.4
  disqualified. The overturned case is one case, not a demonstrated pattern.
- **The re-score sampled 3 of 10 points.** Point 8 is the highest *sampled*; the
  true maximum could be at 7 or 9. The barrier is **bracketed, not located**, and
  +11.15 is not a barrier height. The points are single-point energies on
  unrelaxed r2SCAN-3c geometries, referenced to scan point 1 rather than to
  separated reactants.
- **The ascorbate control has no converged transition state.** It hit the
  100-geometry-cycle cap after 4.5 hours and fell back to a relaxed scan. It must
  not be presented as a validated saddle.
- **The phenol correlated benchmark never completed.** Its TS leg crashed twice
  in ORCA's open-shell PNO code (`mdci_pno_openshell.cpp:2134`, exit 0xc0000409)
  before producing any CCSD energy, so there is no second donor confirming §4.1.
- **Everything is continuum solvation, single conformers, no explicit water and
  no protein.** The `ascorbate__laca` channel is a charge −2 dianion roughly
  6.7 kcal/mol above the physiological channel.
- **O₂ is treated as a single-determinant triplet.** The singlet-coupled product
  of reaction 1 is not represented by any calculation here. That is a real
  limitation of the treatment, not a convergence problem.
- **HO₂⁻ is a small hard anion** and its CPCM solvation free energy is the least
  reliable number in the oxidation report. Compare reactions 2a and 2b to each
  other rather than trusting either absolute value.
- **Thermodynamics are not rates.** A favourable ΔG does not make a reaction fast.
  An unfavourable one rules a channel out far more safely than a favourable one
  rules it in — which is why §3.3, a negative result, is the most secure chemistry
  claim here and §3.2's spontaneity is the least.
- **Literature values used and not verified here:** the reduction potentials
  1.062 V and 0.696 V, pKa 5.0 for ascorbate, pKa 11.6 for H₂O₂, both values of
  C_G(H₂O), the experimental D(H–OO) of 49.2 kcal/mol, and all of the biology in
  §1.

---

## 7. What would move this next

In the order a referee would ask for it:

1. **Build aminochrome and its semiquinone.** Closes the one gap that makes the
   project about dopamine metabolism rather than about model phenols.
2. **Re-score the other two barrierless closures.** Turns §4.4 from one case into
   a pattern, or shows it was a one-off. Cheap — three single points each.
3. **A correlated reference on leukoaminochrome itself.** Everything in §3 rests
   on hybrid DFT; one DLPNO-CCSD pair would anchor it. ~30 min at monomer size.
4. **Relaxed re-optimisation at ωB97M-V** of the overturned scan, to *locate* the
   maximum rather than bracket it.
5. **Two more donors** to make requirement 7 reachable. PMC is the one that adds
   a point in open ground, in the 11.4 kcal/mol gap between ascorbate and
   catechol, at the cost of a ~48-atom complex.

---

## 8. Honesty statement

The three results worth defending are: the **9.41 kcal/mol density-driven barrier
error** with its mechanism identified three ways; the demonstration that this
error **closed a real reaction** rather than merely mis-ranking it; and the
**negative detox result** — nothing in this panel repairs the leukoaminochrome
semiquinone by HAT, at either pH, by three independent routes.

Everything else is either context, a limit, or a gap. A large share of the
project's elapsed time went to ORCA crashes, out-of-memory fallbacks that retried
identical configurations, text encodings that defeated searching, and a driver
that replays 104 density-corrected jobs on every restart. That was overhead, not
science, and it is recorded in `record/run_panel.log` in full rather than tidied
away.
