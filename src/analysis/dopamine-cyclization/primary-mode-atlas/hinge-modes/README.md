# Hinge, in-and-out, and collective motion

[Computed overtones and the two-mode test of the hinge resonance](../overtones-and-ergothioneine/).

![End-on and edge-on examples of all four motions](motion-preview.jpg)

[Watch the 18-second reel](hinge-and-in-out-modes.mp4)

| Clip | What to look for |
|---|---|
| [08 · Side-chain hinge](08-side-chain-hinge.mp4) | **171.1 cm⁻¹**, dopamine. The C3–C2–C1 angle opens and closes as the tail swings. This is one low-frequency mode with a strong thermally scaled projection onto that angle, not the sole hinge motion. |
| [09 · Ring out of plane](09-ring-out-of-plane.mp4) | **746.4 cm⁻¹**, dopaminequinone. Watch the edge view: different ring atoms move above and below the plane. Selected by maximum deformation after projecting out a translating/tilting plane. |
| [10 · Ring breathing](10-ring-breathing.mp4) | **684.1 cm⁻¹**, dopaminequinone. Watch from above as the ring radius grows and shrinks. Chosen by the strongest in-plane radial projection; it is not a perfectly symmetric breathing mode. |
| [11 · Coupled water motion](11-coupled-water-motion.mp4) | **89.1 cm⁻¹**, the saved first-relay trial cluster with two explicit waters. The mass-weighted mode share is **34.6% solute, 29.8% water 1, 35.6% water 2**. That is the squared norm of the eigenvector on each fragment, not energy share or a rate. It is a real cluster vibration, distinct from the **89.5i cm⁻¹** ring-closure instability in a different structure. |

A normal mode is **one motion pattern**, not one atom moving. In the harmonic model all of its arrows scale with the same coordinate, even when different atoms or whole molecular fragments move in opposite spatial directions. Modes extending across several molecules require those molecules to be included in the same coupled Hessian. The trial solute–water example is not evidence for a validated proton-transfer saddle.

## Where are the harmonics?

The [spectral-gap plot](../spectral-gaps/) has one fundamental wavenumber per real normal mode. In the harmonic approximation a single quantum mode has equally spaced levels, so a two-quantum step is at twice the fundamental energy; for example, 2 × the **1646.2 cm⁻¹** carbonyl fundamental is **3292.4 cm⁻¹**. That position is an illustration, **not a predicted peak**. A purely harmonic oscillator with a linear dipole gives only fundamental IR transitions from its ground state. Real spectra can show overtone and combination peaks due to anharmonicity and/or nonlinear spectroscopic response. The H–stretch lines already in the plot are **different normal modes**, not multiples of the carbonyl vibration. The imaginary ring-closing mode has no bound harmonic ladder at that geometry and is not a spectral line.

All clips use saved GFN2-xTB/ALPB-water Hessians. Playback speed and displacements are rescaled for clarity, not observed oscillation speeds or amplitudes. [Selection and provenance](selection.json) · [Renderer](render_hinge_modes.py) · [Reproducible inputs](../../pathways-and-hessians/).
