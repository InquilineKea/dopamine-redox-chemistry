# Comproportionation of the aminochrome / leukoaminochrome couple

Computed 2026-12-18 12:50 from the aminochrome build finished the same morning
(8 jobs, 11:06-12:31).  Script: `comproportionation.py` at the panel root.

    aminochrome + leukoaminochrome  ->  2 semiquinone
            Q    +    QH2           ->     2 QH.

The question this answers: NQO1 reduces aminochrome by **two** electrons
specifically to skip the one-electron semiquinone.  But if some aminochrome is
left unreduced, it meets the leukoaminochrome that NQO1 just made.  Does the
semiquinone come back on its own, with no oxidant involved at all?

## Result

CPCM(water), thermal corrections r2SCAN-3c at 310.15 K throughout, the same
recipe `oxidation_report.md` uses.  Negative = spontaneous.

| channel | level | dE | dG(310 K) |
|---|---|---:|---:|
| neutral  `Q + QH2 -> 2 QH.`    | r2SCAN-3c          | -1.83 | **-2.50** |
|                                | wB97M-V/def2-SVP   | +2.36 | **+1.69** |
|                                | wB97M-V/def2-TZVPPD| +3.91 | **+3.24** |
| pH 7.4  `Q + QH- -> QH. + Q.-` | r2SCAN-3c          | -2.84 | **-3.58** |
|                                | wB97M-V/def2-SVP   | +2.45 | **+1.71** |
|                                | wB97M-V/def2-TZVPPD| +2.24 | **+1.50** |

Both channels are atom- and charge-balanced.  The neutral one uses
`lac_sq_puck`, not `lac_sq`: `lac_sq` carries one imaginary mode at -56.5 cm-1
and is a saddle, not a minimum (see `bde_ladder.txt`).

## Verification

Comproportionation must equal the difference of the two successive O-H bond
strengths, because `Q + QH2 -> 2 QH.` is `[QH2 -> QH. + H]` minus
`[QH. -> Q + H]`.  Computed both ways from the same outputs, they agree exactly:

| level | BDE 1st O-H | BDE 2nd O-H | difference | direct dE |
|---|---:|---:|---:|---:|
| r2SCAN-3c           | 68.18 | 70.01 | -1.83 | -1.83 |
| wB97M-V/def2-SVP    | 73.86 | 71.50 | +2.36 | +2.36 |
| wB97M-V/def2-TZVPPD | 73.54 | 69.63 | +3.91 | +3.91 |

This checks the stoichiometry and the arithmetic.  It is not an independent
check of the energies - it uses the same numbers.

## What it means

**1. The two methods disagree in sign again, on a reaction class the panel had
not yet tested.**  r2SCAN-3c makes comproportionation downhill; both hybrids make
it uphill.  This reaction makes two open-shell radicals out of two closed-shell
species, so a self-interaction-prone functional over-stabilises the products -
the same mechanism that produced the 9.41 kcal/mol barrier error, now showing up
in thermodynamics rather than in a barrier.  In predicted semiquinone population
the disagreement is qualitative: r2SCAN-3c 79-90%, the hybrids 3-13%.

   This is the panel's **third** instance of that failure and the first outside
   hydrogen-atom transfer.  `FINDINGS.md` section 6 says of the barrier result
   "one case, not a pattern."  That sentence is now too weak.

**2. The second O-H bond is weaker than the first** at both hybrid levels
(69.63 vs 73.54 at def2-TZVPPD).  So the semiquinone is unstable toward
disproportionation: `2 QH. -> Q + QH2` runs downhill by 3.2 kcal/mol.  The
semiquinone is a transient, not a species that accumulates.  r2SCAN-3c inverts
this ordering too, and would have it accumulate.

**3. Uphill, but not by much, so a real equilibrium population exists.**  The
reaction makes **two** radicals per event, so with both oxidation states at
concentration C and nothing else consuming the radical,
`K = (2.xi)^2/(C-xi)^2`, giving `xi/C = sqrt(K)/(2+sqrt(K))` as the fraction of
the whole pool that is semiquinone:

