# Does the conformer choice move the polysulfide contrast?

The audit in `../conformer_sensitivity.csv` reports the **envelope**: every
retained conformer of each species paired with every other, min to max. For
diallyl S4 + methylthiolate that is 256 pairings spanning −7.03 to +1.62
kcal/mol. An envelope is a worst case. It is not an uncertainty, and it should
not be read as one.

`boltzmann_contrast.py` re-weights the **same stored energies** as an ensemble
free energy at 310.15 K,

    A_species = −RT ln Σ_i exp(−E_i / RT)

which captures both the preference for the lower conformers and the entropy of
having several. Run it against the `geom/` directory of
`../Allyl_polysulfides_reproducible.zip`:

    python -I boltzmann_contrast.py <path>/geom

## Result

Full output in `ensemble_vs_minimum.txt`. The headline case:

| | kcal/mol |
|---|---:|
| minimum-energy conformers (as published) | −2.02 |
| ensemble free energy, same data | −2.20 |
| **shift** | **−0.18** |
| audit envelope, for contrast | −7.03 to +1.62 |

Across all twelve chain/nucleophile combinations the shift runs from **−0.62 to
+0.14 kcal/mol**. It is small for a structural reason, not by luck: these are
balanced sulfur shuffles with comparable torsional flexibility on both sides,
so conformational entropy very largely cancels.

**So the −RT ln(n) worry does not survive contact with the data.** The absolute
conformational entropy of a flexible polysulfide is indeed 1–2 kcal/mol, but
the quantity of interest is a difference between two sides that both have it.

## What this does not settle

Each of those ensembles holds **four conformers** — four RDKit ETKDG embeddings
relaxed at GFN2-xTB/ALPB water, retained if converged with unchanged
connectivity. That is a seeding strategy, not a conformer search.

Re-weighting four seeds tells you how those four compare. It cannot tell you
whether a lower minimum was never sampled. For S3 and S4 chains, with three and
four consecutive S–S torsions each having two mirror-image minima near ±90°,
four seeds is plausibly too few.

**Sampling, not weighting, is the open question**, and nothing here closes it.
