# What a Hessian holds, and which part of it the tunnelling correction uses

This panel's kinetic isotope effect rests on one matrix and one number pulled out
of it. The matrix is cheap to misread and expensive to compute, and the number
is the thing the panel does not yet have at the hybrid level. This note explains
both, using the two Hessians actually sitting in
[`record/kie_hessians/ascorbate__sqa/`](record/kie_hessians/ascorbate__sqa/)
rather than a textbook example.

> **Scope:** The archived r²SCAN-3c Hessians below are for ascorbate + *o*-benzosemiquinone, not aminochrome or leukoaminochrome. The Eckart calculation is a mixed-level, one-dimensional model; its transmission coefficient does not directly partition observable solution-phase flux. See the [matched monomer pilot](analysis/dopamine-curvature/README.md) for the separate dopamine oxidation comparison.

Everything quoted below is printed by
[`hessian_anatomy.py`](record/kie_hessians/ascorbate__sqa/hessian_anatomy.py),
which reads only those two files and starts no new calculation:

```
cd record/kie_hessians/ascorbate__sqa && python hessian_anatomy.py
```

---

## 1. The coordinates are nuclei, not electrons

Under the Born-Oppenheimer approximation you fix the nuclei, solve the SCF, let
the electrons fully relax, and get back one number. Do that everywhere and you
have a function `E(R)` of the 3N nuclear Cartesian coordinates. For this system,
31 nuclei x (x, y, z) = **93 coordinates**.

> **What this system is.** `ascorbate__sqa` is **C12H11O8, charge -2, doublet**.
> Identified from connectivity in the reactant geometry, where the transferring
> hydrogen is still on the donor:
>
> - **Acceptor:** an all-carbon six-membered ring with two oxygens on *adjacent*
>   carbons (C20 and C25, which are bonded), neither carrying a hydrogen, with
>   near-equal C-O bonds of **1.281 and 1.265 A** - between a C=O at ~1.22 and a
>   C-O(-) at ~1.36. Two equivalent delocalised C-O and no O-H is the signature
>   of the one-electron-reduced quinone: the ***o*-benzosemiquinone radical
>   anion**, C6H4O2.-
> - **Donor:** a gamma-lactone ring (C4-O5-C6-C8-C10, lactone C=O at O7, 1.231 A),
>   an enediol across C8-C10 with **O11 deprotonated** (1.257 A, short and
>   delocalised) and **O9 still protonated** (1.373 A), plus two aliphatic
>   hydroxyls. That is **ascorbate monoanion**, C6H7O6-, as it exists at
>   physiological pH.
> - **The transferring hydrogen is the remaining enol O-H**: 0.998 A from O9 and
>   1.679 A from O19 in the reactant.
>
> So the reaction is
>
> ```
> ascorbate-  +  o-benzosemiquinone.-   ->   ascorbyl.-  +  catecholate-
>  C6H7O6-          C6H4O2.-                  C6H6O6.-      C6H5O2-
> ```
>
> charge -2 and a doublet on both sides. There is **no nitrogen anywhere in the
> file**, so the acceptor is the catechol-derived *model* semiquinone, not
> leukoaminochrome - the panel's leukoaminochrome variants are named `lac` and
> `laca`. Section 10 explains why the model had to stand in.

The Hessian is the 93x93 matrix of second derivatives

    H_ij = d2E / dx_i dx_j

where `x_i` is one Cartesian component of one nucleus. The electrons never
appear as coordinates. They are, however, what makes each evaluation expensive,
and the reason the choice of functional matters at all.

In `NumFreq` the displacements are literal, not conceptual. ORCA moves each
nucleus by about 0.005 A, forward and back, recomputes the gradient, and
differences them. That is `6N + 1` = **187 gradient evaluations** for 31 atoms.

## 2. Diagonals are stiffness; off-diagonals are coupling

`H_ii` is how the energy curves when coordinate `i` moves alone, everything else
frozen - a spring constant for that one direction.

`H_ij` is how much the restoring force on `i` changes when `j` is displaced.
Equivalently, how much the stiffness of `i` depends on where `j` is sitting. It
is the mathematical content of *the atoms are bonded to each other*: large
between near neighbours, near zero between atoms at opposite ends of the
molecule.

