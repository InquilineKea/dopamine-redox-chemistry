"""Antioxidant H-transfer panel, version 2: the validated protocol.

Extends run_panel.py (whose finished jobs are reused, never rerun) with:
  1. r2SCAN-3c frequencies at every TS and minimum; exactly one imaginary mode
     at the TS, and its eigenvector must be the O_d -> H -> O_a transfer.
     Connectivity: downhill optimizations from +/- displacements along that
     eigenvector must end on opposite sides (reactant and product complexes).
  2. Catechol self-exchange as a symmetry / energy-consistency test (analysis).
  3. Catechol and phenol rerun from explicit coplanar and pi-stacked starts
     (HAT-like vs PCET-like transition structures).
  4. Both hybrid SCF initializations at each TS, with stability, <S2>, spin
     and charge per fragment (analysis), plus gas-phase twins.
  5. Separated monomers (opt + freq) so barriers can be given relative to the
     encounter complex and to separated reactants; gas-phase single points so
     solvation is separated from the electronic barrier; ZPE and thermal terms
     at 310.15 K from the r2SCAN-3c Hessians.
  6. Matched density-corrected pairs: r2SCAN-3c vs r2SCAN-3c@ROHF (same basis,
     grid, CPCM, D4, gCP) and r2SCAN/def2-SVP vs r2SCAN/def2-SVP@ROHF.
  8. DLPNO-CCSD(T)/def2-TZVP TightPNO benchmark of the smallest validated reaction, with
     T1 diagnostics and largest amplitudes for single-reference checks.  The (T) triples
     were dropped on 2026-12-16: see dlpno() for why.
  9. Nothing is deleted: outputs, .hess, .xyz and .gbw files all stay.
(7 - correction models with leave-one-donor-out - is done in analyze_panel.py.)

Each ORCA job: 4 MPI processes, BelowNormal priority. DLPNO jobs: %maxcore 2500
(<= 10 GB); everything else %maxcore 2000.
"""
import re
import subprocess
import time
from pathlib import Path

import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem, rdMolTransforms

import run_panel as P
from run_panel import (HERE, HEAD, SVP, log, done, text, energy, read_xyz, write_xyz,
                       ts_guesses, xtb_relax, xtb_ts, r2_opt, sp, rot_axis)

TEMP = 310.15
DONORS = dict(P.DONORS)
P.LOG = HERE / "run_panel.log"

# H acceptors: SMILES of the closed-shell product (H on the mapped O:2), charge,
# monomer names (radical acceptor, closed-shell product).
ACCEPTORS = {
    "sq":   ("[OH:2]c1ccccc1O", 0, "sq", "catechol"),                      # neutral o-benzosemiquinone
    "sqa":  ("[OH:2]c1ccccc1[O-]", -1, "sqa", "catecholate"),              # o-semiquinone radical anion (pH 7.4 form)
    "lac":  ("[OH:2]c1cc2CCNc2cc1O", 0, "lac_sq", "leukoaminochrome"),     # leukoaminochrome o-semiquinone, 5-O radical
    "laca": ("[OH:2]c1cc2CCNc2cc1[O-]", -1, "lac_sqa", "leukoaminochrome_anion"),  # its radical anion
    "daz":  ("[OH:2]c1cc(CC[NH3+])ccc1[O-]", 0, "da_sqz", "dopamine_catecholate_zw"),  # dopamine o-semiquinone, NH3+ zwitterion (pH 7.4), H to 3-O
}
# ascorbate monoanion (3-O deprotonated, pKa 4.1); the 2-OH H is transferred -> ascorbyl radical anion
DONORS["ascorbate"] = "OC[C@H](O)[C@H]1OC(=O)C([OH:1])=C1[O-]"
DONOR_Q = {"ascorbate": -1}
Q = 0          # total charge of the system being computed (set per variant / monomer)
NACC = 13      # atoms in the radical acceptor block at the end of each complex


# Day mode (user request: keep the PC responsive). 08:00-22:59 local: DFT/xTB jobs use 4 cores instead of 8
# and no DLPNO job is started; DLPNO benchmarks (12.8 GB) start only between 23:00 and 04:59.
DAY_START, DAY_END = 8, 23
PENDING_DLPNO = []


def daytime():
    return DAY_START <= time.localtime().tm_hour < DAY_END


def dlpno_window():
    h = time.localtime().tm_hour
    return h >= 23 or h < 5


def run(d, name, inp):
    """P.run with the current total charge written into the coordinate line; 4 cores during the day."""
    if Q:
        inp = inp.replace("* xyzfile 0 ", f"* xyzfile {Q} ")
    if daytime() and not P.done(d, name):
        inp = inp.replace(f"%pal nprocs {P.NPROC} end", "%pal nprocs 4 end")
    return P.run(d, name, inp)


def benchmark_at_night(base):
    if dlpno_window():
        benchmark(base)
    elif base not in PENDING_DLPNO:
        PENDING_DLPNO.append(base)
        log(f"benchmark {base}: deferred to the night window (23:00-05:00)")


def night_work():
    """Between reactions: run deferred DLPNO benchmarks once inside the night window."""
    for base in list(PENDING_DLPNO):
        if not dlpno_window():
            return
        try:
            benchmark(base)
        except Exception as e:
            log(f"benchmark {base}: ERROR {type(e).__name__}: {e}")
        PENDING_DLPNO.remove(base)


def n_acc_atoms(smi):
    return Chem.AddHs(Chem.MolFromSmiles(smi)).GetNumAtoms() - 1


# ---------------------------------------------------------------- building blocks
def monomer2(smiles, mapno, oh_dihedral=180.0, toward_anion=False):
    """Monomer with ring OH groups H-bonded to the mapped O; the mapped O-H gets oh_dihedral.
    Returns sym, xyz, O index, H index, ring heavy-atom indices."""
    m = Chem.AddHs(Chem.MolFromSmiles(smiles))
    AllChem.EmbedMolecule(m, randomSeed=7)
    AllChem.MMFFOptimizeMolecule(m)
    conf = m.GetConformer()
    od = next(a for a in m.GetAtoms() if a.GetAtomMapNum() == mapno)
    cd = next(a for a in od.GetNeighbors() if a.GetSymbol() == "C")
    hd = next(a for a in od.GetNeighbors() if a.GetSymbol() == "H")
    rings = [r for r in m.GetRingInfo().AtomRings() if cd.GetIdx() in r]
    ring = next((r for r in rings if len(r) == 6 and all(m.GetAtomWithIdx(i).GetIsAromatic() for i in r)),
                rings[0] if rings else ())
    first = None
    for cn in cd.GetNeighbors():
        if cn.GetIdx() not in ring:
            continue
        for oo in cn.GetNeighbors():
            if oo.GetSymbol() == "O" and oo.GetIdx() != od.GetIdx():
                ho = [a for a in oo.GetNeighbors() if a.GetSymbol() == "H"]
                if not ho:
                    continue
                ang = 0.0 if first is None else 180.0
                first = first or cn
                rdMolTransforms.SetDihedralDeg(conf, ho[0].GetIdx(), oo.GetIdx(), cn.GetIdx(), cd.GetIdx(), ang)
    on = P.o_neighbour(cd, od)
    ref = first or on or next(a for a in cd.GetNeighbors() if a.GetIdx() in ring)
    if toward_anion and first is None and on is not None:
        oh_dihedral = 0.0      # monomer start: O-H donates an intramolecular H-bond to the O(-) / C=O neighbour
    rdMolTransforms.SetDihedralDeg(conf, hd.GetIdx(), od.GetIdx(), cd.GetIdx(), ref.GetIdx(), oh_dihedral)
    return ([a.GetSymbol() for a in m.GetAtoms()], np.array(conf.GetPositions()),
            od.GetIdx(), hd.GetIdx(), list(ring))


