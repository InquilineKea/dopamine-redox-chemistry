# A correlated method for the S4 contrast

Until now the five-model comparison for diallyl S4 + methylthiolate had no
method with explicit correlation. PBE, PBE0, Skala, COACH and wB97M-V are rungs
3 and 4; GFN2-xTB is a tight-binding model. A census of every ORCA input and
output in this repository found **no double hybrid had ever been run** — the
`DOUBLE HYBRID` section header appears in none of them, and no double-hybrid
keyword appears in any input. This directory is the first.

## Method

    ! revDSD-PBEP86-D4/2021 def2-TZVPPD def2-TZVPPD/C def2/J RIJCOSX
      CPCM(Water) TightSCF NoAutoStart

ORCA 6.1.1, four processes, MaxCore 2000 MB. Two notes on the choices:

- **def2-TZVPPD, not def2-TZVPP.** `AA_tail3` and `AA_tail4` are anions, and
  the MP2 correlation term of a double hybrid converges badly for anions
  without diffuse functions. TZVPP would have biased exactly the two species
  that carry the charge.
- **The keyword needs its `/2021` suffix.** ORCA 6.1.1 rejects a bare
  `revDSD-PBEP86-D4` as an unrecognized keyword.

Geometries are the archived GFN2-xTB/ALPB(water) structures, unchanged, atom
order preserved — the same ones the five DFT methods were evaluated on, so the
comparison is matched. The published `.xyz` files here are those geometries
reduced from extended-XYZ to four columns; ORCA will not parse the force and
charge columns the original files carry.

CPCM(Water) is ORCA's nearest equivalent to the ddCOSMO water used for the
PBE/Skala/COACH numbers. Not identical: compare balanced contrasts only, never
absolute energies across the two solvent models.

## Result

Contrast = (AA_Me1 + AA_tail4) − (AA_Me2 + AA_tail3):

| method | kcal/mol |
|---|---:|
| GFN2-xTB | −2.02 |
| PBE0 | +1.42 |
| five-DFT span | +1.07 to +2.31 |
| **revDSD-PBEP86-D4/2021** | **+2.21** |

The correlated method **sides with the five DFT methods and against xTB**, and
lands inside their span rather than outside it. All four SCFs converged, all
four printed the `DOUBLE HYBRID` block, and MP2 correlation energies run −0.46
to −0.64 Eh. Basis functions 335 / 386 / 349 / 400; wall times 41.5, 48.5,
40.4 and 55.6 s, 3 min 7 s for the batch.

## What this does and does not settle

**Settles:** the sign disagreement with xTB is not an artifact of staying on
rungs 3 and 4. A method with explicit correlation, and with diffuse functions
on the anions, reproduces it.

**Does not settle:** this is a sixth single point on the *same* geometry. It is
a sixth vote on the energy axis and a zeroth test of the structure. The open
question for this contrast remains whether four ETKDG seeds found the global
minimum of `AA_Me1` and `AA_Me2`, which the wider conformer scout in
`../local-conformer-ts-pilot/` did not re-sample. A more accurate functional
evaluated on the wrong conformer is a more accurate answer to the wrong
question.

Not a barrier, not a rate, and not a claim about protection in a cell.
