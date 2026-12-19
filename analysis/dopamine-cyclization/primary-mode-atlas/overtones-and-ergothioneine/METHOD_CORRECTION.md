# Correction to the earlier ergothioneine calculation

The previous `redox.py` described its results as PBE but did not assign `mf.xc` before the calculation. On the installed PySCF 2.15.1, both `dft.RKS(mol)` and the density-fitted ddCOSMO object report default `xc = 'LDA,VWN'` (checked explicitly). Consequently, the earlier numerical values are **LDA/VWN with the stated basis and continuum**, not PBE. Earlier quantitative method labels and any PBE-specific interpretation are superseded. The calculations themselves did run. Absolute electronic energies confirm that the newly specified PBE implementation was not the previously reported level.

The updated `hybrid_follow.py` sets `mf.xc` explicitly for PBE and PBE0 and checks both using the same basis/continuum and matched spin-polarized GFN2-xTB-relaxed geometries. `corrected_et.py` sets PBE explicitly and records `xc` in the output. The unchanged earlier LDA outputs are retained as provenance, not relabelled as new calculations.
