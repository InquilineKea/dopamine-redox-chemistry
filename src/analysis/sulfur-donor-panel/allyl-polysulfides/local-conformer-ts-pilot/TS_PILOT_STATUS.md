# Atom-mapped sulfur substitution pilot: no verified saddle or IRC

Reactant: methylthiolate plus diallyl disulfide. Product: methyl/allyl disulfide plus allylthiolate. The charge was −1 and multiplicity 1 throughout. The mapped reactive sulfur atoms are recorded in the manifest. This is a small sulfur-substitution model, not a dopamine trapping pathway.

**ORCA 6.1.1 native GFN2-xTB in gas**, five NEB images, one process, 250 MB configured MaxCore. No DFT integration grid. The starting reactant and product were constructed encounter seeds, not stationary minima. The NEB-TS run was stopped by the disk guard at **168.5 s** (sampled process-group RSS **294.64 MiB**, job scratch **23.19 MiB**, total work-disk headroom dropped to **1190 MiB** across concurrent jobs). The image maxima are not characterized barriers.

In separate native GFN2-xTB gas optimizations, the product optimization met its convergence test but the reactant reached its iteration limit. Both tentative final structures had two similar short reactive S···S separations, so the jobs do not establish distinct reactant and product basins. Do not launch IRC from this pilot. A defensible next test would characterize a common constrained encounter in a matched solvent model and verify connectivity and a single appropriate negative mode before tracing either direction.
