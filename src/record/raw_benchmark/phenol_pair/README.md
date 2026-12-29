# Phenol H-transfer pair: the second matched benchmark

`ts_dlpno_npno.out` minus `re_dlpno_npno.out` gives the correlated barrier.

```
re   E(CCSD(T)) = -688.371546254 Eh
ts   E(CCSD(T)) = -688.339446091 Eh
     barrier    =    0.032100163 Eh = 20.143 kcal/mol
```

r²SCAN-3c on the same two geometries gives **8.11** kcal/mol, so the error is
**+12.03 kcal/mol** — larger than the catechol pair's +9.41.

**Added after December 21: the correlated number above is now in doubt.** Two
other methods, ωB97M-V and r²SCAN on ROHF orbitals, put this barrier at 15.65
and 14.98 kcal/mol, 4.5 and 5.2 below the 20.14 reference. Those two checks ran
in the gas phase and the reference used implicit water, so they aren't a clean
match. The size of the +12.03 gap is unsettled until the reference is rerun. See
[the check](../../../analysis/pathway-gap-review/phenol-stacked-hybrid-check.json).

## What this is not

**It is not a full CCSD(T).** It is DLPNO-CCSD(T0)/def2-TZVP. The local
approximation optimized 2,022,784 PNO amplitudes out of 667,164,900
untruncated canonical amplitudes — **0.30%**. The triples are semicanonical
**T0**, not iterative T1 (`grep "T0/T" ts_dlpno_npno.out`). The basis is a
single def2-TZVP with no CBS extrapolation, and F12 was off
(`grep F12 ts_dlpno_npno.out`). Canonical CCSD(T) on 531 basis functions is
not reachable, so the truncation error is **not measured here**.

**It is not matched to the catechol pair.** These two legs ran **NormalPNO**
(TCutPNO 3.33e-07, TCutPairs 1.0e-04); the catechol pair in the parent
directory ran **TightPNO** (1.0e-07, 1.0e-05). The first TightPNO attempt on
this pair died in `orca_mdci_mpi` with a stack buffer overrun partway through
the amplitudes; dropping to NormalPNO cut the amplitude count from 3,906,388
to 2,022,784 and the job completed. **Quote these as two data points, not as a
matched replicate.**

**It is an electronic barrier**, a single point on r²SCAN-3c geometries in
CPCM implicit water, with no ZPE, no thermal correction and no tunneling.

## Geometry provenance

`re.xyz` measures O–H 0.974 Å / H···O 2.042 Å and `pr.xyz` measures
0.991 / 1.741. Those match the **phenol_stacked** conformer in the panel log,
not the `phenol` (0.987/1.757) or `phenol_coplanar` (0.987/1.762) conformers.
That is why the r²SCAN-3c comparison value is 8.11 and not 9.72 or 10.05.
Check it rather than taking it on trust: the distances are in the xyz files.

T1 diagnostics are 0.017528 (re) and 0.018778 (ts) — acceptable for
open-shell species, where the usual flag is ~0.04–0.05, but not small.