def local_frame(xyz, o, h, ring):
    e1 = xyz[h] - xyz[o]
    e1 /= np.linalg.norm(e1)
    r = xyz[ring].mean(axis=0) - xyz[o]
    e2 = r - np.dot(r, e1) * e1
    e2 /= np.linalg.norm(e2)
    return np.column_stack([e1, e2, np.cross(e1, e2)])


def framed_guesses(dsmi, mode):
    """coplanar: both O-H in the ring planes, rings anti in one plane (HAT-like start).
    stacked: both O-H perpendicular to the rings, rings face to face (PCET-like start)."""
    dih = 180.0 if mode == "coplanar" else 90.0
    ds, dx, od, hd, dring = monomer2(dsmi, 1, dih)
    as_, ax, oa, ha, aring = monomer2(P.ACCEPTOR, 2, dih)
    Fd = local_frame(dx, od, hd, dring)
    Fa = local_frame(ax, oa, ha, aring)
    e1 = Fd[:, 0]
    dx = dx - dx[od]
    dx[hd] = 1.225 * e1
    out = []
    for k, theta in enumerate((0,) if mode == "coplanar" else (0, 60)):
        e2t = rot_axis(e1, np.radians(theta)) @ (-Fd[:, 1] if mode == "coplanar" else Fd[:, 1])
        Ft = np.column_stack([-e1, e2t, np.cross(-e1, e2t)])
        M = Ft @ Fa.T
        a = (ax - ax[oa]) @ M.T + 2.45 * e1
        keep = [i for i in range(len(as_)) if i != ha]
        sym = ds + [as_[i] for i in keep]
        xyz = np.vstack([dx, a[keep]])
        out.append((k, theta, sym, xyz, od, hd, len(ds) + keep.index(oa)))
    return out


def ring_sets(sym, xyz, nd):
    """Six-membered carbon rings of the donor (atoms < nd) and acceptor, by distance graph."""
    C = [i for i, s in enumerate(sym) if s == "C"]
    adj = {i: [j for j in C if j != i and np.linalg.norm(xyz[i] - xyz[j]) < 1.6] for i in C}
    rings = set()
    def dfs(path):
        if len(path) == 6:
            if path[0] in adj[path[-1]]:
                rings.add(frozenset(path))
            return
        for n in adj[path[-1]]:
            if n not in path and n > path[0]:
                dfs(path + [n])
    for c in C:
        dfs([c])
    rd = [sorted(r) for r in rings if max(r) < nd]
    ra = [sorted(r) for r in rings if min(r) >= nd]
    return rd, ra


def descriptors(sym, xyz, od, h, oa, nd):
    """O...O, O-H distances, O-H-O angle, inter-ring angle and centroid distance."""
    d = lambda i, j: float(np.linalg.norm(xyz[i] - xyz[j]))
    v1, v2 = xyz[od] - xyz[h], xyz[oa] - xyz[h]
    out = {"OO": d(od, oa), "OdH": d(od, h), "HOa": d(h, oa),
           "OHO": float(np.degrees(np.arccos(np.dot(v1, v2) / np.linalg.norm(v1) / np.linalg.norm(v2))))}
    rd, ra = ring_sets(sym, xyz, nd)
    # aromatic ring that carries the transferring O on each side
    def pick(rs, o):
        return min(rs, key=lambda r: min(d(o, i) for i in r)) if rs else None
    r1, r2 = pick(rd, od), pick(ra, oa)
    if r1 and r2:
        def normal(r):
            p = xyz[r] - xyz[r].mean(axis=0)
            return np.linalg.svd(p)[2][2]
        n1, n2 = normal(r1), normal(r2)
        c = abs(float(np.dot(n1, n2)))
        dc = xyz[r2].mean(axis=0) - xyz[r1].mean(axis=0)
        perp = abs(float(np.dot(dc, n1)))
        out["ring_angle"] = float(np.degrees(np.arccos(min(1.0, c))))
        out["centroid_dist"] = float(np.linalg.norm(dc))
        out["ring_perp_sep"] = perp
        out["ring_lateral_offset"] = float(np.sqrt(max(0.0, out["centroid_dist"] ** 2 - perp ** 2)))
        if out["ring_angle"] < 40 and perp > 2.0 and out["ring_lateral_offset"] < 4.0:
            out["class"] = "stacked"
        elif out["ring_angle"] < 40 and perp < 1.5:
            out["class"] = "coplanar"
        else:
            out["class"] = "tilted"
    return out


def read_hess_modes(path):
    """Frequencies (cm-1) and Cartesian normal modes (3N x 3N, columns) from an ORCA .hess."""
    lines = path.read_text().splitlines()
    i = lines.index("$vibrational_frequencies")
    n = int(lines[i + 1])
    freqs = np.array([float(lines[i + 2 + k].split()[1]) for k in range(n)])
    j = lines.index("$normal_modes")
    nr, nc = map(int, lines[j + 1].split())
    modes = np.zeros((nr, nc))
    k = j + 2
    while k < len(lines) and lines[k].strip() and not lines[k].startswith(("$", "#")):
        cols = [int(c) for c in lines[k].split()]
        for r in range(nr):
            vals = lines[k + 1 + r].split()[1:]
            for c, v in zip(cols, vals):
                modes[r, c] = float(v)
        k += 1 + nr
    return freqs, modes


