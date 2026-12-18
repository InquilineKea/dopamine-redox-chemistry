#!/usr/bin/env python3
"""H/D kinetic isotope effect for ascorbate__sqa from the stored ORCA Hessians.

Bigeleisen-Mayer within conventional TST.  Reads only finished .hess files and
recomputes nothing.  The machinery is validated first by reproducing ORCA's own
published frequencies from the same Cartesian Hessian.
"""
import sys, io, math
import numpy as np

BOHR = 0.529177210903
CM   = 5140.487125351      # sqrt(Eh/(a0^2 u)) / (2 pi c), in cm^-1
KB   = 3.166811563e-6      # Eh/K
HC_K = 1.4387768775039337  # cm^-1 -> K
M_D  = 2.0141017778

def parse(path):
    L = io.open(path, errors="ignore").read().replace("\r\n", "\n").split("\n")
    def blk(name):
        return next(k for k, l in enumerate(L) if l.strip() == "$" + name)
    i = blk("atoms"); n = int(L[i+1].split()[0])
    el, mass, xyz = [], [], []
    for k in range(n):
        p = L[i+2+k].split()
        el.append(p[0]); mass.append(float(p[1]))
        xyz.append([float(x) for x in p[2:5]])          # bohr
    j = blk("hessian"); dim = int(L[j+1].split()[0])
    Hm = np.zeros((dim, dim)); p = j + 2
    while True:
        h = L[p].split()
        if not h or not all(x.lstrip("-").isdigit() for x in h): break
        cols = [int(x) for x in h]; p += 1
        for _ in range(dim):
            v = L[p].split()
            for a, c in enumerate(cols): Hm[int(v[0]), c] = float(v[a+1])
            p += 1
        if max(cols) == dim - 1: break
    k = blk("vibrational_frequencies"); nf = int(L[k+1].split()[0])
    orca = [float(L[k+2+m].split()[1]) for m in range(nf)]
    return el, np.array(mass), np.array(xyz), Hm, np.array(orca)

def frequencies(mass, xyz, H):
    """Project out translation and rotation, then diagonalize. Returns cm^-1, signed."""
    n = len(mass)
    m3 = np.repeat(mass, 3)
    Hmw = H / np.sqrt(np.outer(m3, m3))
    com = (mass[:, None] * xyz).sum(0) / mass.sum()
    r = xyz - com
    D = np.zeros((3*n, 6))
    for a in range(n):
        s = math.sqrt(mass[a])
        for c in range(3): D[3*a+c, c] = s
        x, y, z = r[a]
        D[3*a:3*a+3, 3] = [0, -z*s,  y*s]
        D[3*a:3*a+3, 4] = [z*s, 0, -x*s]
        D[3*a:3*a+3, 5] = [-y*s, x*s, 0]
    Q, _ = np.linalg.qr(D)
    keep = [i for i in range(6) if np.linalg.norm(Q[:, i]) > 1e-8]
    P = np.eye(3*n) - Q[:, keep] @ Q[:, keep].T
    w = np.linalg.eigvalsh(P @ Hmw @ P)
    # Drop the projected-out modes by SMALLEST |eigenvalue|, not smallest signed
    # value.  At a saddle the imaginary mode is the most negative eigenvalue, so
    # taking the lowest 6 silently discards the reaction coordinate and keeps a
    # spurious near-zero rotation in its place.
    order = np.argsort(np.abs(w))
    w = np.sort(w[order[len(keep):]])
    return np.array([math.copysign(math.sqrt(abs(v)) * CM, v) for v in w])

def rot_const(mass, xyz):
    com = (mass[:, None]*xyz).sum(0)/mass.sum(); r = xyz - com
    I = np.zeros((3, 3))
    for a in range(len(mass)):
        x, y, z = r[a]; m = mass[a]
        I += m*np.array([[y*y+z*z, -x*y, -x*z], [-x*y, x*x+z*z, -y*z], [-x*z, -y*z, x*x+y*y]])
    return np.linalg.eigvalsh(I)                     # amu*bohr^2

