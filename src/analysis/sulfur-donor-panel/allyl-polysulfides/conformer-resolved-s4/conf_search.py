"""Wider conformer search for the diallyl S4 methylthiolate contrast.

The archived panel used four ETKDG seeds per species.  The later local scout
raised that to 18 seeds / 6 retained, but skipped AA_Me1 and AA_Me2 - the two
species the headline contrast depends on.  This does all four on one protocol
so the contrast is internally matched, and seeds each search with the archived
geometry so that structure is ranked on exactly the same footing as the new
ones instead of being compared across xtb versions.

Usage: python conf_search.py <outdir> <n_confs>
"""
import sys, os, re, json, math, subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

HERE = Path(__file__).resolve().parent
ORCA_BIN = os.environ.get("ORCA_BIN", "orca")
XTB = os.environ.get("XTB_BIN", "xtb")
ARCHIVED = Path(os.environ.get("S4_ARCHIVED_DIR", HERE / "archived"))
HA2KCAL = 627.509474
RT = 1.987204258e-3 * 310.15
RCOV = {"H": 0.31, "C": 0.76, "S": 1.05}
SPECIES = [("AA_Me1", "CSCC=C", 0), ("AA_Me2", "CSSCC=C", 0),
           ("AA_tail3", "C=CCSS[S-]", -1), ("AA_tail4", "C=CCSSS[S-]", -1)]

def read_xyz(p):
    L = Path(p).read_text(encoding="utf-8", errors="replace").splitlines()
    n = int(L[0].split()[0])
    sym, xyz = [], []
    for ln in L[2:2 + n]:
        f = ln.split()
        sym.append(f[0]); xyz.append(tuple(float(v) for v in f[1:4]))
    return sym, xyz

def write_xyz(p, sym, xyz, comment=""):
    with open(p, "w", newline="\n") as f:
        f.write(f"{len(sym)}\n{comment}\n")
        for s, (x, y, z) in zip(sym, xyz):
            f.write(f"{s:<2s} {x:18.10f} {y:18.10f} {z:18.10f}\n")

def connectivity(sym, xyz, factor=1.25):
    bonds = set()
    for i in range(len(sym)):
        for j in range(i + 1, len(sym)):
            d = math.dist(xyz[i], xyz[j])
            if d < factor * (RCOV[sym[i]] + RCOV[sym[j]]):
                bonds.add((i, j))
    return frozenset(bonds)

def heavy_rmsd(a, b, sym):
    """Translation-only RMSD over heavy atoms; a cheap duplicate filter.
    Not a Kabsch fit - used only to drop near-identical structures, never
    quoted as a geometric claim."""
    idx = [i for i, s in enumerate(sym) if s != "H"]
    ca = [sum(a[i][k] for i in idx) / len(idx) for k in range(3)]
    cb = [sum(b[i][k] for i in idx) / len(idx) for k in range(3)]
    return math.sqrt(sum(sum((a[i][k] - ca[k] - b[i][k] + cb[k]) ** 2
                             for k in range(3)) for i in idx) / len(idx))

def run_xtb(args):
    """One xtb optimization in its own named directory under <outdir>/scratch.

    This script deletes nothing.  Each job keeps its directory so a run can be
    inspected or re-checked afterwards; clear <outdir>/scratch yourself when
    you are done with it (to the Recycle Bin).  An earlier version used
    tempfile.mkdtemp plus shutil.rmtree, which also deleted a concurrent job's
    in-flight temp file and killed it."""
    sym, xyz, chrg, tag, scratch = args
    d = Path(scratch) / tag
    d.mkdir(parents=True, exist_ok=True)
    try:
        write_xyz(d / "in.xyz", sym, xyz)
        r = subprocess.run([XTB, "in.xyz", "--gfn", "2", "--alpb", "water",
                            "--opt", "tight", "--chrg", str(chrg), "--uhf", "0"],
                           cwd=d, capture_output=True, timeout=600,
                           encoding="utf-8", errors="replace")
        (d / "xtb.stdout").write_text(r.stdout or "", encoding="utf-8")
        m = re.findall(r"TOTAL ENERGY\s+(-?\d+\.\d+)\s*Eh", r.stdout)
        opt = d / "xtbopt.xyz"
        if not m or not opt.is_file():
            return tag, None, None, None, "no convergence"
        s2, x2 = read_xyz(opt)
        return tag, float(m[-1]), s2, x2, None
    except Exception as e:
        return tag, None, None, None, f"{type(e).__name__}: {e}"