def check_ts_mode(d, od, h, oa, stage="r2_ts"):
    """Validate the imaginary mode of <stage>_freq; returns (ok, info, displacement vector, soft modes)."""
    t = text(d / f"{stage}_freq.out")
    nimag = len(re.findall(r"\*\*\*imaginary mode\*\*\*", t.split("VIBRATIONAL FREQUENCIES")[-1]))
    freqs, modes = read_hess_modes(d / f"{stage}_freq.hess")
    neg = [i for i, f in enumerate(freqs) if f < 0]
    if not neg:
        return False, {"nimag": nimag}, None, []
    i = min(neg, key=lambda k: freqs[k])
    v = modes[:, i].reshape(-1, 3)
    _, xyz = read_xyz(d / "ts.xyz")
    axis = (xyz[oa] - xyz[od]) / np.linalg.norm(xyz[oa] - xyz[od])
    h_frac = float(np.sum(v[h] ** 2) / np.sum(v ** 2))
    cos_axis = float(np.dot(v[h], axis) / np.linalg.norm(v[h]))
    info = {"nimag": nimag, "imag_freq": float(freqs[i]), "H_fraction": h_frac, "cos_H_vs_OO": cos_axis,
            "other_imag": [float(freqs[k]) for k in neg if k != i]}
    info["stage"] = stage
    soft = [modes[:, k].reshape(-1, 3) for k in neg if k != i]
    info["main_mode_ok"] = h_frac > 0.5 and abs(cos_axis) > 0.7
    ok = nimag == 1 and info["main_mode_ok"]
    return ok, info, v, soft


def soft_imag(stage_out, hess):
    """Imaginary modes of a minimum: list of (freq, vector)."""
    freqs, modes = read_hess_modes(hess)
    return [(float(f), modes[:, k].reshape(-1, 3)) for k, f in enumerate(freqs) if f < 0]


def nudge(xyz, vec, amp=0.1):
    """Displace along a mode so the largest atomic move is <amp> A."""
    return xyz + amp * vec / np.max(np.linalg.norm(vec, axis=1))


def freq_inp(geo, gbw, grid=""):
    return (f"! UKS r2SCAN-3c CPCM(Water) TightSCF Freq MORead{grid}\n{HEAD}%moinp \"{gbw}\"\n"
            f"%freq Temp {TEMP} end\n* xyzfile 0 2 {geo}\n")


def r3c_sp(geo, gbw, mult=2, gas=False, dc=False, hirsh=True):
    kw = "! UKS r2SCAN-3c" + ("" if gas else " CPCM(Water)") + ("" if dc else " TightSCF") + (" Hirshfeld" if hirsh and not dc else "")
    scf = "%scf\n  MaxIter 1\n  ConvForced false\nend\n" if dc else "%scf\n  MaxIter 300\nend\n"
    return f"{kw} MORead\n{HEAD}%moinp \"{gbw}\"\n{scf}* xyzfile 0 {mult} {geo}\n"


def ref_hf(geo, basis, mult=2):
    ref = "RHF" if mult == 1 else "ROHF"      # ROHF for any open shell: doublet or triplet
    return f"! {ref} {basis} def2/J RIJCOSX CPCM(Water) TightSCF\n{HEAD}%scf\n  MaxIter 500\nend\n* xyzfile 0 {mult} {geo}\n"


def svp_sp(method, geo, mult=2, moinp=None, stab=False, dc=False, gas=False):
    s = sp(method, geo, moinp=moinp, stab=stab, dc=dc)
    if mult != 2:
        s = s.replace("* xyzfile 0 2", f"* xyzfile 0 {mult}")
    if mult == 1:
        s = s.replace("! ROHF", "! RHF")
    if gas:
        s = s.replace(" CPCM(Water)", "")
    return s


def dlpno(geo, mult, nprocs=2, maxcore=6400, triples=True):
    """DLPNO-CCSD(T) at 2 x 6400 MB, restored on 2026-12-16 once the triples actually finished.

    (T) was dropped earlier that day after three out-of-memory failures, on the reading that
    the triples were unaffordable here.  That reading was wrong: the 2 x 6400 MB reactant run
    completed normally in 8 h 03 min with the triples included, and the three failures were
    all at SMALLER per-process memory (8 x 1600 and 4 x 3200 MB), not at a wall intrinsic to
    the method.  ORCA reserves the triples memory during the PNO setup, BEFORE the CCSD
    iterations, which is why those runs contain no coupled-cluster energy at all.

    (T) is kept because it is the correction that decides the benchmark.  It is -83.6
    kcal/mol at the reactant in absolute terms and does not cancel against the saddle -
    triples corrections grow where correlation is strongest, and a stretched O-H...O
    three-centre arrangement is such a place - so a CCSD barrier and a CCSD(T) barrier can
    differ by several kcal/mol.  That is the same magnitude as the +5.5 (self-consistent
    r2SCAN-3c) vs +14.2 (r2SCAN-3c@ROHF) disagreement this benchmark exists to settle, so a
    CCSD-only barrier would not settle it.  The reactant output carries both E(CCSD) and
    E(CCSD(T)), so whichever level the saddle ends up at, the barrier can be formed from
    matched energies.

    triples=False gives plain DLPNO-CCSD; dlpno_job uses it as the graceful fallback so that
    a triples-memory failure still yields a correlated barrier and a T1 diagnostic rather
    than nothing at all."""
    ref = "UHF" if mult == 2 else "RHF"
    method = "DLPNO-CCSD(T)" if triples else "DLPNO-CCSD"
    # UseFullLMP2Guess, added 2026-12-17.  ORCA itself warns in every open-shell run here:
    #   "Unrestricted DLPNO-CCSD(T0/T) with FullLMP2-Guess requested.  ===> Be aware to set
    #    UseFullLMP2Guess to false for the corresponding closed shell calculations.  Note that
    #    UseFullLMP2Guess is done by default only for TightPNO closed shell calculations."
    # Until now the driver set it nowhere, so catechol_dlpno (RHF, TightPNO) used the guess
    # while ts_dlpno and re_dlpno (UHF) did not, making any barrier that mixes the monomer with
    # the complexes inconsistent.  The headline 14.88 kcal/mol barrier is unaffected: it is
    # ts_dlpno minus re_dlpno, both open shell.  Separated-monomer quantities were affected.
    # The flag is set ONLY on closed-shell jobs, because open shell never takes the guess here;
    # setting it on UHF would be a no-op at best and confusing at worst.  Verified by the
    # Antigravity audit and confirmed against the raw outputs before changing anything.
    mdci = "" if mult == 2 else "%mdci\n  UseFullLMP2Guess false\nend\n"
    return (f"! {ref} {method} def2-TZVP def2-TZVP/C def2/J RIJCOSX CPCM(Water) TightSCF TightPNO NoAutoStart\n"
            f"%pal nprocs {nprocs} end\n%maxcore {maxcore}\n"
            + mdci
            + f"%scf\n  MaxIter 500\n"
            + ("  STABPerform true\n  STABRestartUHFifUnstable true\n" if mult == 2 else "")
            + f"end\n* xyzfile 0 {mult} {geo}\n")


def _fail_tag(nprocs, maxcore, triples):
    """Name of the preserved-failure file for one DLPNO setting.

    The (T) flag is part of the tag so that the CCSD-only fallback at 4 x 3200 MB cannot
    overwrite re_dlpno_fail_np4_mc3200.out, which is the (T) attempt at the same split."""
    return f"np{nprocs}_mc{maxcore}" + ("" if triples else "_noT")


