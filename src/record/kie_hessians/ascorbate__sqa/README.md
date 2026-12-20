# Hessians for an ascorbate KIE: `ascorbate__sqa`

Exported 2026-12-18 from the workstation that ran them, in response to the
request in [`KIE_REUSE.md`](../../../KIE_REUSE.md).  These are the raw ORCA
Hessian matrices, not summaries.

| file | what it is |
|---|---|
| `r2_re_freq.hess` | reactant complex, raw Hessian |
| `r2_ts_freq.hess` | saddle, raw Hessian |
| `r2_re_freq.out` / `r2_ts_freq.out` | the ORCA jobs that produced them |
| `reactant_complex.xyz` / `saddle.xyz` | geometries, 0-based index in the comment column |

## The number you asked for

**The transferring hydrogen is atom index 18.**

**This is 0-based**, the convention of the `$atoms` block in the `.hess` file
itself, so it is the **19th** atom if you count from one.  Getting this wrong is
silent - you would get a KIE for the wrong nucleus rather than an error - so
check it against `saddle.xyz`, where the comment column carries the same index.

The ordering is **identical in both files**, verified element by element, so
index 18 is the same hydrogen in the reactant complex and at the saddle.

How it was identified, so you can re-derive it rather than trust it: the saddle
has exactly one imaginary mode, at **-1042.53 cm-1**, and atom 18 carries
**13.3x** the displacement of the next-largest atom in that mode.  It is not
ambiguous.  At the saddle that hydrogen sits between **O19 at 1.170 Ang** and
**O9 at 1.234 Ang** - a near-symmetric O...H...O transfer, which is what a
hydrogen-atom-transfer saddle should look like.

## Both files check out

| | reactant complex | saddle |
|---|---|---|
| atoms | 31 | 31 |
| modes | 93 | 93 |
| imaginary modes | **0** (a true minimum) | **1** (a true first-order saddle) |
| electronic energy, Eh | -1065.835076740366 | -1065.830022021731 |

Level: `UKS r2SCAN-3c CPCM(Water) TightSCF Freq`, **charge -2**.  Both jobs
terminated normally.  The barrier between them is **3.17 kcal/mol** electronic,
relative to the reactant complex rather than to separated reactants.

## Read this before you publish a number from these

**These Hessians are from the method this repository's main result impeaches.**
Self-consistent r2SCAN-3c underestimated a catechol HAT barrier by 9.41 kcal/mol
against DLPNO-CCSD(T), and the failure is density-driven and specific to this
kind of transfer - see [`FINDINGS.md`](../../../FINDINGS.md) section 1.  Two
consequences for a KIE built on these files:

- The 3.17 kcal/mol barrier is very likely too low, perhaps badly.  Do not quote
  it as a barrier height.
- A KIE depends on the curvature and the imaginary frequency rather than the
  barrier height, so it is **less** exposed than the barrier is - but not immune,
  because the saddle *geometry* is also r2SCAN-3c's, and the evidence is that
  this functional mislocates saddles in this reaction family.  The -1042.53 cm-1
  imaginary frequency sets the tunnelling correction directly.

So: a KIE from these is worth computing and worth reporting **as an r2SCAN-3c
KIE**, with that caveat attached.  It is not a prediction to compare against
experiment without one.

Also note the charge: this is the **-2** channel, roughly 6.7 kcal/mol above the
physiological one, so it is not the pH 7.4 reaction.

Nothing was recomputed to produce this export; these are the original files.