The matrix is symmetric because mixed partials commute. A numerically computed
one is not exactly symmetric, and the size of that asymmetry is a free
diagnostic: if it is large, the displacement step or the SCF convergence is too
loose.

Diagonalising is exactly the act of rotating into the coordinate system where
the off-diagonals vanish. Those coordinates are the normal modes.

### Why the diagonals alone mislead

Two atoms bonded along x, where the energy depends only on the separation:

```
H = [  k  -k ]      both diagonals  +k, stiff
    [ -k   k ]      off-diagonal    -k
```

The eigenvalues are `2k` and **`0`**. The zero is translation: slide both atoms
together and nothing costs energy. It exists *only* because of the off-diagonal,
and no diagonal entry reveals it. In the real 93x93 matrix this is where the six
near-zero eigenvalues - three translations, three rotations - come from, and why
they have to be projected out rather than read off.

The same mechanism makes saddle points. For equal diagonals `a` and coupling
`c`, the eigenvalues are `a + c` and `a - c`; if `|c| > a`, one goes negative
while both diagonals stay positive.

## 3. This panel's saddle, measured

Per-atom curvature, taken as the trace of each atom's own 3x3 diagonal block.
Trace is invariant under rotation, so it is a frame-independent measure of how
stiffly a nucleus is held. It is **not** a frequency: it ignores mass entirely
and ignores every coupling to other atoms.

| element | n | mean | min | max |
|---|---:|---:|---:|---:|
| C | 12 | 1.463 | 1.371 | 1.579 |
| O | 8 | 0.790 | 0.639 | 0.980 |
| H | 11 | 0.429 | **0.117** | 0.575 |

Units Eh/Bohr^2. Carbon is held about 3.4x more stiffly than hydrogen, which is
what four bonds versus one looks like.

The informative entry is the outlier. That `0.117` is **atom 18, the
transferring hydrogen**:

| | H18 trace | mean of the other ten H |
|---|---:|---:|
| reactant complex | 0.4228 | 0.4603 |
| saddle | **0.1174** | 0.4605 |

In the reactant complex it is an ordinary hydrogen. Forming the saddle removed
**72% of that one atom's curvature** and left every other atom alone.

Resolved by direction, as eigenvalues of that atom's own 3x3 block:

```
reactant complex   +0.0164   +0.0703   +0.3361      all positive
saddle             -0.0179   +0.0383   +0.0970      one negative
```

The negative direction's overlap with the O19->O9 axis is **0.998** - it points
essentially exactly along the transfer coordinate. In the reactant the softest
direction had overlap 0.034, i.e. perpendicular: the hydrogen was covalently
bonded to O9 at 0.998 A and stiff along that bond. At the saddle it sits 1.170
and 1.234 A from two oxygens, half-bonded to both and stiff along neither.

> In internal coordinates the standard description of `nu*` is a *coupling*
> between the breaking and forming O-H stretches. That is right. But in
> Cartesians, for this saddle, the instability is already visible inside a single
> atom's 3x3 block - which is another way of measuring how localised the mode is.

## 4. nu* is one eigenvalue of that matrix

Mass-weight (`H_ij / sqrt(m_i m_j)`), project out translation and rotation,
diagonalise, and the 93 coordinates give 87 vibrational frequencies. At a saddle
exactly one eigenvalue is negative; its square root is imaginary, and that is
**`nu*` = 1042.53i cm^-1** here. Our parser reproduces ORCA's own value to
0.0002 cm^-1 for all three structures.

You cannot get `nu*` without the matrix, because it is an eigenvalue. (An
iterative Davidson-style scheme could in principle converge the lowest one
without building the whole thing; ORCA does not offer that for this workflow, so
it is not an option here - but the cost is a software fact, not a law of nature.)

Mass-weighting is also why H -> D works the way it does. Substituting deuterium
rescales one atom's entire row and column. Because the unstable mode is
overwhelmingly that one atom, `nu*_H / nu*_D = ` **1.3173** - close to
`sqrt(2) = 1.4142`, and short of it precisely because the motion is *nearly* but
not exactly a single atom moving.