def dlpno_job(b, name, geo, mult):
    """Run a DLPNO job, keeping any earlier failed output; drop (T) if the triples do not fit.

    The chain is CCSD(T) at 2 x 6400 MB, then plain CCSD at 4 x 3200 MB.  The fallback exists
    because the triples memory is reserved during the PNO setup, before CCSD runs: if it does
    not fit, the job dies with no energy and no T1 diagnostic at all.  Falling back to CCSD
    still yields a correlated barrier (matched against the reactant's E(CCSD), which is in the
    same output as its E(CCSD(T))) and still yields T1 and <S**2>(linearized), both of which
    come out of the CCSD step."""
    import shutil
    t = ""
    for nprocs, maxcore, triples in ((2, 6400, True), (4, 3200, False)):
        out = b / f"{name}.out"
        if out.exists() and not done(b, name):
            inp = text(b / f"{name}.inp")
            tag = re.search(r"%pal nprocs (\d+) end\s*%maxcore (\d+)", inp)
            keep = b / (f"{name}_fail_{_fail_tag(int(tag.group(1)), int(tag.group(2)), 'DLPNO-CCSD(T)' in inp)}.out"
                        if tag else f"{name}_fail.out")
            if not keep.exists():
                shutil.copy(out, keep)
        # Skip a setting already known to have failed, in this call or in an earlier driver
        # run: the preserved-failure file is the record that survives a restart.
        if not done(b, name) and (b / f"{name}_fail_{_fail_tag(nprocs, maxcore, triples)}.out").exists():
            continue
        stale = b / f"stale_{name}_before_np{nprocs}"
        leftovers = [f for f in b.glob(f"{name}.*") if f.suffix not in (".out", ".inp")]
        if leftovers and not done(b, name):
            stale.mkdir(exist_ok=True)       # crashed-run scratch (.gbw, .tmp): moved aside, never deleted
            for f in leftovers:
                f.rename(stale / f.name)
        t = run(b, name, dlpno(geo, mult, nprocs, maxcore, triples))
        if done(b, name):
            return t
        # ORCA reports running out of memory with two different wordings, from two different
        # places, and the fallback must catch both:
        #   "not enough memory ..."  - qcmem during the PNO SETUP, reserving the triples buffers
        #                              before CCSD begins, so the output has no correlated energy
        #   "OUT OF MEMORY ERROR!"   - qcmem inside MDCI, at the triples themselves, AFTER the
        #                              CCSD iterations have converged, so E(CORR) and T1 survive
        # Only the first was tested until 2026-12-17, so catechol_dlpno - which died the second
        # way, 34.3 min in, immediately after "Number of Triples that are to be computed" - was
        # logged as "not a memory problem" and never got the CCSD-only retry that would have
        # finished it.  Dropping (T) is precisely the remedy for an OOM at the triples stage.
        if not any(m in t for m in ("not enough memory", "OUT OF MEMORY ERROR")):
            log(f"{b.name}/{name}: DLPNO failed (not a memory problem), see output")
            return t
        log(f"{b.name}/{name}: DLPNO{'(T)' if triples else ''} out of memory with "
            f"{nprocs} x {maxcore} MB; falling back to plain DLPNO-CCSD at 4 x 3200 MB")
    return t


def stab_fallback(d, name, mk):
    """Run a single point with stability analysis; mk(stab) builds the input.

    The analysis goes through ORCA's LEANSCF module, which diverges for a weakly bound anion
    such as O2.- (every stab job on superoxide crashed there while the plain SCF converged).
    The retry keeps the failed output and writes the usable energy to <name>_nostab, so nothing
    is overwritten and the analysis can tell the two apart.  A simple pi* doublet has no
    plausible broken-symmetry instability, so dropping the check costs little there.
    """
    t = run(d, name, mk(True))
    if done(d, name):
        return t
    if "LEANSCF" in t or "Convergence failure" in t:
        log(f"{d.name}/{name}: stability analysis diverged (LEANSCF); repeating the single point without it")
        return run(d, f"{name}_nostab", mk(False))
    return t


def opt_ok(t):
    return "THE OPTIMIZATION HAS CONVERGED" in t


# ---------------------------------------------------------------- single points shared by complexes and monomers
def single_points(d, g, mult, stab_wb=False, wb_from=None, moread=True):
    """Full single-point set on geometry <g>.xyz whose r2SCAN-3c orbitals are in r3_<g>.gbw."""
    run(d, f"{g}_r3c", r3c_sp(f"{g}.xyz", f"r3_{g}.gbw", mult))
    run(d, f"{g}_r3c_gas", r3c_sp(f"{g}.xyz", f"{g}_r3c.gbw", mult, gas=True))
    run(d, f"{g}_rohf_tz", ref_hf(f"{g}.xyz", "def2-mTZVPP", mult))
    if (d / f"{g}_rohf_tz.gbw").exists():
        run(d, f"{g}_dc3c", r3c_sp(f"{g}.xyz", f"{g}_rohf_tz.gbw", mult, dc=True))
    # Projecting def2-mTZVPP orbitals onto def2-SVP dies with a BLAS shape error for a lone
    # atom; a one-electron SCF needs no starting guess, so those jobs run bare instead.
    svp_mo = f"r3_{g}.gbw" if moread else None
    run(d, f"{g}_r2scan", svp_sp("r2scan", f"{g}.xyz", mult, moinp=svp_mo))
    run(d, f"{g}_rohf", svp_sp("rohf", f"{g}.xyz", mult))
    if (d / f"{g}_rohf.gbw").exists():
        run(d, f"{g}_dc", svp_sp("dc", f"{g}.xyz", mult, moinp=f"{g}_rohf.gbw", dc=True))
    if wb_from is None:
        if stab_wb:
            stab_fallback(d, f"{g}_wb", lambda st: svp_sp("wb", f"{g}.xyz", mult, moinp=svp_mo, stab=st))
        else:
            run(d, f"{g}_wb", svp_sp("wb", f"{g}.xyz", mult, moinp=svp_mo, stab=False))
        # GuessMode CMatrix (added whenever sp() reads orbitals) is what breaks on a lone atom,
        # even when the basis matches, so the gas twin reads nothing either.
        run(d, f"{g}_wb_gas", svp_sp("wb", f"{g}.xyz", mult,
                                     moinp=(f"{g}_wb.gbw" if moread else None), gas=True))


def link_gbw(d, src, dst, force=False):
    """Copy (never move) an r2SCAN-3c orbital file under the name the single points expect."""
    import shutil
    if (d / src).exists() and (force or not (d / dst).exists()):
        shutil.copy(d / src, d / dst)