| level | K | semiquinone, % of pool |
|---|---:|---:|
| neutral, wB97M-V/def2-TZVPPD | 0.0052 | 3.5 |
| pH 7.4,  wB97M-V/def2-SVP    | 0.0624 | 11.1 |
| pH 7.4,  wB97M-V/def2-TZVPPD | 0.0877 | 12.9 |
| *(pH 7.4, r2SCAN-3c, for contrast)* | *333* | *90.1* |

So the radical does **not** need an oxidant to exist.  It is thermally
accessible at the few-to-thirteen-percent level the moment both oxidation states
are present together.

   A first pass at this table used `[QH.] = xi` rather than `2.xi` and so
   reported 6.7 / 20.0 / 22.8 %.  Those were wrong by the factor the
   stoichiometry demands; the table above is correct.  The dE and dG values were
   never affected.

## Consequence for the detox hypothesis

This is the sharpest thing the panel has said about NQO1's two-electron step.

The point of reducing aminochrome by two electrons is to skip the semiquinone.
Comproportionation defeats that, but only partially and only in a specific
regime.  Because `[QH.]` goes as `sqrt([Q][QH2])`, the semiquinone population is
**maximised when the two oxidation states are equal** - that is, at
*half*-complete NQO1 reduction.  Fully reduced, there is no aminochrome left to
comproportionate with; fully unreduced, there is no leukoaminochrome.

The prediction that follows: **radical burden is highest at intermediate NQO1
activity, not at zero.**  That is the regime of a partial-loss-of-function
variant.  Solving the equilibrium against the reduced fraction f, at pH 7.4 and
def2-TZVPPD:

| f reduced | 0.00 | 0.10 | 0.30 | 0.50 | 0.70 | 0.90 | 1.00 |
|---|---:|---:|---:|---:|---:|---:|---:|
| semiquinone, % of pool | 0.0 | 7.0 | 11.7 | **12.9** | 11.7 | 7.0 | 0.0 |

Note how **broad** that curve is.  The peak is at f = 0.50 as `sqrt([Q][QH2])`
requires, but f = 0.10 already gives 7.0%, more than half the maximum.  The
honest reading is not that half-reduction is uniquely bad - it is that *any*
incomplete reduction gives most of the effect, and only near-complete reduction
avoids it.

The panel cannot test this - it is thermodynamics about two molecules, not cell
biology - but it is falsifiable and it did not come from the literature.

## What this does not establish

- **Thermodynamics only.**  No barrier was computed for comproportionation.  An
  accessible equilibrium says what the population would be at equilibrium, not
  how fast it is reached or whether anything else drains it first.
- **The equilibrium fractions assume equimolar reactants and no other sink.**
  In a cell neither holds.  Read them as a bound, not a concentration.
- **Still no correlated reference.**  The sign here rests on the hybrids being
  right, which the catechol benchmark supports for *one* reaction.  The argument
  that it transfers to this one is mechanistic, not benchmarked.
- **The thioether channel is not done** - `ms_aminochrome` was still building
  when this was written.  Its geometry optimisation has converged; 7 jobs remain.
- **Aminochrome's own structure was verified** (18 atoms, C=O at 1.2262 and
  1.2425 Ang, clear quinoid alternation, 0 imaginary modes) but has no
  experimental or correlated comparison in this panel.

## Effect on the published Result 4

`Result 4` on the findings page said the futile cycle "has an ignition barrier:
it needs superoxide to already exist."  That is now too strong and has been
revised.  Superoxide is still what drives the net *autoxidation* - the flux, the
O2 consumption, the chain - because O2 itself cannot start it (+9 to +11 uphill).
But the semiquinone itself needs no oxidant to be present; comproportionation
supplies a standing population of it.  Reservoir, not flux.