## 5. Why "a hybrid Hessian" is a separate, 25-hour problem

A level of theory gives three independent things about a saddle, and they fail
independently:

| | what it is | status in this panel |
|---|---|---|
| geometry | *where* the saddle sits | r2SCAN-3c |
| energy | *how high* it is | **wB97M-V** (re-scored) |
| curvature / `nu*` | *how sharp* it is | r2SCAN-3c |

The barrier re-score was free because barrier heights need only single-point
energies at geometries already on disk. Curvature cannot be had that way - a
single-point energy carries no information about second derivatives.

wB97M-V carries VV10 nonlocal correlation, so no analytic second derivatives are
available and `NumFreq` is the only route: 187 gradients at roughly 8 minutes
each on the cores this machine allows, about **25 hours**. The panel currently
has **no hybrid Hessian anywhere**.

The hybrid *geometry*, by contrast, is now in hand, and it cost 4h43m rather
than 25 hours. `wb_ts` ran wB97M-V/def2-SVP CPCM(water) `OptTS` from the
r2SCAN-3c saddle and converged in 37 cycles. That gap - under five hours for the
structure, a day for the curvature - is the whole reason this section exists:
the optimiser only ever needs gradients and an approximate Hessian it updates as
it goes, while nu* needs the real second-derivative matrix.

What the hybrid geometry shows narrows where r2SCAN-3c actually goes wrong here:

| | H18-O19 | H18-O9 | O9-O19 |
|---|---|---|---|
| r2SCAN-3c saddle | 1.170 | 1.234 | 2.395 |
| wB97M-V saddle | 1.166 | 1.235 | 2.380 |

The transferring hydrogen moves **0.112 A** between the two saddles, and the
three distances that define the transfer agree to within 0.015 A. The rest of
the complex does not agree: aligned RMSD **0.3932 A** over all 31 atoms, 0.3302
A over heavy atoms, with 0.56-0.81 A shifts on H28, H29, C22 and O0 - peripheral
hydroxyl orientations and ring geometry, not the reaction coordinate.

So the screening functional is not getting the saddle *structure* wrong along
the coordinate that matters. It places the hydrogen where the hybrid places it
and reports the wrong energy there, which is what a density-driven error looks
like, and it agrees with the fragment spin populations reported on the results
page - localised 0.9962:0.0072 at the hybrid saddle, smeared 0.5054:0.5059 at
the r2SCAN-3c one. The caveat that comes with it: for this system the two geometries are not identical away from the
transfer site, so an energy difference taken *between* them carries some
conformational contribution. Result 1 is untouched by that - its benchmark used
geometries identical to 0.000000 A.

One limit, since the keyword line decides it. `wb_ts` ran
`! UKS wB97M-V def2-SVP CPCM(Water) TightSCF OptTS MORead` - no `Freq`. The
structure converged against an optimiser Hessian seeded from r2SCAN-3c, so it is
**not verified to have exactly one imaginary mode at the hybrid level**. It is a
converged `OptTS` structure, nothing stronger. `saddle_wb97mv.xyz` carries the
same warning on its comment line.

## 6. "Isn't the Hessian only a Taylor approximation?"

Three different things get conflated here, and only the third is a real limit on
the result.

**The Hessian itself has no step-size dependence.** It is a derivative, defined
as a limit. It is a property of the point.

**The numerical estimate of it does.** Finite differences at finite step: too
large and cubic and quartic terms contaminate the difference; too small and you
subtract two nearly equal gradients and SCF noise dominates. There is a trough,
and ORCA's default sits in it.

**Using it to predict energies far from the point degrades, and here that is
large.** `h.nu*` = 2.981 kcal/mol against a ZPE-corrected barrier of 8.820 - the
barrier is **under three quanta tall**. And the parabola implied by `nu*` agrees
with the real barrier shape only until the energy has fallen 0.758 kcal/mol,
which is **6% of the barrier height**. Below that it is wrong, and tunnelling
happens mostly below the top.

## 7. What actually breaks Wigner: the series, not the anharmonicity

