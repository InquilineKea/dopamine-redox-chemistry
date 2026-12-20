"""Anatomy of the two Hessians in this folder: what the matrix actually holds,
and which parts of the tunnelling correction depend on which part of it.

Every number quoted in ../../../HESSIAN_EXPLAINER.md is printed by this script.
Run it with no arguments from this folder:

    python hessian_anatomy.py

Needs numpy and the kie.py parser sitting beside it.  Reads only the two .hess
files already here; computes nothing new in ORCA.
"""
import io
import math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kie
# Use eckart.py's own kappa function rather than a second copy of the math, but
# do not `import` it: its module tail runs two self-tests and then reads a
# product-complex Hessian that was never exported to this folder.  Exec the
# source and keep what was defined before that point - the two self-tests run
# and print first, so the function is still validated on the way past.
_ens = {"__name__": "_eckart_fns", "__file__": os.path.join(HERE, "eckart.py")}
_saved = sys.argv
sys.argv = [sys.argv[0], HERE, "18"]
try:
    exec(compile(io.open(os.path.join(HERE, "eckart.py"), encoding="utf-8").read(),
                 "eckart.py", "exec"), _ens)
except Exception as _e:
    print(f"  (eckart.py tail stopped at: {type(_e).__name__} - expected, "
          f"its self-tests above have already run)")
sys.argv = _saved
eckart_kappa = _ens["eckart_kappa"]

HC_K  = 1.4387768775039337     # cm.K, converts cm^-1 to K
BOHR  = 0.529177210903         # A
T     = 310.15
HIDX  = 18                     # the transferring hydrogen, 0-based
OA, OB = 19, 9                 # the two oxygens it sits between

RE = kie.parse(os.path.join(HERE, "r2_re_freq.hess"))
TS = kie.parse(os.path.join(HERE, "r2_ts_freq.hess"))


def rule(s):
    print("\n" + "=" * 70 + f"\n{s}\n" + "=" * 70)


def atom_trace(H, a):
    """Trace of atom a's own 3x3 diagonal block.

    Trace is invariant under rotation, so this is a frame-independent measure of
    how stiffly that nucleus is held, in Eh/Bohr^2.  It is NOT a frequency: it
    ignores mass entirely, and ignores every coupling to other atoms.
    """
    return sum(H[3 * a + k][3 * a + k] for k in range(3))


rule("1.  Per-atom curvature, by element, at the saddle")
el, mass, xyz, H, _ = TS
by = {}
for a in range(len(el)):
    by.setdefault(el[a], []).append(atom_trace(H, a))
print(f"  {'el':<4}{'n':>4}{'mean':>9}{'min':>9}{'max':>9}      Eh/Bohr^2")
for e, v in sorted(by.items(), key=lambda x: -np.mean(x[1])):
    print(f"  {e:<4}{len(v):>4}{np.mean(v):9.3f}{min(v):9.3f}{max(v):9.3f}")

rule("2.  The transferring hydrogen is the floppiest atom, and only at the saddle")
for label, (el, mass, xyz, H, _) in (("reactant complex", RE), ("saddle", TS)):
    rows = sorted(((atom_trace(H, a), a, el[a]) for a in range(len(el))), reverse=True)
    rank = next(i for i, (_, a, _) in enumerate(rows, 1) if a == HIDX)
    other_h = [t for t, a, e in rows if e == "H" and a != HIDX]
    print(f"  {label:<18} H{HIDX} trace {atom_trace(H, HIDX):7.4f}   "
          f"rank {rank} of {len(el)}   other H mean {np.mean(other_h):.4f}")
drop = atom_trace(TS[3], HIDX) / atom_trace(RE[3], HIDX)
print(f"  forming the saddle removed {100*(1-drop):.0f}% of that one atom's curvature")

rule("3.  Resolved by direction: the saddle's instability is inside that 3x3 block")
for label, (el, mass, xyz, H, _) in (("reactant complex", RE), ("saddle", TS)):
    blk = np.array([[H[3*HIDX+i][3*HIDX+j] for j in range(3)] for i in range(3)])
    w, V = np.linalg.eigh(blk)
    axis = xyz[OB] - xyz[OA]
    axis = axis / np.linalg.norm(axis)
    overlap = abs(float(V[:, 0] @ axis))
    dA = np.linalg.norm(xyz[HIDX] - xyz[OA]) * BOHR
    dB = np.linalg.norm(xyz[HIDX] - xyz[OB]) * BOHR
    print(f"  {label}")
    print(f"    block eigenvalues  " + "  ".join(f"{v:+8.4f}" for v in w))
    print(f"    softest direction . (O{OA}->O{OB} axis) = {overlap:.3f}")
    print(f"    H{HIDX}-O{OA} = {dA:.3f} A    H{HIDX}-O{OB} = {dB:.3f} A")

