"""The two ends for a voxel's width: from above the hardest cosmic rays, electrons and light, from below gravity (Q1468 to Q1470, Q2559 to Q2568).

If light falls behind (b > 0): a nucleus of A nucleons, each with the push p = E/A, sheds light of w p. That is deep scattering read backward: the light has too little
energy for its push, by b (ks)^2 k, and the nucleus takes a hard blow. With Lam = 2 b (s p/hbar c)^2 (p/m)^2 the parton that is hit needs a share x >= w/(1 - 1/(Lam w^2))
of a nucleon's push. How often a nucleus has such a parton is measured (a fall of exp(-7..20 (x-1)) beyond one nucleon's share); the way is 300 pc at the least.
(The formula and the measured fall are those of the independent check of section 9PD; the program is my own.)
If light runs ahead (b < 0): hard light may split into three or fall apart into a pair; and what runs ahead inside the ray gives the ray more energy than its softer
pieces need: |b| times the mean cube of the partons' shares. Those means are read back from the limits of Gagnon and Moore (hep-ph/0404196) for a proton at 3e11 GeV.
From below: sliding costs 2.97 hbar/(c s^2) against gravity's own c^3/(16 pi G).

oz_ends.py      writes out/ends.json"""
import json
import os

import oz_lib as oz
import numpy as np
from scipy.optimize import brentq

HC, LP, ALPHA = 1.973269804e-7, 1.616255e-35, 1 / 137.036                    # eV m, m
M_N, M_E = 0.93827209e9, 0.51099895e6                                        # eV
JOULE = 1.602176634e-19
PC = 3.0857e16
SLIDE = 2.97
RAY, RAY_LOW, MANY = 3.2e20, 2.26e20, 1.0e20                                 # the hardest, the same one error lower, and an energy with dozens of rays
KINDS = dict(proton=1, helium=4, iron=56, lead=208)
LIGHT_SPLITS, LIGHT_DECAYS = 1.73e26, 9.09e24                                # eV, arXiv 2611.14028
CRAB = 2.3e15
SHARE_GAUGE = M_N ** 2 / 6 / (3e20) ** 4 * (6e30) ** 2                       # mean cube of the shares of gluons and light together, from K_1 < 1/(6e21 GeV)^2
SHARE_HALVES = M_N ** 2 / 6 / (3e20) ** 4 * (1.6e31) ** 2                    # of quarks, from K_1/2 < 1/(1.6e22 GeV)^2


def lam(b, s, E, A):
    p = E / A
    return 2 * b * (s * p / HC) ** 2 * (p / M_N) ** 2


def width(L, b, E, A):
    p = E / A
    return np.sqrt(L / (2 * b)) * (M_N / p) * HC / p


def partons(x, fall):
    """structure function of a nucleon in a nucleus, 0.001 at x = 1 with a measured fall beyond; a rough curve below"""
    return np.where(x < 1, 0.35 * np.clip(1 - x, 0, 1) ** 3 + 1e-3, 1e-3 * np.exp(-fall * np.minimum(x - 1, 40)))


W = np.geomspace(0.02, 30, 700)


def shed(L, E, A, fall, energy=False, soft=0.0):
    """hard waves of light shed per metre (each over `soft` nucleons' push), or the energy lost per metre as a share of the whole"""
    p = E / A
    if A == 1:
        f2, top = (lambda x: 0.35 * np.clip(1 - x, 0, 1) ** 3), 1.0
    else:
        f2, top = (lambda x: partons(x, fall)), float(A)
    w = W[(L * W ** 2 > 1.0001) & (W > soft)]
    x0 = w / (1 - 1 / (L * w ** 2))
    ok = x0 < top
    w, x0 = w[ok], x0[ok]
    if len(w) < 2:
        return 0.0
    t = np.linspace(0, 1, 160)[None] ** 2
    x = x0[:, None] + t * np.minimum(top - x0, 14 / fall if A > 1 else 9)[:, None]
    z = w[:, None] / x
    I = np.trapezoid(f2(x) / x ** 2 * (1 + (1 - z) ** 2) / z, x, axis=1)
    gap = L * M_N ** 2 * w ** 3 / (2 * p) / HC                               # energy to spare, per metre
    g = ALPHA * A * gap * I
    return float(np.trapezoid(g * (w * p / E if energy else 1), w))


