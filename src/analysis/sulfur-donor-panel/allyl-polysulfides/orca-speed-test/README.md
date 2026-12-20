# Fair ORCA speed test: diallyl tetrasulfide

**Status: prepared, not measured across both computers.** This is a hardware/OS performance comparison on one real project structure, not a benchmark of ORCA vs PySCF or a third calculation of a barrier.

- Target: archived neutral singlet diallyl tetrasulfide (AA_pair4, 20 atoms, GFN2-xTB/ALPB water archive). Source geometry SHA‑256: `5552cd0aaabcfe2f04a2479c0a0974e01f9ca1e20c45d3553f971ad6cdf95e22`.
- Same exact input: ORCA **ωB97M‑V / def2‑TZVPD / RIJCOSX / def2/J / CPCM water / DEFGRID3 / TightSCF**. This is a fine-grid range-separated hybrid single point on frozen coordinates. The CPCM result is not the earlier ddCOSMO result.
- Match ORCA major/minor/patch versions, one process and one library thread, same input SHA‑256, three fresh directories, no restart orbitals, local storage on both. Finish or pause competing compute before timing. Use AC power on the PC and record the power plan; avoid changes to VM sizing or CPU configuration mid-test. Native Windows versus Linux is a comparison of the two full environments, not CPUs in isolation.
- Compare median and range, accepted final energies within 1e−6 Eh, and SCF cycles. If cycles disagree, investigate before crediting a speedup to hardware. Do not compare the median here against a different basis set, grid, optimized geometry, Hessian or IRC.

Use an already installed, properly licensed same-version ORCA on each machine. See the [official installation and license instructions](https://www.faccts.de/docs/orca/6.1/tutorials/first_steps/install.html). No installer or license is included.

**Windows PowerShell** (substitute your local installation path):
```powershell
python .\benchmark_orca.py --orca "C:\path\to\orca.exe" --label windows-pc
```

**Linux**:
```bash
python3 benchmark_orca.py --orca /path/to/orca --label dot-vm
```

Each run writes a clean `orca.out`; `timing.json` contains versions, input checksum, convergence, energies, SCF iterations and wall-clock measurements.