It is natural to assume anharmonicity is what forces you past Wigner's
correction. For this barrier that is not the main reason, and the anharmonicity
correction points the other way.

Three models, same `nu*`, at 310.15 K:

| model | uses | kappa_H | kappa_D |
|---|---|---:|---:|
| Wigner `1 + u^2/24` | `nu*`, series truncated at leading order | 1.975 | 1.562 |
| Bell `(u/2)/sin(u/2)` | same parabola, summed exactly | **3.653** | 1.902 |
| Eckart | `nu*` **and** both finite barrier heights | **3.061** | 1.871 |

with `u = h.nu*/kT` = **4.836** for H.

```
Wigner -> Bell     1.975 -> 3.653    +85.0%     series truncation
Bell   -> Eckart   3.653 -> 3.061    -16.2%     barrier shape
net                1.975 -> 3.061    +55.0%
```

Wigner is the leading term of an expansion in `u^2`, valid for `u << 1`. At
`u = 4.84` it is wrong by 85% **even if the barrier were a perfect parabola**.
That is not anharmonicity, that is arithmetic.

Anharmonicity - the barrier not being a parabola - is what takes you from Bell to
Eckart, and it **reduces** tunnelling by 16%. An inverted parabola is unbounded
below, so it keeps accepting contributions from arbitrarily deep while widening
only as `sqrt(dE)`; a real finite barrier does not. The parabola overcounts.

So: **`u` being large forces you past Wigner. Anharmonicity forces you past
Bell.** The two partly cancel, which is why the net looks like a single modest
correction and is not one.

Bell's formula diverges at `u = 2.pi = 6.283` and is invalid beyond it. At 4.84
we are inside its range but not comfortably - a warning about the parabolic
model independent of shape.

Resulting KIEs on the same semiclassical base of 4.08:

| model | kappa_H/kappa_D | KIE at 310.15 K |
|---|---:|---:|
| Wigner | 1.264 | 5.16 |
| Bell (exact parabolic) | 1.921 | 7.84 |
| **Eckart** (quoted) | **1.636** | **6.67** |

Eckart is the one to quote: it alone has both the right curvature at the top and
the right asymptotes far from it.

There is a third sense of anharmonicity, of the *bound* vibrations, which affects
the zero-point energies rather than `kappa` directly. O-H stretches are the most
anharmonic modes in a molecule and harmonic frequencies run roughly 5% high. The
ZPEs here are unscaled harmonic.

## 8. Which modes are anharmonic, and why it is not about distance

A natural guess is that anharmonicity tracks interatomic distance - strong for
close, bonded atoms and weak for distant ones. It does not. It is **U-shaped in
frequency**: high at both ends of the spectrum, low in the middle, for two
unrelated reasons.

Hydrogen participation per band at this saddle, from the properly projected
normal modes:

| band, cm^-1 | modes | mean H-participation |
|---|---:|---:|
| imaginary | 1 | 79% |
| 0-400   torsions, puckers | 20 | 16% |
| 400-900   skeletal | 21 | 17% |
| 900-1600  bends | 33 | 45% |
| 1600-3000 C=O, C=C | 4 | 67% |
| **3000+   X-H stretches** | 8 | **92%** |

**The top end** - 3784 and 3796 cm^-1, the O-H stretches, 92% hydrogen - is
anharmonic because the bond can *break*. The potential is infinitely repulsive
at short `r` and flattens to a dissociation asymptote at long `r`, so it is
maximally asymmetric about the minimum. The Morse anharmonicity constant is
`omega_e^2 / 4.D_e`: high frequency with finite bond strength is the worst
combination, roughly 82 cm^-1 for O-H against about 10 for C-C. Light mass
compounds it, because a small reduced mass means a large zero-point amplitude
and the mode samples more of the curve. This is why unscaled harmonic X-H
frequencies run about 5% high and scaling factors near 0.96 exist.