def tight_opt(geo, ts, hess, grid):
    """r2SCAN-3c re-optimization with TightOpt (and optionally DefGrid3), MORead not needed."""
    return r2_opt(geo, ts=ts, hess=hess).replace("TightSCF", "TightSCF TightOpt" + grid)


def ts_scan_fallback(d, name, xstage, h, oa):
    """When the xTB-Hessian-seeded OptTS does not converge (flat surface, TS mode lost): keep that run as
    r2_ts_unconverged.*, scan H-O_a (relaxed, r2SCAN-3c CPCM), and run OptTS from the highest interior point
    with an exact r2SCAN-3c starting Hessian. On success the result is copied to r2_ts.* so the rest of the
    protocol (frequencies, eigenvector check, downhill runs) is unchanged. Returns True on success."""
    import shutil
    for ext in (".out", ".xyz", ".gbw", "_trj.xyz", ".opt", ".inp"):
        src, dst = d / f"r2_ts{ext}", d / f"r2_ts_unconverged{ext}"
        if src.exists() and not dst.exists():
            shutil.copy(src, dst)
    run(d, "r2_scan", f"! UKS r2SCAN-3c CPCM(Water) TightSCF Opt\n{HEAD}%geom\n  MaxIter 100\n"
                      f"  Scan B {h} {oa} = 1.75, 0.97, 10 end\nend\n* xyzfile 0 2 {xstage}.xyz\n")
    dat = d / "r2_scan.relaxscanact.dat"
    if not dat.exists():
        log(f"{name}: H scan failed")
        return False
    rows = [tuple(map(float, l.split()[:2])) for l in dat.read_text().splitlines() if l.strip()]
    e = [r[1] for r in rows]
    k = max(range(len(e)), key=lambda i: e[i])
    prof = ", ".join(f"{r:.2f}:{(x - min(e)) * 627.5095:.1f}" for r, x in rows)
    log(f"{name}: relaxed H-O_a scan (A:kcal/mol) {prof}")
    if k in (0, len(e) - 1):
        log(f"{name}: no interior maximum on the r2SCAN-3c H-transfer profile (barrierless at this level); variant stopped")
        return False
    src = d / f"r2_scan.{k + 1:03d}.xyz"
    if not src.exists():
        log(f"{name}: scan geometry {src.name} missing")
        return False
    if not (d / "r2_tsS_start.xyz").exists():
        shutil.copy(src, d / "r2_tsS_start.xyz")
    t = run(d, "r2_tsS", f"! UKS r2SCAN-3c CPCM(Water) TightSCF OptTS\n{HEAD}%geom\n  MaxIter 100\n  Calc_Hess true\n"
                         f"  TS_Mode {{B {h} {oa}}} end\nend\n* xyzfile 0 2 r2_tsS_start.xyz\n")
    if not opt_ok(t):
        log(f"{name}: OptTS from the scan maximum did not converge either; variant stopped")
        return False
    for ext in (".out", ".xyz", ".gbw", "_trj.xyz"):
        if (d / f"r2_tsS{ext}").exists():
            shutil.copy(d / f"r2_tsS{ext}", d / f"r2_ts{ext}")
    log(f"{name}: TS found from the scan maximum (r2_tsS, exact starting Hessian); copied to r2_ts")
    return True


