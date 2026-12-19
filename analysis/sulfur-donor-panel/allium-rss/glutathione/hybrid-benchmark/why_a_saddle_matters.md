# A downhill reaction can still get stuck

A product-energy calculation tells you where the chemistry could end up. It doesn't tell you how it gets there. In our glutathione–Allium sulfur calculations, that distinction mattered more than the product rankings.

Think of two valleys connected by a mountain pass. The pass is a maximum along the crossing direction, but a minimum if you move sideways. A molecular **first-order saddle** is the same idea in many more dimensions: the energy gradient vanishes, and there is exactly one negative-curvature normal mode, and moving either way along it lowers the energy to second order. The mass-weighted Hessian marks that motion with one imaginary vibrational frequency. Animate its eigenvector and you can see whether the important motion is glutathione sulfur approaching, an existing S–S bond stretching, a proton moving, or several of those at once. Then follow the intrinsic reaction coordinate (IRC) in both directions and check that it actually joins the intended reactant and product basins. The movie alone is not that check.

![Illustrative first-order saddle with orthogonal slices](saddle_energy_landscape.png)

*An analytic teaching model, not the calculated sulfur reaction; the actual archived paths are shown separately.*

## What we found, and what we didn’t

Our archived seven-image **GFN2-xTB / ALPB water** paths used full glutathione thiolate, no explicit buffer, and reported electronic energy relative to the encounter complex. The Z-onion path's highest image was its product endpoint, **+11.36 kcal/mol**. That number is not an activation barrier. Allicin showed an interior peak, but the maximum projected force was **0.271 eV/Å** and the path didn't converge. Neither is a verified saddle. This does not overturn the experimental observation of a glutathione–allyl disulfide product from allicin; it means our calculation has not yet pinned down how that product forms.

The next discriminating calculation is to resolve both S–S bond changes and, for any proposed proton-assisted mechanism, model the proton donor and acceptor explicitly and keep atom and charge balance. A single-point hybrid DFT rescore can tell us which electronic-energy trends survive a model change, but cannot by itself verify the saddle. Even a verified electronic saddle gives an electronic barrier on that model's surface, not a solution activation free energy, a rate, or proof of detoxification.

![The two archived sulfur-transfer path attempts](sulfur_paths_not_saddles.png)

**Sources:** [Archived calculations and inputs](https://github.com/InquilineKea/leukoaminochrome-hat-panel/tree/1d357cd50df6dc0fbbf3b79f569ddc5deac542c4/analysis/sulfur-donor-panel/allium-rss/glutathione) · [Allicin–glutathione product experiment](https://pubmed.ncbi.nlm.nih.gov/11118647/) · [Climbing-image NEB](https://doi.org/10.1063/1.1329672)