**The bottom end** - 31, 35, 54 cm^-1, only 16% hydrogen, so heavy atoms far
apart moving relative to one another - is anharmonic for an unrelated reason.
These are torsions, ring puckers and hindered internal rotations, and their
potentials are *periodic and multi-welled*, not Morse-like. At 310.15 K,
`kT` = 216 cm^-1, so the lowest real mode here has about **7 quanta thermally
populated** and is nowhere near its minimum. The harmonic form is not inaccurate
for these modes; it is the wrong functional form.

**The middle** - the 400-900 cm^-1 skeletal modes, heavy atoms, moderate
amplitude, deep in a single well - is where the harmonic approximation actually
works.

So the unifying criterion is not distance. It is **how much of its own well a
mode explores at the available energy**: shallow relative to `h.nu` gives the
X-H case, shallow relative to `kT` gives the torsional case. Distance enters only
indirectly, because distant parts of a molecule move together in *soft* modes
and soft modes are torsional - which makes "far apart" correlate with *more*
anharmonicity, the opposite of the guess.

> A caution on measuring this: a naive mass-weighted diagonalisation without
> projecting out translation and rotation leaves residual rotational modes near
> 14 cm^-1 that masquerade as real soft vibrations. The table above uses the
> projected modes, asserted in the script to reproduce `kie.frequencies` for all
> 87 modes.

### Both ends have already affected this panel

- **The O-H stretches** set the zero-point energies feeding `V1` and `V2` in the
  KIE. They are unscaled harmonic and therefore run high.
- **A -56.5 cm^-1 ring pucker** is what made `lac_sq` a saddle rather than a
  minimum, which is why the comproportionation analysis uses `lac_sq_puck`
  instead. At 56 cm^-1 you are deep in the regime where whether a mode is
  "imaginary" at all depends on where you sit on a nearly flat, multi-welled
  surface.
- **The same softness reaches the comproportionation free energies, but less
  than the 31 cm^-1 above suggests.** That 31 belongs to *this* complex. The
  comproportionation species are isolated monomers, and their own lowest modes
  are stiffer: 131.7 cm^-1 for leukoaminochrome, 92.2 for `lac_sq_puck`, 106.7
  for `lac_sqa`, but only **54.4 for aminochrome** and **48.6-57.9 for the three
  thioether species**, whose flexible substituent adds soft torsions. At
  `kT` = 216 cm^-1 the worst of those has about 4 quanta populated. Quasi-RRHO
  was not applied. So the caveat is real and falls hardest on the aminochrome
  and thioether channels, not uniformly - and the *signs* are robust across a
  1-3 kcal/mol spread even so.

## 9. What the lowest modes actually are

"31 cm^-1" names a frequency, not a motion. Decomposing each mode into rigid
translation, rigid libration and internal deformation of the two molecules says
what is moving. The three parts are orthogonal in the mass metric, so the
weights below add up to the whole mode.

| cm^-1 | ascorbate tr/lib/int | semiquinone tr/lib/int | intermolecular | H18 |
|---:|---:|---:|---:|---:|
| **-1043** | 0 / 1 / 11 | 0 / 0 / 9 | 1% | **79%** |
| 31 | 10 / 36 / 11 | 17 / 26 / 0 | **89%** | 0% |
| 35 | 11 / 27 / 5 | 17 / 39 / 1 | **94%** | 0% |
| 54 | 11 / 24 / 23 | 17 / 24 / 1 | **76%** | 0% |
| 62 | 3 / 12 / **52** | 5 / 27 / 2 | 47% | 0% |
| 68 | 12 / 22 / 25 | 20 / 19 / 1 | **73%** | 0% |
| 83 | 0 / 19 / 37 | 0 / **42** / 2 | 62% | 0% |
| 99 | 8 / 4 / **45** | 13 / 23 / 6 | 49% | 0% |

**They are overwhelmingly intermolecular.** 89% and 94% of the two lowest modes
is rigid translation and libration of the two molecules against each other.
These are the six degrees of freedom that were *free translations and rotations
of the separated monomers* and only became vibrations when the complex formed.
`31` and `35` are the hydrogen-bonded pair rocking and sliding, with 0.68 and
0.77 of their relative-translation direction lying along the O...O axis. `83` is
almost pure counter-rotation - the two rings twisting against each other with no
net relative translation at all.