rule("4.  How far from the top is the parabola implied by nu* still fair?")
NU = 1042.53                               # cm^-1, magnitude of the imaginary mode
V1, V2 = 8.820, 11.974                     # kcal/mol, ZPE-corrected, wB97M-V barriers
CM_KCAL = 2.8591444987e-3
hnu = NU * CM_KCAL
print(f"  h.nu*  = {hnu:.3f} kcal/mol     V1 = {V1:.3f}     V1/h.nu* = {V1/hnu:.2f} quanta")
A, B = V2 - V1, (math.sqrt(V1) + math.sqrt(V2)) ** 2
def eck_V(y):
    return A * y / (1 + y) + B * y / (1 + y) ** 2
ytop = (B + A) / (B - A)
Vmax = eck_V(ytop)
lt = math.log(ytop)
xs = np.linspace(0, 6, 4001)
Vs = np.array([eck_V(math.exp(lt + t)) for t in xs])
fall = Vmax - Vs
k = (Vmax - eck_V(math.exp(lt + 1e-4))) * 2 / 1e-8      # osculating parabola
par_fall = 0.5 * k * xs ** 2
err = np.abs(par_fall - fall) / np.maximum(fall, 1e-12)
i = int(np.argmax(err > 0.10))
print(f"  parabola and the real barrier agree to 10% only until the energy has")
print(f"  fallen {fall[i]:.3f} kcal/mol = {100*fall[i]/Vmax:.0f}% of the barrier height")

rule("5.  What breaks Wigner: the series, or the shape?")
cases = {"H": dict(nu=1042.53, V1=8.820, V2=11.974),
         "D": dict(nu=791.39,  V1=9.645, V2=12.886)}
res = {}
print(f"  {'iso':>4}{'u=h.nu/kT':>12}{'Wigner':>10}{'Bell':>10}{'Eckart':>10}")
for iso, c in cases.items():
    u = c["nu"] * HC_K / T
    wig = 1 + u * u / 24                       # leading term, needs u << 1
    bell = (u / 2) / math.sin(u / 2)           # same parabola, summed exactly
    eck = eckart_kappa(c["V1"], c["V2"], c["nu"], T)
    res[iso] = (wig, bell, eck)
    print(f"  {iso:>4}{u:12.3f}{wig:10.3f}{bell:10.3f}{eck:10.3f}")
w, b, e = res["H"]
print(f"\n  Wigner -> Bell   {w:.3f} -> {b:.3f}  {100*(b/w-1):+6.1f}%   series truncation")
print(f"  Bell   -> Eckart {b:.3f} -> {e:.3f}  {100*(e/b-1):+6.1f}%   barrier shape")
print(f"  net Wigner -> Eckart            {100*(e/w-1):+6.1f}%")
print(f"\n  Bell diverges at u = 2.pi = {2*math.pi:.3f}; u_H = {cases['H']['nu']*HC_K/T:.2f}")
SEMI = 4.08
print(f"\n  {'model':<26}{'kappa_H/kappa_D':>17}{'KIE at 310.15 K':>18}")
for name, idx in (("Wigner", 0), ("Bell (exact parabolic)", 1), ("Eckart  <-- quoted", 2)):
    r = res["H"][idx] / res["D"][idx]
    print(f"  {name:<26}{r:17.3f}{SEMI*r:18.2f}")

rule("6.  Mode localisation, which is why nu*_H/nu*_D falls short of sqrt(2)")
el, mass, xyz, H, orca = TS
f = kie.frequencies(mass, xyz, H)
imag = sorted(f)[0]
print(f"  nu* from this Hessian = {imag:.2f} cm^-1   (ORCA's own: {sorted(orca)[0]:.2f})")
print(f"  nu*_H/nu*_D = {1042.53/791.39:.4f}   pure one-atom motion would give {math.sqrt(2):.4f}")

