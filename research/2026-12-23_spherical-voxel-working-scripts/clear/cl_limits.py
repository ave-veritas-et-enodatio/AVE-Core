"""Q1420 to Q1422, Q1424, Q1428: what voxel size is left.

Fog: electrons of 2.3 PeV go round at the Crab in 112 microgauss on a radius R, and have to fly about that far. Cloudiness w0 (ks)^2 gives a way of
6 pi/(k^6 s^5 w0); w (ks)^4 gives 6 pi/(k^8 s^7 w).
Pace: E^2 = m^2 + k^2 [1 + pull m s - b (ks)^2]. An electron faster than light sheds its energy: at every k up to that of 2.3 PeV
(pull m s) k^2/m^2 - 3 b s^2 k^4/m^2 has to stay under 1. The same size is taken as the limit on the slow side; the limit in print for a term
b of either sign, 2e16 GeV, is 0.8 of it. The sign of the pull is that of the weight against the tie, and both are tried.
Writes out/limits.json."""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
HBARC, ME, ALPHA = 1.973269804e-7, 510998.95, 7.2973525643e-3           # eV m, eV
E0, B = 2.3e15, 112e-10                                                 # eV, tesla
K0 = E0 / HBARC
R = E0 / (299792458.0 * B)                                              # radius of the turn
ONE = ME / E0 ** 2 * HBARC                                              # m/k^2 as a length: 1.906e-32 m
CEIL = 3.5e-29 * 2 / np.sqrt(3)                                         # the four-port ceiling as a cube's side
PLANCK = 1.616255e-35


def fog6(w):
    return (6 * np.pi / (K0 ** 6 * w * R)) ** (1 / 5)


def fog8(w):
    return (6 * np.pi / (K0 ** 8 * w * R)) ** (1 / 7)


def passes(x, bs, pull, f=np.linspace(0.01, 1, 400)):
    """x: the cube's side in units of ONE; bs: b along the least and the most favored way"""
    for b in bs:
        d = pull * x * f ** 2 - 3 * b * (x * f ** 2) ** 2
        if d.max() > 1 or d.min() < -1:
            return False
    return True


def side(bs, pull):
    """the largest side up to which every side passes"""
    x = np.geomspace(1e-3, 1e4, 4000)
    ok = np.array([passes(q, bs, pull) for q in x])
    return float(x[np.argmin(ok)] * ONE) if not ok.all() else np.inf


def main():
    long, order, four, many = (json.load(open(os.path.join(OUT, q))) for q in ("long.json", "order.json", "four.json", "count.json"))
    out = dict(turn=R, one=ONE, ceiling=CEIL, k0=K0, nets={})
    print(f"radius {R:.2e} m, m/k^2 {ONE:.3e} m, ceiling as a cube {CEIL:.2e} m")
    r = np.array(long["r"])
    fine = np.round(np.arange(0.1, 3.0001, 0.02), 3)
    for name, key in (("ports", "ports216"), ("foam", "foam343")):
        L = long[key]
        b, pull, w0 = (np.interp(fine, r, np.array(L[q])) for q in ("b", "pull", "w0"))
        b = np.interp(fine ** 2, r ** 2, np.array(L["b"]))                  # b goes nearly as a constant less a square
        cross = float(np.sqrt(np.interp(0, -np.array(L["b"]), r ** 2)))
        up = [side([q], p) for q, p in zip(b, pull)]
        dn = [side([q], -p) for q, p in zip(b, pull)]
        i1 = int(np.argmin(np.abs(fine - 1)))
        j = int(np.argmax(np.maximum(up, dn)))
        out["nets"][name] = dict(r=fine.tolist(), up=up, down=dn, cross=cross, at_1=[up[i1], dn[i1]], best=max(max(up), max(dn)), best_r=float(fine[j]),
                                 fog_at_1=fog6(many["w0_" + name][0]), fog_least=fog6(w0[0]), b_only_at_1=ONE / np.sqrt(3 * abs(b[i1])),
                                 slope=float(np.interp(cross, fine, np.gradient(b, fine))))
        o = out["nets"][name]
        print(f"{name}: b nought at r = {cross:.3f}, slope {o['slope']:.2f}; r = 1: {up[i1]:.2e} or {dn[i1]:.2e} m (b alone {o['b_only_at_1']:.2e});"
              f" best {o['best']:.2e} m at r = {o['best_r']}; fog {o['fog_at_1']:.2e} m at r = 1, {o['fog_least']:.2e} at r = 0.1")
        print("   r:", [f"{q:.2f}" for q in fine[::10]], "\n   up:", [f"{q:.1e}" for q in up[::10]], "\n   down:", [f"{q:.1e}" for q in dn[::10]])
    for name in ("four", "six"):
        rows = order[name]["rows"]
        rr = np.array([q["r"] for q in rows])
        lo, hi = (np.interp(fine ** 2, rr ** 2, [q[z] for q in rows]) for z in ("least", "most"))
        use = fine >= 0.25
        up = [side([a, c], q) for a, c, q in zip(lo[use], hi[use], fine[use])]
        dn = [side([a, c], -q) for a, c, q in zip(lo[use], hi[use], fine[use])]
        i1 = int(np.argmin(np.abs(fine[use] - 1)))
        j = int(np.argmax(np.maximum(up, dn)))
        out["nets"][name] = dict(r=fine[use].tolist(), up=up, down=dn, at_1=[up[i1], dn[i1]], best=max(max(up), max(dn)), best_r=float(fine[use][j]))
        o = out["nets"][name]
        print(f"{name} ports in order: r = 1: {up[i1]:.2e} or {dn[i1]:.2e} m; best {o['best']:.2e} m at r = {o['best_r']}")
    # both dials set to one part in a hundred: the weight a quarter turn from the tie, the strength at the crossing
    for name in ("ports", "foam"):
        o = out["nets"][name]
        o["two_dials"] = ONE / np.sqrt(3 * abs(o["slope"]) * 0.01 * o["cross"])
        o["how_close"] = (ONE / CEIL) ** 2 / 3 / abs(o["slope"]) / o["cross"]
        print(f"{name}: with the weight a quarter turn from the tie and the strength within 1 per cent: {o['two_dials']:.2e} m; at the ceiling the strength"
              f" would have to be right to {o['how_close']:.1e}, and that quarter turn to {ONE/CEIL:.1e}")
    # rule 3: three paces, no pull; b in units of each net's own s, brought to that of the four-port voxels
    bl, bv, bc = 0.129, four["ports"][-1]["b"], four["foam"][-1]["b"]
    to = (four["foam"][5]["N"] / four["ports"][5]["N"]) ** (2 / 3)
    w8 = dict(voxels=four["ports"][-1]["g"] / four["ports"][-1]["ks"] ** 4, corners=four["foam"][-1]["g"] / four["foam"][-1]["ks"] ** 4)
    out["rule3"] = dict(b=[bl, bv, bc / to], side=ONE / np.sqrt(3 * bc / to), fog=[fog8(0.6), fog8(w8["voxels"]), fog8(w8["corners"]) * np.sqrt(to)])
    print("rule 3: b of light, voxels, corners in one measure:", np.round(out["rule3"]["b"], 3), f"side {out['rule3']['side']:.2e} m; fog", [f"{q:.1e}" for q in out["rule3"]["fog"]])
    out["planck"] = PLANCK
    json.dump(out, open(os.path.join(OUT, "limits.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