Internal torsion only takes over gradually: it first dominates at **62 cm^-1**
(52% internal to ascorbate - the side-chain rotation), and by 99 cm^-1 the modes
are mostly intramolecular.

The saddle mode is the clean contrast. At -1043 it is **79% one hydrogen**, with
the remaining ~20% skeletal relaxation and essentially zero intermolecular
character.

### Why this is the sharpest caveat on any `dG` here

The softest modes in this calculation are not torsions that would exist in a
real molecule. They are **artifacts of modelling a bimolecular reaction as one
supermolecule in a continuum**. In solution those six degrees of freedom are
hindered, damped and coupled to the solvent; in this model they are harmonic
oscillators at 31 cm^-1 contributing freely to the entropy.

This is the well-known entropy-of-association problem, and it is *worse* than
ordinary low-mode anharmonicity because the modes themselves are not physical.
It affects any free energy computed for the complex. It affects the KIE far
less, because these modes are nearly identical in the reactant complex and the
saddle and cancel in the difference - and not at all for `nu*`, which is 79% a
single hydrogen.

## 10. Why a model system had to stand in

The obvious question is why a KIE for a leukoaminochrome paper was computed on
*o*-benzosemiquinone. The answer is not cost - `ascorbate__laca`, the real
leukoaminochrome variant, is **37 atoms against this system's 31**, a difference
of no consequence.

It is that **the real system never produced a saddle to take a Hessian at.**

A KIE needs a converged transition state *and* a Hessian at it, for `nu*` and
for the zero-point energies. For `ascorbate__laca`:

- the r2SCAN-3c TS optimisation did not converge from the GFN2-xTB Hessian;
- the relaxed-scan fallback found **no interior maximum**. The r2SCAN-3c profile
  along the H-O(acceptor) coordinate runs

  | H-O, A | 1.75 | 1.66 | 1.58 | 1.49 | 1.40 | 1.32 | 1.23 | 1.14 | 1.06 | 0.97 |
  |---|---|---|---|---|---|---|---|---|---|---|
  | kcal/mol | 0.1 | **0.0** | 0.1 | 0.5 | 1.3 | 2.4 | 3.8 | 5.2 | 6.0 | 7.0 |

  still climbing at the last sampled point;
- so the variant was logged **barrierless at this level** and stopped.

No maximum was resolved on the sampled semilocal scan and no target saddle was validated. The GFN2-xTB seed Hessians used in those searches are semiempirical, not DFT target Hessians.

**And that "barrierless" is the panel's own Result 2 - an artifact.** Re-scoring
three fixed points of that scan with wB97M-V reverses the final segment from
**+1.85 to -1.75 kcal/mol**: the hybrid peaks earlier and descends while
r2SCAN-3c is still climbing, because r2SCAN-3c flattens the surface in exactly
the region where the electron transfer completes.

The three-point hybrid re-score invalidates the reason for stopping, but it does not establish a full hybrid profile, an electronic rate-limiting step, or a target saddle. The archived ascorbate reference pair makes the isotope calculation reproducible for that model. **The KIE does not transfer to the metabolite without a new calculation or measurement.**

## 11. What this leaves uncertain

Eckart and Wigner are different barrier models. Their spread is a sensitivity check, not a measured correction for the true barrier shape.

The remaining uncertainty is narrower and harder. `nu* = 1042.53` feeds both the
H and D columns, and it comes from r2SCAN-3c - **the same functional that missed
this saddle's height by 8.33 kcal/mol**. A functional wrong by that much on the
height has plausibly also moved the saddle along the reaction coordinate and
changed how sharply the surface curves there.

So **KIE = 6.68 at body temperature** is a hybrid barrier evaluated on an
r2SCAN-3c saddle with r2SCAN-3c curvature. It is a defensible estimate, not a
converged prediction. The semiclassical **4.08** is untouched by any of this - it
never depended on the barrier at all.

---

Related: [KIE result and method](record/kie_hessians/ascorbate__sqa/KIE_RESULT.md)
- [Hessian evidence ledger](HESSIAN_LEDGER.md)
- [reuse instructions](KIE_REUSE.md)