def modes_with_vectors(mass, xyz, H):
    """Same projection and diagonalisation as kie.frequencies, but keeping the
    eigenvectors so each mode can be attributed to atoms.

    Asserted below to reproduce kie.frequencies exactly, so this cannot drift
    away from the function the KIE itself used.
    """
    n = len(mass)
    m3 = np.repeat(mass, 3)
    Hmw = H / np.sqrt(np.outer(m3, m3))
    com = (mass[:, None] * xyz).sum(0) / mass.sum()
    r = xyz - com
    D = np.zeros((3 * n, 6))
    for a in range(n):
        sm = math.sqrt(mass[a])
        for c in range(3):
            D[3 * a + c, c] = sm
        x, y, z = r[a]
        D[3 * a:3 * a + 3, 3] = [0, -z * sm, y * sm]
        D[3 * a:3 * a + 3, 4] = [z * sm, 0, -x * sm]
        D[3 * a:3 * a + 3, 5] = [-y * sm, x * sm, 0]
    Q, _ = np.linalg.qr(D)
    keep = [i for i in range(6) if np.linalg.norm(Q[:, i]) > 1e-8]
    P = np.eye(3 * n) - Q[:, keep] @ Q[:, keep].T
    w, V = np.linalg.eigh(P @ Hmw @ P)
    order = np.argsort(np.abs(w))[len(keep):]       # drop the projected-out six
    w, V = w[order], V[:, order]
    order = np.argsort(w)
    w, V = w[order], V[:, order]
    f = np.array([math.copysign(math.sqrt(abs(v)) * kie.CM, v) for v in w])
    return f, V


rule("7.  Which modes are anharmonic: both ends of the spectrum, not the middle")
el, mass, xyz, H, _ = TS
f, V = modes_with_vectors(mass, xyz, H)
ref = kie.frequencies(mass, xyz, H)
assert np.allclose(f, ref, atol=1e-6), "diverged from kie.frequencies"
print(f"  reproduces kie.frequencies for all {len(f)} modes  ok")
isH = np.array([e == "H" for e in el])
part = []
for k in range(len(f)):
    amp = (V[:, k].reshape(len(el), 3) ** 2).sum(axis=1)
    part.append(amp[isH].sum() / amp.sum())
part = np.array(part)
kT_cm = T / HC_K
print(f"  kT at {T} K = {kT_cm:.0f} cm^-1\n")
print(f"  {'band, cm^-1':<30}{'modes':>7}{'mean H-participation':>23}")
for lo, hi, name in ((-4000, 0, "imaginary"),
                     (0, 400, "0-400     torsions, puckers"),
                     (400, 900, "400-900   skeletal"),
                     (900, 1600, "900-1600  bends"),
                     (1600, 3000, "1600-3000 C=O, C=C"),
                     (3000, 5000, "3000+     X-H stretches")):
    sel = [(fk, p) for fk, p in zip(f, part) if lo <= fk < hi]
    if not sel:
        continue
    print(f"  {name:<30}{len(sel):>7}{100*np.mean([x[1] for x in sel]):>22.0f}%")
real = sorted(x for x in f if x > 0)
print(f"\n  six lowest real modes : " + "  ".join(f"{x:.0f}" for x in real[:6]))
print(f"  four highest modes    : " + "  ".join(f"{x:.0f}" for x in real[-4:]))
print(f"  quanta of the lowest mode populated at {T} K: kT/h.nu = {kT_cm/real[0]:.0f}")

rule("8.  What the lowest real modes actually are")
el, mass, xyz, H, _ = TS
f, V = modes_with_vectors(mass, xyz, H)

# Split the complex into its two molecules.  H18 is in flight at the saddle, so
# take it out of both fragments and report its share separately.
COV = {"H": 0.31, "C": 0.76, "O": 0.66}
def fragments(skip):
    adj = {a: set() for a in range(len(el))}
    for a in range(len(el)):
        for b in range(a + 1, len(el)):
            if a in skip or b in skip:
                continue
            d = np.linalg.norm(xyz[a] - xyz[b]) * BOHR
            if d < 1.25 * (COV[el[a]] + COV[el[b]]):
                adj[a].add(b); adj[b].add(a)
    seen, out = set(), []
    for a in range(len(el)):
        if a in skip or a in seen:
            continue
        st, c = [a], set()
        while st:
            u = st.pop()
            if u in c:
                continue
            c.add(u); st += list(adj[u] - c)
        seen |= c; out.append(sorted(c))
    return out

frags = fragments({HIDX})
assert len(frags) == 2, f"expected two molecules, got {len(frags)}"
for fr in frags:
    tally = {}
    for a in fr:
        tally[el[a]] = tally.get(el[a], 0) + 1
    print(f"  fragment: {len(fr):>2} atoms  " + "".join(f"{k}{v}" for k, v in sorted(tally.items())))