def qvib(freqs, T):
    """Vibrational partition function INCLUDING zero point, real modes only."""
    lnq = 0.0
    for v in freqs:
        if v <= 0: continue          # the imaginary reaction coordinate is not a mode
        if v < 10.0:
            print(f"    WARNING: real mode at {v:.2f} cm-1 - harmonic Q is unreliable here")
        u = v*HC_K/T
        lnq += -u/2 - math.log1p(-math.exp(-u))
    return lnq

def main(re_f, ts_f, hidx, T=310.15):
    out = []
    def say(s=""): out.append(s); print(s)

    say("H/D kinetic isotope effect, ascorbate__sqa")
    say(f"transferring atom index {hidx} (0-based), T = {T} K")
    say("=" * 70)

    data = {}
    for tag, f in (("reactant complex", re_f), ("saddle", ts_f)):
        el, mass, xyz, H, orca = parse(f)
        assert el[hidx] == "H", f"atom {hidx} is {el[hidx]}, not H"
        mine = frequencies(mass, xyz, H)
        # validation against ORCA's own numbers
        o = np.array(sorted(v for v in orca if abs(v) > 1e-6))
        m = np.array(sorted(mine))
        k = min(len(o), len(m))
        dev = np.abs(o[-k:] - m[-k:]).max()
        say(f"\n{tag}  ({f})")
        say(f"  atoms {len(el)}   my modes {len(mine)}   ORCA's nonzero {len(o)}")
        say(f"  VALIDATION vs ORCA's published frequencies: max |df| = {dev:.4f} cm-1")
        if dev > 1.0: say("  *** machinery disagrees with ORCA - stop and investigate ***")
        md = mass.copy(); md[hidx] = M_D
        deut = frequencies(md, xyz, H)
        imag_h = [v for v in mine if v < -1]; imag_d = [v for v in deut if v < -1]
        say(f"  imaginary: H {len(imag_h)}" + (f" at {imag_h[0]:.2f}" if imag_h else "") +
            f"   D {len(imag_d)}" + (f" at {imag_d[0]:.2f}" if imag_d else "") + " cm-1")
        data[tag] = dict(mass=mass, md=md, xyz=xyz, h=mine, d=deut,
                         ih=imag_h[0] if imag_h else None, idd=imag_d[0] if imag_d else None)

    R, S = data["reactant complex"], data["saddle"]
    # rotational contribution: product of principal moments, to the 1/2
    def lnqrot(mass, xyz):
        I = rot_const(mass, xyz)
        return 0.5*math.log(I.prod())
    ln_rot = (lnqrot(S["mass"], S["xyz"]) - lnqrot(S["md"], S["xyz"])) \
           - (lnqrot(R["mass"], R["xyz"]) - lnqrot(R["md"], R["xyz"]))
    ln_vib = (qvib(S["h"], T) - qvib(S["d"], T)) - (qvib(R["h"], T) - qvib(R["d"], T))
    kie_sc = math.exp(ln_rot + ln_vib)

    say("\n" + "=" * 70)
    say("SEMICLASSICAL (no tunnelling)")
    say(f"  rotational contribution   {math.exp(ln_rot):8.4f}")
    say(f"  vibrational + ZPE         {math.exp(ln_vib):8.4f}")
    say(f"  translational             {1.0:8.4f}   (cancels: same formula both sides)")
    say(f"  KIE_semiclassical       = {kie_sc:8.3f}")

    # Wigner tunnelling
    def wig(v): return 1 + (abs(v)*HC_K/T)**2/24
    kh, kd = wig(S["ih"]), wig(S["idd"])
    say("\nWIGNER TUNNELLING")
    say(f"  imaginary freq   H {S['ih']:9.2f}   D {S['idd']:9.2f} cm-1")
    say(f"  kappa            H {kh:9.4f}   D {kd:9.4f}")
    say(f"  kappa_H/kappa_D  = {kh/kd:.4f}")
    say(f"\n  KIE (Wigner)     = {kie_sc*kh/kd:.3f}")
    io.open(sys.argv[4] if len(sys.argv) > 4 else "kie_out.txt", "w",
            encoding="utf-8", newline="\n").write("\n".join(out) + "\n")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]))