def widest(b, E, A, fall, way, few=10):
    f = lambda t: np.log(max(shed(10 ** t, E, A, fall, soft=0.3 if A > 1 else 0.02) * way / few, 1e-280))
    lo, hi = (-3.2, 2.0) if A > 1 else (0.5, 3)
    if f(lo) > 0:
        return width(10 ** lo, b, E, A), 10 ** lo
    L = 10 ** brentq(f, lo, hi, xtol=1e-3)
    return width(L, b, E, A), L


def main():
    out = {}
    print(f"mean cube of shares read back: gluons and light {SHARE_GAUGE:.2e}, quarks {SHARE_HALVES:.2e}, together {SHARE_GAUGE + SHARE_HALVES:.2e} (their table: 5.46e-3)")
    down = {"all three of gravity's terms by hand": 1.0, "bending alone, measured directly, two errors": 0.011 + 2 * 0.018, "bending alone, closest published limit": 0.0035}
    g = {k: float(np.sqrt(16 * np.pi * SLIDE / d)) for k, d in down.items()}
    print("gravity's end, Planck lengths:", {k: round(v, 1) for k, v in g.items()})
    out["gravity"] = g
    slow = dict(at_rest=0.0268, good_order=0.0121, wide_3=0.0175, wide_09=0.0065, held_3=0.041, held_09=0.048)
    out["behind"] = {}
    print("\nlight falls behind: widest voxel in Planck lengths, over the falls 7 to 20 and ways of 300 pc to 10 Mpc")
    for name, b in slow.items():
        for kind, A in KINDS.items():
            row = []
            for E in (RAY, RAY_LOW, MANY):
                v = [widest(b, E, A, fall, way)[0] / LP for fall in ((7, 16, 20) if A > 1 else (16,)) for way in (300 * PC, 1e7 * PC)]
                row.append((min(v), max(v)))
            out["behind"][f"{name}, {kind}"] = row
            print(f"  b = {b:.4f} ({name}), {kind:7s}: " + "; ".join(f"{E:.2e} eV {r[0]:.2g} to {r[1]:.2g}" for E, r in zip((RAY, RAY_LOW, MANY), row)))
        s = np.sqrt(6.75 / (2 * b)) * M_E / CRAB * HC / CRAB
        out["behind"][f"{name}, electrons"] = s / LP
        print(f"  b = {b:.4f}: electrons of 2.3 PeV that do not fall behind themselves leave {s:.2e} m, {s / LP:.0f} Planck lengths")
    print("\nhow small b has to be at gravity's ends, kindest and strictest reading for the hardest ray")
    out["by hand, behind"] = {}
    for k, s in g.items():
        for kind in ("iron", "lead", "proton"):
            A = KINDS[kind]
            L = [widest(0.02, RAY, A, fall, way)[1] for fall in ((7, 16, 20) if A > 1 else (16,)) for way in (300 * PC, 1e7 * PC)]
            b = [v / lam(1.0, s * LP, RAY, A) for v in (min(L), max(L))]
            out["by hand, behind"][f"{k}, {kind}"] = b
            print(f"  {k}, {kind}: b under {b[0]:.1e} to {b[1]:.1e}: 1 part in {0.0268 / b[1]:.2g} to {0.0268 / b[0]:.2g} of the slowing at rest, 1 in {0.0065 / b[1]:.2g} to {0.0065 / b[0]:.2g} of the least found")
    print("\nlight runs ahead: widest voxel in Planck lengths")
    out["ahead"] = {}
    for b in (0.01, 0.027, 0.040, 0.084, 0.125, 0.216, 1.0):
        split, decay = (HC / e / np.sqrt(2 * b) / LP for e in (LIGHT_SPLITS, LIGHT_DECAYS))
        row = dict(splits=split, decays=decay)
        for kind, A in KINDS.items():
            p = RAY / A
            for who, share in (("gluons and light", SHARE_GAUGE), ("all parts", SHARE_GAUGE + SHARE_HALVES)):
                row[f"{kind}, {who}"] = float(np.sqrt(1 / 6 / (b * share)) * (M_N / p) * HC / p / LP)
        out["ahead"][str(-b)] = row
        print(f"  b = -{b}: " + ", ".join(f"{k} {v:.3g}" for k, v in row.items()))
    s = 12.2 * LP
    for b in (0.0065, 0.0175, 0.0268):
        L = lam(b, s, RAY, 56)
        r = shed(L, RAY, 56, 16, energy=True)
        r2 = shed(L, RAY, 56, 7, energy=True)
        print(f"\nan iron nucleus of {RAY * JOULE:.1f} J on voxels of 12.2 Planck lengths, b = {b}: Lam = {L:.1f}; at first it loses a share of {r:.3g} (fall 16) or {r2:.3g} (fall 7) of its energy a metre")
        left = []
        for fall in (7, 16, 20):                                             # followed down: with less energy it sheds more slowly
            E, x, at = RAY, 0.0, {}
            while x < 1.0 and E > 0.02 * RAY:
                q = shed(lam(b, s, E, 56), E, 56, fall, energy=True)
                step = min(0.02 / max(q, 1e-9), 1.0 - x)
                E, x = E * np.exp(-q * step), x + step
                if E < 0.5 * RAY and "half" not in at:
                    at["half"] = x
            left.append((at.get("half", np.inf), E / RAY))
        out[f"followed, b = {b}"] = left
        ends_ = [np.sqrt(widest(b, RAY, 56, fall, way)[0] / s) for fall in (7, 16, 20) for way in (300 * PC, 1e7 * PC)]     # the end of the way: where it stops shedding
        out[f"arrives, b = {b}"] = [min(ends_), max(ends_)]
        print(f"  at the end of its way it has {min(ends_):.2f} to {max(ends_):.2f} of its energy left, {min(ends_) * RAY * JOULE:.0f} to {max(ends_) * RAY * JOULE:.0f} J")
        print("  followed down, for falls of 7, 16 and 20: half gone after " + ", ".join(f"{h:.3f}" for h, _ in left) + " m; left after a metre " + ", ".join(f"{e:.2f}" for _, e in left))
    # with the square's term set to nought: pace = 1 - d (ks)^4
    for d in (0.0003, 0.0036, 0.01):
        row = {}
        for kind in ("proton", "iron"):
            p = RAY / KINDS[kind]
            w = 2 / 3 if kind == "proton" else 4.0
            need = 0.5 * (M_N / p) ** 2 * (w / (1 - w) if kind == "proton" else 6.6 * w / (6.6 - w))
            row[kind] = (need / (d * w ** 5)) ** 0.25 * HC / p / LP
        print(f"fourth power alone, pace 1 - {d} (ks)^4: " + ", ".join(f"{k} {v:.0f} Planck lengths" for k, v in row.items()))
        out[f"fourth power {d}"] = row
    # the example voxel of 3.5e-29 m, and what a voxel of 12.2 Planck lengths holds
    wide = 3.5e-29
    b = 2.8e-4 * (s / wide) ** 2
    beat = HC / s * JOULE
    out["example voxel"] = dict(planck_lengths=wide / LP, b_under=b, one_part_in=0.0268 / b)
    out["beat at 12.2"] = beat
    print(f"\na voxel of 3.5e-29 m is {wide / LP:.2g} Planck lengths; for iron b would have to be under {b:.1e} there, 1 part in {0.0268 / b:.1e}")
    for M in (0.9, 3.0):
        rate = oz.sway(M)[0]
        print(f"trembling at an inertia of {M}: rate {rate:.2f} c/s, {1.5 * rate:.1f} beats a voxel, {1.5 * rate * beat:.2e} J at 12.2 Planck lengths, {1.5 * rate * 903.3:.0f} J at 3.5e-29 m; sway {np.sqrt(oz.sway(M)[1]):.3f} s in each direction")
    json.dump(out, open(os.path.join(oz.OUT, "ends.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