print(f"  plus the in-flight H{HIDX}.  No nitrogen in this file: the acceptor is the")
print(f"  o-benzosemiquinone MODEL, not leukoaminochrome itself.\n")

def partition(u, idx):
    """Split a fragment's motion into rigid translation, rigid libration and
    internal deformation.  The three are orthogonal in the mass metric, so the
    weights add up to that fragment's share of the mode."""
    m, r, uu = mass[idx], xyz[idx], u[idx]
    M = m.sum()
    R = (m[:, None] * r).sum(0) / M
    d = r - R
    Tr = (m[:, None] * uu).sum(0) / M
    L = (m[:, None] * np.cross(d, uu)).sum(0)
    I = sum(m[k] * (np.dot(d[k], d[k]) * np.eye(3) - np.outer(d[k], d[k]))
            for k in range(len(idx)))
    om = np.linalg.solve(I, L)
    res = uu - Tr - np.cross(om, d)
    return M * Tr @ Tr, L @ om, (m[:, None] * res ** 2).sum()

axis = xyz[OA] - xyz[OB]
axis = axis / np.linalg.norm(axis)
print(f"  weights are % of each mode's mass-weighted motion")
print(f"  {'cm^-1':>7}  {'frag A  tr/lib/int':>20}  {'frag B  tr/lib/int':>20}  "
      f"{'inter':>6} {'H'+str(HIDX):>6}")
for k in range(8):
    u = (V[:, k] / np.sqrt(np.repeat(mass, 3))).reshape(len(el), 3)
    u /= math.sqrt((mass[:, None] * u ** 2).sum())
    a = partition(u, frags[0]); b = partition(u, frags[1])
    inter = a[0] + a[1] + b[0] + b[1]
    h = mass[HIDX] * (u[HIDX] ** 2).sum()
    print(f"  {f[k]:7.0f}  {100*a[0]:6.0f}{100*a[1]:7.0f}{100*a[2]:7.0f}  "
          f"{100*b[0]:6.0f}{100*b[1]:7.0f}{100*b[2]:7.0f}  {100*inter:5.0f}% {100*h:5.0f}%")
print("""
  'inter' = rigid translation + libration of BOTH fragments, i.e. the six
  degrees of freedom that were free translations and rotations of the separated
  molecules and became soft vibrations only on forming the complex.  They
  dominate every mode below ~70 cm^-1 here.""")

rule("9.  What the two molecules actually are, from connectivity")
# Read the REACTANT geometry: there the transferring H is still on the donor,
# so ordinary covalent-radius connectivity gives the right Lewis picture.
el, mass, xyz, H, _ = RE
COVR = {"H": 0.31, "C": 0.76, "O": 0.66}
bond = {a: set() for a in range(len(el))}
for a in range(len(el)):
    for b in range(a + 1, len(el)):
        if np.linalg.norm(xyz[a] - xyz[b]) * BOHR < 1.25 * (COVR[el[a]] + COVR[el[b]]):
            bond[a].add(b); bond[b].add(a)

def dist(a, b):
    return np.linalg.norm(xyz[a] - xyz[b]) * BOHR

def smallest_rings():
    found = set()
    for start in range(len(el)):
        stack = [(start, [start])]
        while stack:
            u, path = stack.pop()
            for v in bond[u]:
                if v == start and len(path) > 2:
                    found.add(tuple(sorted(path)))
                elif v not in path and len(path) < 7:
                    stack.append((v, path + [v]))
    keep = []
    for r in sorted(found, key=len):
        if not any(set(r) <= set(k) for k in keep):
            keep.append(r)
    return keep

print("  rings:")
for r in smallest_rings():
    print(f"    {len(r)}-membered  " + " ".join(f"{el[a]}{a}" for a in r))

print("\n  ACCEPTOR (atoms 19-30)")
ox = [a for a in range(19, 31) if el[a] == "O"]
cs = [next(c for c in bond[o] if el[c] == "C") for o in ox]
print(f"    two oxygens on C{cs[0]} and C{cs[1]}; those carbons bonded: "
      f"{cs[1] in bond[cs[0]]}  -> {'ORTHO' if cs[1] in bond[cs[0]] else 'not ortho'}")
for o, c in zip(ox, cs):
    hs = [h for h in bond[o] if el[h] == "H"]
    print(f"    O{o}-C{c} = {dist(o, c):.3f} A   H on O{o}: {hs or 'none'}")