# ---------------------------------------------------------------- complexes
def variant(name, smi, mode, acc="sq", donor=None):
    global Q, NACC
    asmi, aq, _, _ = ACCEPTORS[acc]
    P.ACCEPTOR = asmi
    Q = DONOR_Q.get(donor or name.split("_")[0], 0) + aq
    NACC = n_acc_atoms(asmi)
    d = HERE / name
    d.mkdir(exist_ok=True)
    # xTB transition-state search
    if not (d / "atoms.txt").exists():
        guesses = ([(k, phi, sym, xyz, od, h, oa) for k, phi, sym, xyz, od, h, oa, dmin in ts_guesses(smi) if dmin >= P.HEAVY_GUARD]
                   if mode == "auto" else framed_guesses(smi, mode))
        best = None
        for k, ang, sym, xyz, od, h, oa in guesses:
            g = f"guess{k}.xyz"
            if not (d / g).exists():
                write_xyz(d / g, sym, xyz, f"{name} TS guess {mode} {ang}")
            if "ORCA TERMINATED NORMALLY" not in run(d, f"x_relax{k}", xtb_relax(g, od, h, oa)):
                continue
            stage, src = f"x_ts{k}", f"x_relax{k}.xyz"
            for attempt in range(3):
                t = run(d, stage, xtb_ts(src, od, h, oa))
                if not opt_ok(t) or not (d / f"{stage}.hess").exists():
                    log(f"{name}: xTB TS {mode} {ang} ({stage}) not converged, rejected")
                    break
                s2, x2 = read_xyz(d / f"{stage}.xyz")
                desc = descriptors(s2, x2, od, h, oa, _nd(s2, oa))
                fr, mo = read_hess_modes(d / f"{stage}.hess")
                neg = sorted((f, i) for i, f in enumerate(fr) if f < 0)
                e = energy(t)
                tag = (f"{name}: xTB TS {mode} {ang} ({stage}): E={e:.6f} imag={[round(f, 1) for f, _ in neg]} "
                       f"{desc.get('class')} ring_angle={desc.get('ring_angle', 0):.0f} cdist={desc.get('centroid_dist', 0):.2f}")
                if len(neg) == 1:
                    log(tag + " accepted")
                    if best is None or e < best[0]:
                        best = (e, stage, od, h, oa)
                    break
                if attempt == 2 or not neg or any(abs(f) >= 100 for f, _ in neg[1:]):
                    log(tag + " rejected")
                    break
                log(tag + "; nudging along the soft mode and re-searching")
                src = f"{stage}_nudge.xyz"
                if not (d / src).exists():
                    write_xyz(d / src, s2, nudge(x2, mo[:, neg[1][1]].reshape(-1, 3), 0.2), f"{stage} nudged along {neg[1][0]:.1f}")
                stage = f"x_ts{k}{'bc'[attempt]}"
        if best is None:
            log(f"{name}: no usable xTB TS, variant skipped")
            return None
        _, xstage, od, h, oa = best
        (d / "atoms.txt").write_text(f"donor_O {od}\nH {h}\nacceptor_O {oa}\nxtb_orientation {xstage[4:5]}\nxtb_stage {xstage}\nmode {mode}\n"
                                     f"donor {donor or name.split('_')[0]}\nacceptor_key {acc}\ncharge {Q}\nacc_atoms {NACC}\n")
    at = dict(l.split()[:2] for l in (d / "atoms.txt").read_text().splitlines())
    od, h, oa, k = int(at["donor_O"]), int(at["H"]), int(at["acceptor_O"]), int(at["xtb_orientation"])
    xstage = at.get("xtb_stage", f"x_ts{k}")
    # r2SCAN-3c TS, frequencies and eigenvector check
    if not opt_ok(run(d, "r2_ts", r2_opt(f"{xstage}.xyz", ts=True, hess=f"{xstage}.hess"))):
        log(f"{name}: r2SCAN-3c TS not converged from the xTB Hessian; trying the relaxed-scan fallback")
        if not ts_scan_fallback(d, name, xstage, h, oa):
            return None
    stage, grids = "r2_ts", {"r2_ts": "", "r2_ts_r1": "", "r2_ts_r2": " DefGrid3"}
    for attempt in range(3):
        sym, xyz = read_xyz(d / f"{stage}.xyz")
        nd = _nd(sym, oa)
        write_xyz(d / "ts.xyz", sym, xyz, f"{name} r2SCAN-3c TS ({stage})")
        run(d, f"{stage}_freq", freq_inp("ts.xyz", f"{stage}.gbw", grids[stage]))
        ok, info, v, soft = check_ts_mode(d, od, h, oa, stage)
        desc = descriptors(sym, xyz, od, h, oa, nd)
        log(f"{name}: TS check ok={ok} {info} {desc}")
        if ok:
            break
        small = info.get("main_mode_ok") and soft and all(abs(f) < 50 for f in info["other_imag"])
        if attempt == 2 or not small:
            log(f"{name}: TS failed validation, variant stopped")
            return None
        nxt = f"r2_ts_r{attempt + 1}"
        if not (d / f"{nxt}_start.xyz").exists():
            write_xyz(d / f"{nxt}_start.xyz", sym, nudge(xyz, soft[0]), f"{name} TS nudged along soft mode {info['other_imag']}")
        log(f"{name}: extra imaginary mode(s) {info['other_imag']} cm-1; re-optimizing TS ({nxt}{grids[nxt] or ' TightOpt'})")
        if not opt_ok(run(d, nxt, tight_opt(f"{nxt}_start.xyz", True, f"{stage}_freq.hess", grids[nxt]))):
            log(f"{name}: {nxt} not converged, variant stopped")
            return None
        stage = nxt
    link_gbw(d, f"{stage}.gbw", "r3_ts.gbw", force=True)
    # downhill optimizations from +/- eigenvector displacements
    ends = {}
    for tag, sgn in (("dn_plus", 1.0), ("dn_minus", -1.0)):
        g = xyz + sgn * 0.25 * v / np.linalg.norm(v[h])
        if not (d / f"{tag}_start.xyz").exists():
            write_xyz(d / f"{tag}_start.xyz", sym, g, f"{name} TS {tag} along imaginary mode")
        # start from the TS Hessian (exact curvature, negative along the H transfer, so the
        # optimizer descends along it); fall back to the default model Hessian if that fails
        t = run(d, f"r2_{tag}", r2_opt(f"{tag}_start.xyz", hess=f"{stage}_freq.hess"))
        if not opt_ok(t):
            log(f"{name}: downhill {tag} with TS Hessian failed; retrying with the model Hessian")
            t = run(d, f"r2_{tag}_mh", r2_opt(f"{tag}_start.xyz"))
            if opt_ok(t):
                import shutil
                for ext in (".xyz", ".gbw", ".out"):
                    if (d / f"r2_{tag}{ext}").exists() and not (d / f"r2_{tag}_inhess_failed{ext}").exists():
                        shutil.copy(d / f"r2_{tag}{ext}", d / f"r2_{tag}_inhess_failed{ext}")   # keep the failed run
                    shutil.copy(d / f"r2_{tag}_mh{ext}", d / f"r2_{tag}{ext}")
        if not opt_ok(t):
            log(f"{name}: downhill {tag} not converged, variant stopped")
            return None
        s2, x2 = read_xyz(d / f"r2_{tag}.xyz")
        side = "re" if np.linalg.norm(x2[h] - x2[od]) < np.linalg.norm(x2[h] - x2[oa]) else "pr"
        ends[side] = (tag, s2, x2)
        log(f"{name}: {tag} -> {side} (O_d-H {np.linalg.norm(x2[h] - x2[od]):.3f}, H-O_a {np.linalg.norm(x2[h] - x2[oa]):.3f}, "
            f"dE vs TS {(energy(t) - energy(text(d / f'{stage}.out'))) * 627.5095:.2f} kcal/mol)")
    if set(ends) != {"re", "pr"}:
        log(f"{name}: both downhill paths reached the same side, connectivity NOT confirmed; variant stopped")
        return None
    for side, (tag, s2, x2) in ends.items():
        write_xyz(d / f"{side}.xyz", s2, x2, f"{name} {side} from {tag}")
        link_gbw(d, f"r2_{tag}.gbw", f"r3_{side}.gbw")
        src, fname = f"r2_{tag}", f"r2_{side}_freq"
        for attempt, grid in enumerate(("", "", " DefGrid3")):
            t = run(d, fname, freq_inp(f"{side}.xyz", f"{src}.gbw", grid))
            im = soft_imag(t, d / f"{fname}.hess")
            log(f"{name}: {side} minimum ({src}) imaginary modes = {[round(f, 1) for f, _ in im]}")
            if not im or attempt == 2 or any(abs(f) >= 50 for f, _ in im):
                break
            nxt = f"r2_{side}_r{attempt + 1}"
            s3, x3 = read_xyz(d / f"{side}.xyz")
            if not (d / f"{nxt}_start.xyz").exists():
                write_xyz(d / f"{nxt}_start.xyz", s3, nudge(x3, im[0][1]), f"{name} {side} nudged along {im[0][0]:.1f}")
            if not opt_ok(run(d, nxt, tight_opt(f"{nxt}_start.xyz", False, f"{fname}.hess", (" DefGrid3" if attempt == 1 else "")))):
                break
            s4, x4 = read_xyz(d / f"{nxt}.xyz")
            write_xyz(d / f"{side}.xyz", s4, x4, f"{name} {side} from {nxt}")
            link_gbw(d, f"{nxt}.gbw", f"r3_{side}.gbw", force=True)
            src, fname = nxt, f"{nxt}_freq"
        if fname != f"r2_{side}_freq":
            import shutil
            for ext in (".out", ".hess"):
                shutil.copy(d / f"{fname}{ext}", d / f"r2_{side}_final_freq{ext}")
    (d / "validation.txt").write_text(f"ts_check {info}\nts_descriptors {desc}\nends { {s: e[0] for s, e in ends.items()} }\n")
    # single points
    for g in ("re", "pr", "ts"):
        single_points(d, g, 2, stab_wb=True, wb_from=("ts" if g == "ts" else None))
    for tag, src in (("acc", "re_wb.gbw"), ("don", "pr_wb.gbw")):   # spin on acceptor / on donor
        run(d, f"ts_wb_{tag}", svp_sp("wb", "ts.xyz", 2, moinp=src, stab=True))
        run(d, f"ts_wb_{tag}_gas", svp_sp("wb", "ts.xyz", 2, moinp=f"ts_wb_{tag}.gbw", gas=True))
    log(f"{name}: variant done")
    return d