def search(name, smiles, chrg, n_confs, outdir):
    from rdkit import Chem
    from rdkit.Chem import AllChem
    from rdkit import RDLogger
    RDLogger.DisableLog("rdApp.*")
    m = Chem.AddHs(Chem.MolFromSmiles(smiles))
    ps = AllChem.ETKDGv3(); ps.randomSeed = 20261219; ps.pruneRmsThresh = 0.25
    ps.useSmallRingTorsions = True
    ids = AllChem.EmbedMultipleConfs(m, numConfs=n_confs, params=ps)
    sym = [a.GetSymbol() for a in m.GetAtoms()]
    scratch = Path(outdir) / "scratch" / name
    jobs = [(sym, [tuple(m.GetConformer(i).GetAtomPosition(j))
                   for j in range(m.GetNumAtoms())], chrg, f"etkdg{i}", scratch)
            for i in ids]
    # the archived geometry, same protocol, ranked alongside
    asym, axyz = read_xyz(ARCHIVED / f"{name}.xyz")
    jobs.append((asym, axyz, chrg, "ARCHIVED", scratch))
    ref = connectivity(asym, axyz)
    with ThreadPoolExecutor(max_workers=6) as ex:
        res = list(ex.map(run_xtb, jobs))
    kept, rejected = [], {"no convergence": 0, "connectivity changed": 0}
    for tag, e, s2, x2, err in res:
        if err:
            rejected["no convergence"] += 1; continue
        if connectivity(s2, x2) != ref:
            rejected["connectivity changed"] += 1; continue
        kept.append({"tag": tag, "E": e, "sym": s2, "xyz": x2})
    kept.sort(key=lambda r: r["E"])
    uniq = []
    for r in kept:
        if all(heavy_rmsd(r["xyz"], u["xyz"], r["sym"]) > 0.25 for u in uniq):
            uniq.append(r)
    lo = uniq[0]["E"] if uniq else None
    for r in uniq:
        r["rel"] = (r["E"] - lo) * HA2KCAL
    arch = next((r for r in uniq if r["tag"] == "ARCHIVED"), None)
    arch_all = next((r for r in kept if r["tag"] == "ARCHIVED"), None)
    ens = lo - RT / HA2KCAL * math.log(
        sum(math.exp(-r["rel"] / RT) for r in uniq)) if uniq else None
    out = {"species": name, "smiles": smiles, "charge": chrg,
           "requested": n_confs, "embedded": len(ids), "optimized": len(jobs),
           "accepted": len(kept), "distinct": len(uniq), "rejected": rejected,
           "min_Eh": lo, "ensemble_A_Eh": ens,
           "archived_rank": (uniq.index(arch) + 1) if arch else None,
           "archived_rel_kcal": (arch_all["E"] - lo) * HA2KCAL if arch_all else None,
           "spread_kcal": uniq[-1]["rel"] if uniq else None,
           "conformers": [{"tag": r["tag"], "E_Eh": r["E"], "rel_kcal": r["rel"]} for r in uniq]}
    (Path(outdir) / f"{name}.json").write_text(json.dumps(out, indent=1))
    write_xyz(Path(outdir) / f"{name}_best.xyz", uniq[0]["sym"], uniq[0]["xyz"],
              f"{name} lowest of {len(uniq)} distinct, GFN2-xTB/ALPB(water)")
    # top N as well: xTB's ranking is not reliable enough to pick one for a
    # correlated single point, so the low-lying band gets re-ranked there.
    nband = sum(1 for r in uniq if r["rel"] <= 2.0)
    for r in range(min(max(nband, 6), len(uniq), 50)):
        write_xyz(Path(outdir) / f"{name}_c{r}.xyz", uniq[r]["sym"], uniq[r]["xyz"],
                  f"{name} xTB rank {r+1} of {len(uniq)}, +{uniq[r]['rel']:.2f} kcal/mol, "
                  f"tag {uniq[r]['tag']}")
    print(f"{name:10s} embedded {len(ids):4d}  accepted {len(kept):4d}  distinct {len(uniq):3d}  "
          f"archived rank {out['archived_rank']} at {out['archived_rel_kcal']:+.2f} kcal/mol  "
          f"spread 0..{out['spread_kcal']:.2f}", flush=True)
    return out

def main(outdir, n_confs):
    Path(outdir).mkdir(parents=True, exist_ok=True)
    res = {r["species"]: r for r in
           (search(n, s, c, n_confs, outdir) for n, s, c in SPECIES)}
    def contrast(key):
        return ((res["AA_Me1"][key] + res["AA_tail4"][key])
                - (res["AA_Me2"][key] + res["AA_tail3"][key])) * HA2KCAL
    summary = {"min_energy_contrast_kcal": contrast("min_Eh"),
               "ensemble_contrast_kcal": contrast("ensemble_A_Eh"),
               "archived_published_value_kcal": -2.02,
               "per_species": {k: {kk: v[kk] for kk in
                   ("embedded", "accepted", "distinct", "archived_rank",
                    "archived_rel_kcal", "spread_kcal", "rejected")}
                   for k, v in res.items()}}
    (Path(outdir) / "contrast.json").write_text(json.dumps(summary, indent=1))
    print()
    print(f"  minimum-energy contrast  {summary['min_energy_contrast_kcal']:+.2f} kcal/mol")
    print(f"  ensemble free energy     {summary['ensemble_contrast_kcal']:+.2f} kcal/mol")
    print(f"  archived published value {-2.02:+.2f} kcal/mol")
    print()
    print(f"  per-job xtb scratch kept in {Path(outdir) / 'scratch'}")
    print("  nothing is deleted by this script; clear that tree yourself.")

if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]))