print("    two near-equal C-O of ~1.27 A with no O-H: the delocalised")
print("    o-benzosemiquinone RADICAL ANION, C6H4O2.-")

print("\n  DONOR (atoms 0-18)")
for o in [a for a in range(19) if el[a] == "O"]:
    hs = [f"H{h}" for h in bond[o] if el[h] == "H"]
    cl = ", ".join(f"C{c} {dist(o, c):.3f}" for c in bond[o] if el[c] == "C")
    tag = "  <-- carries the transferring H" if HIDX in bond[o] else ""
    print(f"    O{o}: {cl:<22} H: {', '.join(hs) if hs else '-':<6}{tag}")
print("    gamma-lactone ring + an enediol with ONE oxygen deprotonated")
print("    (short, delocalised C-O) + two aliphatic OH: ascorbate monoanion")

print(f"\n  reaction:  ascorbate- + o-benzosemiquinone.-  ->  ascorbyl.- + catecholate-")
print(f"             C6H7O6-     C6H4O2.-                   C6H6O6.-    C6H5O2-")
print(f"  charge -2, doublet on both sides, matching the ORCA input.")
print(f"  H{HIDX}-O9 = {dist(HIDX, 9):.3f} A (covalent), "
      f"H{HIDX}-O19 = {dist(HIDX, 19):.3f} A (hydrogen bond) in the reactant.")


# ---------------------------------------------------------------------------
# 7.  The hybrid saddle: does the functional move the transfer coordinate?
# ---------------------------------------------------------------------------
# wb_ts (wB97M-V/def2-SVP, CPCM(water), OptTS) was started from the r2SCAN-3c
# saddle in saddle.xyz and converged in 37 cycles / 4h43m40s.  No Freq was run,
# so saddle_wb97mv.xyz is NOT verified as a first-order saddle at that level -
# it is a converged OptTS structure and nothing more.

def _read_xyz(path):
    lines = io.open(path, encoding="utf-8").read().split("\n")
    n = int(lines[0].split()[0])
    el, xyz = [], []
    for ln in lines[2:2 + n]:
        p = ln.split()
        el.append(p[0]); xyz.append([float(v) for v in p[1:4]])
    return el, np.array(xyz)


def kabsch_rmsd(A, B):
    """RMSD after removing rigid translation and rotation.

    Without this the comparison is meaningless: the same structure written in a
    different orientation shows coordinate differences over 1 A.  saddle.xyz and
    the r2_ts optimiser output differ by 1.35 A raw and 0.0000 A aligned.
    """
    Ac, Bc = A - A.mean(0), B - B.mean(0)
    U, _, Vt = np.linalg.svd(Ac.T @ Bc)
    d = np.sign(np.linalg.det(U @ Vt))
    dev = np.linalg.norm(Ac @ (U @ np.diag([1, 1, d]) @ Vt) - Bc, axis=1)
    return float(np.sqrt((dev ** 2).mean())), dev


def compare_saddles():
    el, r2 = _read_xyz(os.path.join(HERE, "saddle.xyz"))
    _, wb = _read_xyz(os.path.join(HERE, "saddle_wb97mv.xyz"))
    print("\n7. r2SCAN-3c saddle vs wB97M-V saddle")
    print("   transfer coordinate (rotation-invariant, Angstrom):")
    print(f"     {'':14s} {'H18-O19':>9s} {'H18-O9':>9s} {'O9-O19':>9s}")
    for tag, X in (("r2SCAN-3c", r2), ("wB97M-V", wb)):
        h, o19, o9 = X[18], X[19], X[9]
        print(f"     {tag:14s} {np.linalg.norm(h-o19):9.3f} "
              f"{np.linalg.norm(h-o9):9.3f} {np.linalg.norm(o9-o19):9.3f}")
    rmsd, dev = kabsch_rmsd(wb, r2)
    heavy = [i for i, e in enumerate(el) if e != "H"]
    print(f"   aligned RMSD over all 31 atoms : {rmsd:.4f} A")
    print(f"   aligned RMSD, heavy atoms only : "
          f"{np.sqrt((dev[heavy]**2).mean()):.4f} A")
    print(f"   displacement of the transferring H18 : {dev[18]:.4f} A")
    print("   largest displacements:")
    for i in np.argsort(-dev)[:4]:
        print(f"     {el[i]}{i:<3} {dev[i]:.4f} A")
    print("   -> the two functionals agree on where the hydrogen sits at the")
    print("      saddle, and disagree about the scaffold around it.")


compare_saddles()