def _nd(sym, oa):
    """Number of donor atoms: the radical acceptor block (NACC atoms) closes each complex."""
    return len(sym) - NACC


# ---------------------------------------------------------------- monomers
MONO = HERE / "monomers"


def monomers_for(donor):
    """(name, sym, xyz, mult) for the donor and its phenoxyl radical."""
    s, x, od, hd, _ = monomer2(DONORS[donor], 1, toward_anion=True)
    keep = [i for i in range(len(s)) if i != hd]
    q = DONOR_Q.get(donor, 0)
    return [(donor, s, x, 1, q), (f"{donor}_rad", [s[i] for i in keep], x[keep], 2, q)]


def monomer_job(name, sym, xyz, mult, q=0):
    global Q
    Q = q
    d = MONO / name
    d.mkdir(parents=True, exist_ok=True)
    if not (d / "start.xyz").exists():
        write_xyz(d / "start.xyz", sym, xyz, f"{name} start")
    if len(sym) == 1:
        # ORCA refuses to optimize a single atom ("Geometry optimization for a single atom
        # requested!" and it stops), and there is nothing to optimize.  Freq still works and
        # gives the only thermal terms an atom has: translation and the spin degeneracy.
        if not (d / "m.xyz").exists():
            write_xyz(d / "m.xyz", sym, xyz, f"{name} (single atom)")
        t = run(d, "r2_m_freq", f"! UKS r2SCAN-3c CPCM(Water) TightSCF Freq\n{HEAD}"
                                f"%freq Temp {TEMP} end\n* xyzfile 0 {mult} m.xyz\n")
        if "ORCA TERMINATED NORMALLY" not in t:
            log(f"monomer {name}: single-atom frequency job failed")
            return
        link_gbw(d, "r2_m_freq.gbw", "r3_m.gbw")
        log(f"monomer {name}: single atom, imaginary modes = 0")
        single_points(d, "m", mult, stab_wb=(mult >= 2), moread=False)
        return
    t = run(d, "r2_opt", r2_opt("start.xyz").replace("* xyzfile 0 2", f"* xyzfile 0 {mult}"))
    if not opt_ok(t):
        log(f"monomer {name}: optimization not converged")
        return
    s2, x2 = read_xyz(d / "r2_opt.xyz")
    write_xyz(d / "m.xyz", s2, x2, f"{name} r2SCAN-3c")
    link_gbw(d, "r2_opt.gbw", "r3_m.gbw")
    t = run(d, "r2_m_freq", freq_inp("m.xyz", "r2_opt.gbw").replace("* xyzfile 0 2", f"* xyzfile 0 {mult}"))
    nimag = len(re.findall(r"\*\*\*imaginary mode\*\*\*", t.split("VIBRATIONAL FREQUENCIES")[-1]))
    log(f"monomer {name}: imaginary modes = {nimag}")
    single_points(d, "m", mult, stab_wb=(mult >= 2))


def do_monomers(donor):
    for name, s, x, mult, q in monomers_for(donor):
        if donor == "catechol" and name == "catechol_rad":
            continue      # identical to the acceptor radical "sq"
        monomer_job(name, s, x, mult, q)


def acceptor_monomers(acc="sq"):
    smi, q, rad, closed = ACCEPTORS[acc]
    s, x, oa, ha, _ = monomer2(smi, 2)
    keep = [i for i in range(len(s)) if i != ha]
    monomer_job(rad, [s[i] for i in keep], x[keep], 2, q)
    if acc == "sq":
        do_monomers("catechol")
    else:
        s, x, oa, ha, _ = monomer2(smi, 2, toward_anion=True)
        monomer_job(closed, s, x, 1, q)


# ------------------------------------------------- O2 / superoxide oxidation of leukoaminochrome
def wb_tzd_sp(geo, mult, gas=False, stab=True):
    """wB97M-V/def2-TZVPPD. The diffuse set is what def2-SVP lacks; O2.- and the catecholate
    anions need it, so this is the one single point worth paying for on the small species."""
    cpcm = "" if gas else " CPCM(Water)"
    st = "  STABPerform true\n  STABRestartUHFifUnstable true\n" if stab else ""
    return (f"! UKS wB97M-V def2-TZVPPD def2/J RIJCOSX{cpcm} TightSCF DefGrid3 Hirshfeld\n{HEAD}"
            f"%scf\n  MaxIter 300\n{st}end\n"
            f"* xyzfile 0 {mult} {geo}\n")


# name, symbols, start geometry (A), multiplicity, charge.  O-O lengths are rough; r2SCAN-3c relaxes them.
SMALL = [
    ("O2",         ["O", "O"],      [(0, 0, 0), (0, 0, 1.21)],                     3,  0),
    ("superoxide", ["O", "O"],      [(0, 0, 0), (0, 0, 1.33)],                     2, -1),
    ("HO2_rad",    ["O", "O", "H"], [(0, 0, 0), (0, 0, 1.33), (0.937, 0, -0.251)], 2,  0),
    ("HO2_anion",  ["O", "O", "H"], [(0, 0, 0), (0, 0, 1.52), (0.937, 0, -0.251)], 1, -1),
    # the H atom turns the relative bond free energies above into absolute ones, which lets the
    # whole approach be checked against the measured gas-phase D(H-OO) = 49.3 kcal/mol
    ("H_atom",     ["H"],           [(0, 0, 0)],                                   2,  0),
]

# the species whose free energies give both oxidation reactions and the semiquinone comparison
OXID_SPECIES = [("O2", 3, 0), ("superoxide", 2, -1), ("HO2_rad", 2, 0), ("HO2_anion", 1, -1),
                ("H_atom", 2, 0),
                ("leukoaminochrome", 1, 0), ("lac_sq", 2, 0),
                ("leukoaminochrome_anion", 1, -1), ("lac_sqa", 2, -1),
                ("dopamine_catecholate_zw", 1, 0), ("da_sqz", 2, 0),
                ("catechol", 1, 0), ("sq", 2, 0), ("catecholate", 1, -1), ("sqa", 2, -1)]


def small_molecules():
    """H-acceptor partners for leukoaminochrome autoxidation: O2 + H -> HO2., O2.- + H -> HO2-."""
    for name, sym, xyz, mult, q in SMALL:
        monomer_job(name, sym, np.array(xyz, dtype=float), mult, q)


def tzd_single_points(species):
    """Diffuse-basis single point on monomers already optimized at r2SCAN-3c."""
    global Q
    for name, mult, q in species:
        d = MONO / name
        if not (d / "m.xyz").exists():
            continue
        Q = q
        stab_fallback(d, "m_wb_tzd", lambda st: wb_tzd_sp("m.xyz", mult, stab=st))
        stab_fallback(d, "m_wb_tzd_gas", lambda st: wb_tzd_sp("m.xyz", mult, gas=True, stab=st))
    Q = 0


