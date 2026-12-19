# Electronic softness along the archived CGA hydrogen-transfer IRC

**Input preparation complete; no softness energies were accepted in this checkpoint.** Both archived IRC trajectory files and the saddle Hessian match their published SHA-256 checksums. There are 49 trajectory geometries plus the separate saddle geometry, all 64 atoms, from the validated neutral-doublet CGA–dopamine semiquinone path. The earlier r²SCAN-3c IRC energies are neutral-doublet energies only; they do not themselves measure softness.

## Pilot before a dense curve

The pilot starts at the archived saddle and one approximately matched H-transfer-coordinate point on each side. The two outer frames are extensions. Geometries are frozen. The path coordinate plotted is the difference in H39–O22 and H39–O52 distances; it is not equal to the mass-weighted IRC arclength. Record both the coordinate and O22–O52 separation. No new IRC is required for this experiment.

At each geometry and with each functional, calculate the neutral doublet and the singlet/triplet of both the +1 cation and −1 anion. Compare the lower converged and physically defensible spin solution per charge. At fixed geometry, define **I = E(N−1) − E(N), A = E(N) − E(N+1), Δ = I−A, S = 1/Δ**. This convention has no factor of two; report Δ alongside its inverse rather than treating a large inverse near zero as physically trustworthy. Do not borrow charged energies from another method or use the Kohn–Sham gap as an interchangeable estimate.

**Matched pilot profile:** ORCA 6.1.1, **bare r²SCAN or ωB97M‑V / def2‑SVPD / RIJCOSX / def2/J / CPCM water / DEFGRID3 / TightSCF**, one process and 950 MB configured MaxCore per process; measured compute load not yet available. Bare r²SCAN is intentional so the basis and setting are identical, rather than comparing the bundled r²SCAN-3c corrections and basis against an unrelated hybrid basis. Continuum cavities and geometry must match; separately test more diffuse basis or alternative grids for the anion, electronic stability and spin. Upper spin multiplicities are only the first test of possible states.

A sign-changing or strongly basis-sensitive attachment energy, apparent unbound/diffuse electron, or an abrupt spin-root change makes the slope uninterpretable as a clean softness change. If a saddle-region difference survives these controls, compare density/spin localization and, where possible, density-swapped energies at the **same** geometries. A softness peak alone does not explain a barrier discrepancy.

The active work disk was close to its guard and a smaller concurrent single point had already hit the scratch threshold. These 64-atom, multi-state jobs have therefore been **staged, not started** pending more scratch or access to a suitable compute host. Do not extrapolate values between the five chosen frames as measured results. Energy outputs can be parsed with collect_softness.py once available.
