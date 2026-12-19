# Skala pathway expansion | first checkpoint

The completed [onion fragment benchmark](../sulfur-donor-panel/allium-rss/glutathione/hybrid-benchmark/) was extended to archived allyl and n-propyl polysulfides, S₈, reactive sulfur donor fragments, and dopamine oxidation/cyclization snapshots. The input inventory contains 122 geometry/charge/spin combinations, not 122 accepted results. This checkpoint records the converged subset available at publication.

**First matched branch result:** For the diallyl trisulfide + methylthiolate model, carbon-substitution products lie **1.36 kcal/mol below** the terminal-sulfur-substitution products at **Skala 1.1 rev1 + D3 / 6-31+G / ddCOSMO water** on the same archived GFN2-xTB/ALPB-water geometries. The matched prior contrasts were −1.11 at PBE and −5.13 at GFN2-xTB. Common starting reactants cancel in this balanced endpoint contrast. That does not establish which branch is faster or favored in an experiment.

![Skala first polysulfide contrast](skala_expansion.png)

Dopamine: the initial neutral dopamine-o-quinone (DOQ) and ring-closure-candidate SCFs hit their time caps from the default starting density. A seeded retry is queued; the provisional iteration numbers are excluded. The candidate is from the archived xTB calculation, not a Skala stationary point. Snapshot energies alone cannot validate an imaginary mode, an IRC, an oxidation rate, or a biological effect. Selenium needs a separate, basis-matched comparison because this 6-31+G library does not supply its basis.

[Completed electronic-energy records](scores.csv) · [Balanced comparisons](contrasts.csv) · [Summary code](broad_summary.py) · [Plot code](broad_plot.py)