# ---------------------------------------------------------------- DLPNO benchmark
def benchmark(base):
    """DLPNO-CCSD(T) on the lowest validated variant of <base>, plus its monomers."""
    global Q
    Q = 0
    cands = []
    for v in (base, f"{base}_coplanar", f"{base}_stacked"):
        d = HERE / v
        if (d / "validation.txt").exists() and (d / "ts_r3c.out").exists():
            cands.append((energy(text(d / "ts_r3c.out")), v))
    if not cands:
        log(f"benchmark {base}: no validated variant")
        return
    _, v = min(cands)
    b = HERE / "dlpno" / base
    b.mkdir(parents=True, exist_ok=True)
    (b / "source.txt").write_text(f"geometries from {v}\n")
    import shutil
    # ts first (user decision, 2026-12-16).  The transition state is the measurement that
    # matters: self-consistent r2SCAN-3c and the HF-like densities bracket the barrier from
    # opposite sides (+5.5 vs +14.2 kcal/mol for catechol) and nothing else in this panel
    # decides between them, and the saddle is also where multireference character would show up.
    # The reactant's CCSD(T) energy and T1 are already in hand from the finished 2 x 6400 MB run, so re is
    # the least urgent of the three.
    for g in ("ts", "re", "pr"):
        if not (b / f"{g}.xyz").exists():
            shutil.copy(HERE / v / f"{g}.xyz", b / f"{g}.xyz")
        dlpno_job(b, f"{g}_dlpno", f"{g}.xyz", 2)
    for name, mult in ((base, 1), (f"{base}_rad", 2), ("sq", 2), ("catechol", 1)):
        src = MONO / name / "m.xyz"
        if src.exists():
            if not (b / f"{name}.xyz").exists():
                shutil.copy(src, b / f"{name}.xyz")
            dlpno_job(b, f"{name}_dlpno", f"{name}.xyz", mult)
    log(f"benchmark {base}: done ({v})")


def wait_for_orphans():
    """The first driver was stopped between jobs; let its last ORCA job finish first."""
    while True:
        r = subprocess.run(["powershell", "-NoProfile", "-Command",
                            "(Get-Process orca -ErrorAction SilentlyContinue).Count"], capture_output=True, text=True)
        if r.stdout.strip() in ("", "0"):
            return
        P.watch()      # keep the orphaned job's MPI helpers at BelowNormal
        time.sleep(20)


if __name__ == "__main__":
    log("panel v2 start (validated protocol); waiting for any running ORCA job to finish")
    wait_for_orphans()
    # 1. pH 7.4, aminochrome and ascorbate set (requested first), each with its monomers
    FIRST = [("ascorbate__sqa", "ascorbate", "sqa"), ("ascorbate__daz", "ascorbate", "daz"),
             ("ascorbate__laca", "ascorbate", "laca"),
             ("catechol__lac", "catechol", "lac")]
    # postponed to the very end (user request): controls for interpretation, not needed for the main results
    POSTPONED = [("catechol__sqa", "catechol", "sqa"), ("ascorbate", "ascorbate", "sq")]
    for name, dn, acc in FIRST:
        try:
            variant(name, DONORS[dn], "auto", acc=acc, donor=dn)
        except Exception as e:
            log(f"{name}: ERROR {type(e).__name__}: {e}")
        night_work()
        if name == "ascorbate__daz":
            # moved earlier (user request): DLPNO-CCSD(T) calibration of the wB97M-V barriers on the
            # validated catechol complexes; its monomer DLPNO jobs run in the later benchmark call
            try:
                benchmark_at_night("catechol")
            except Exception as e:
                log(f"benchmark catechol (early): ERROR {type(e).__name__}: {e}")
    for name, dn, acc in [r for r in FIRST if r[2] in ("laca", "lac")]:
        try:
            variant(name, DONORS[dn], "auto", acc=acc, donor=dn)      # retry with the scan fallback; finished jobs are skipped
        except Exception as e:
            log(f"{name}: ERROR {type(e).__name__}: {e}")
        night_work()
    for f in (small_molecules,
              lambda: acceptor_monomers("sqa"), lambda: acceptor_monomers("daz"), lambda: acceptor_monomers("laca"),
              lambda: acceptor_monomers("lac"), lambda: do_monomers("ascorbate"),
              lambda: tzd_single_points(OXID_SPECIES)):
        try:
            f()
        except Exception as e:
            log(f"monomers (new set): ERROR {type(e).__name__}: {e}")
    log("physiological set finished; continuing with the original panel")
    # 2. original panel
    PLAN = [("catechol", "auto"), ("catechol_coplanar", "coplanar"), ("catechol_stacked", "stacked"),
            ("phenol", "auto"), ("phenol_coplanar", "coplanar"), ("phenol_stacked", "stacked")]
    for name, mode in PLAN:
        try:
            variant(name, DONORS[name.split("_")[0]], mode, acc="sq", donor=name.split("_")[0])
        except Exception as e:
            log(f"{name}: ERROR {type(e).__name__}: {e}")
        night_work()
    for f in (acceptor_monomers, lambda: do_monomers("phenol"), lambda: benchmark_at_night("phenol")):
        try:
            f()
        except Exception as e:
            log(f"monomers/benchmark: ERROR {type(e).__name__}: {e}")
    # Transition-state searches for these four were CANCELLED on 2026-12-16 by the user, after the
    # monomer screen answered the question they were meant to answer.  Every donor is uphill
    # against the aminochrome o-semiquinone by 10-23 kcal/mol (phenol +22.7, catechol +15.3,
    # pyrogallol +13.0, PMC +9.7, ascorbate +3.9 at r2SCAN-3c), which no barrier height can
    # rescue: kinetics cannot make an endergonic reaction happen.  Their monomers are already
    # computed, so the thermodynamic ranking is complete without the ~27 h the saddles would cost.
    # To restore them, put the donor names back in the tuple below.
    for donor in ():
        try:
            variant(donor, DONORS[donor], "auto", acc="sq", donor=donor)
            do_monomers(donor)
        except Exception as e:
            log(f"{donor}: ERROR {type(e).__name__}: {e}")
        night_work()
    try:
        benchmark_at_night("catechol")     # second benchmark if time allows: the symmetric reaction
    except Exception as e:
        log(f"benchmark catechol: ERROR {type(e).__name__}: {e}")
    for name, dn, acc in POSTPONED:
        try:
            variant(name, DONORS[dn], "auto", acc=acc, donor=dn)
        except Exception as e:
            log(f"{name}: ERROR {type(e).__name__}: {e}")
        night_work()
    while PENDING_DLPNO:                 # anything still deferred: wait for the night window
        if dlpno_window():
            night_work()
        else:
            time.sleep(600)
    log(f"panel v2 finished, peak ORCA memory {P.peak:.2f} GB")
