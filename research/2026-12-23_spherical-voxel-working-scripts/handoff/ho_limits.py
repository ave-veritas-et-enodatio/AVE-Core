"""Q2725, Q2727, Q2728, Q2731, Q2732, Q2735 in meters, joules and beats, from the stored sums. Writes out/limits.json.

s is the side of a cube with a voxel's mean room, S an unevenness without memory: its scatter over a room of one voxel.
  push on the weight, on the level   1/way = S^2 k^2 s / 2 pi        a fast electron (section 9QA);   S^2 s m^2 / pi for a slow one
  one tick alike                     1/way = S^2 k^4 s^3 / 2 pi      the store at a corner is off, half of all directions
  what is left with matched pulls    1/way = W k^6 s^5 / 6 pi        ho_fog.py
  a plain wave, seams alike          1/way = S^2 k^4 s^3 / 4 pi      S^2 already the mean over directions
Each S^2 and W is what boxes with a fixed number of voxels give plus what a changing number adds (ho_count.py); "fixed" is the first alone.
Pace: E^2 = m^2 + k^2 [1 + p ms - b (ks)^2], here in cubes of a corner's room; the Crab's electrons ask for |p ms (k/m)^2 - 3 b s^2 k^4/m^2| < 1 up to 2.3 PeV."""
import json
import os

import ho_net as ho
import numpy as np

HBARC, ME, EV, C = 1.973269804e-7, 510998.95, 1.602176634e-19, 299792458.0
K0, TURN = 2.3e15 / HBARC, 2.3e15 / (C * 112e-10)
KL, LEP = 98e9 / HBARC, 5 * 3600 * C                                                       # the LEP ring, 98 GeV, some 5 hours
M = ME / HBARC
ONE, PLANCK, WIDEST = M / K0 ** 2, 1.616255e-35, 3.5e-29
beat = lambda s: HBARC * EV / s
load = lambda n: json.load(open(os.path.join(ho.OUT, n)))
short = lambda v: {a: short(b) for a, b in v.items()} if isinstance(v, dict) else [short(b) for b in v] if isinstance(v, list) else float(f"{v:.3g}")


def pace(b, p, f=np.linspace(0.005, 1, 800), s=np.geomspace(1e-34, 1e-27, 4000)):
    """largest cube (of a corner's room) that keeps pace at every speed up to 2.3 PeV"""
    ok = [np.abs(p * q / ONE * f ** 2 - 3 * b * (q / ONE) ** 2 * f ** 4).max() < 1 for q in s]
    return float(s[np.argmin(ok)])


def study(kind, box, corner, fog, nxt, count):
    n = lambda r: r["drawings"]
    rows = [box[kind][v] for v in ("54", "125", "216")]
    mean = lambda f: float(np.average([f(r) for r in rows], weights=[n(r) for r in rows]))
    sq = lambda f: float(np.average([f(r) ** 2 for r in rows], weights=[n(r) for r in rows]))
    c = count[kind]
    g = [v for size in ("1000", "4000") for q, v in c[f"G {size}"].items() if float(q) < 0.9]
    G = 1.0 if kind == "evened" else float(np.average([v[0] for v in g], weights=[1 / v[1] ** 2 for v in g]))
    slope = c["d ln / d ln number"]
    way2 = lambda S2, k, s: 2 * np.pi / (S2 * k * k * s)
    # all seams alike
    push = mean(lambda r: r["alike"]["weight"])
    S2f = sq(lambda r: r["alike"]["S_weight"][0]) + sq(lambda r: r["alike"]["S_level"][0])
    S2 = S2f + G * (0.0 if kind == "evened" else push * slope["push"]) ** 2                     # evened foams are alike at every density but for their size
    P2f = sq(lambda r: r["plain"]["S"])
    P2 = P2f + G * (slope["store"] ** 2 + slope["stiffness"] ** 2 / 3)
    plain = lambda S2, s: 4 * np.pi / (S2 * K0 ** 4 * s ** 3)
    need = np.sqrt(2 * np.pi / (K0 ** 2 * WIDEST * TURN))
    pull = corner[kind]["pull"]
    right = float(pull * np.sqrt(need / np.sqrt(S2)))
    alike = dict(push_beats=push, push_J=push * beat(WIDEST), S=float(np.sqrt(S2)), S_fixed=float(np.sqrt(S2f)), crab_way=way2(S2, K0, WIDEST), lep_way=way2(S2, KL, WIDEST), gev_way=way2(S2, 1e9 / HBARC, WIDEST),
                 slow_way=np.pi / (S2 * WIDEST * M * M), crab_way_planck=way2(S2, K0, PLANCK), lep_way_planck=way2(S2, KL, PLANCK), lep_size=2 * np.pi / (S2 * KL ** 2 * LEP),
                 S_plain=float(np.sqrt(P2)), S_plain_fixed=float(np.sqrt(P2f)), plain_way=plain(P2, WIDEST), plain_over_electron=plain(P2, WIDEST) / way2(S2, K0, WIDEST),
                 price_right_to=need, pull=pull, pulls_right_to=right, angles_right_to_degrees=float(np.degrees(right * np.sqrt(2 / 5))))
    # the triangle's strengths
    cube = ho.CORNERS[kind] ** (-1 / 3)
    out = dict(G=G, alike=alike)
    drawn = dict(zip(("64", "125", "216"), (48, 24, 12)))
    for name in ("stop", "through"):
        fixed = float(np.average([fog[kind][v][name]["W"] for v in drawn], weights=list(drawn.values())))
        W = fixed + G * c[f"W for G = 1, {name}"][0]
        size = lambda W: float((6 * np.pi / (W * K0 ** 6 * TURN)) ** 0.2)
        s = size(W)
        b, p = fog[kind]["64"][name]["b"], nxt[f"pull {kind}"][name][0]
        out[name] = dict(W_fixed=fixed, W=W, w0_corner_fixed=fixed / cube ** 5, size_fixed=size(fixed), size=s, corner_cube=s * cube, way=TURN * (s / WIDEST) ** 5, way_12=TURN * (s / 1.2e-29) ** 5, way_38=TURN * (s / 3.8e-29) ** 5,
                         b=b, p=p, pace=sorted(pace(b, q) / cube for q in (p, -p)))
    t2 = c["w fixed"] ** 2 + G * (1 / 3 if kind == "evened" else slope["ticks"]) ** 2
    seen = c["ticks 1000"]["0.628"]
    tick = lambda S2, s: 2 * np.pi / (S2 * K0 ** 4 * s ** 3)
    out["ticks"] = dict(S=float(np.sqrt(t2)), S_seen=float(np.sqrt(seen[0])), S_seen_pm=float(seen[1] / 2 / np.sqrt(seen[0])), size=float((tick(t2, 1.0) / TURN) ** (1 / 3)), way=tick(t2, WIDEST))
    out["told apart"] = (out["through"]["b"] - out["stop"]["b"]) / 2 * (K0 * WIDEST * cube) ** 2
    off = lambda name, sign, s: sign * out[name]["p"] * M * s * cube / 2 - 1.5 * out[name]["b"] * (K0 * s * cube) ** 2             # how much faster than Einstein's law has it
    fine = 3.0e-32                                                                                                               # voxels on which both rules keep pace
    out["told apart, fine voxels"] = dict(voxel=fine, allowed=M ** 2 / K0 ** 2 / 2, stop=[off("stop", q, fine) for q in (1, -1)], through=[off("through", q, fine) for q in (1, -1)])
    return out


if __name__ == "__main__":
    box, corner, nxt, count = load("box.json"), load("corner.json"), load("next.json"), load("count.json")
    fog = {k: load(f"fog_{k}.json") for k in ("evened", "fell", "kelvin")}
    out = dict(crab=dict(k=K0, turn=TURN), lep=dict(k=KL, way=LEP), beat=beat(WIDEST), nucleon="a proton is some 1.7e-15 m across, an atom some 1e-10 m")
    print(f"2.3 PeV: k {K0:.4e} /m, one turn {TURN:.2e} m;  98 GeV: k {KL:.4e} /m, 5 h {LEP:.2e} m;  a beat at 3.5e-29 m {beat(WIDEST):.0f} J")
    for kind in ("evened", "fell"):
        out[kind] = study(kind, box, corner, fog, nxt, count)
        print("\n" + kind)
        for k, v in out[kind].items():
            print("  ", k, short(v))
    own = (0.0018, 0.010)                                                                    # section 9QA, the electron's own field, beats a voxel
    out["own field"] = {str(S): dict(lep=2 * np.pi / (S ** 2 * KL ** 2 * WIDEST), size_lep=2 * np.pi / (S ** 2 * KL ** 2 * LEP)) for S in own}
    print("\nown field (section 9QA) at 98 GeV:", short(out["own field"]))
    k = fog["kelvin"]["54"]
    cube = ho.CORNERS["kelvin"] ** (-1 / 3)
    out["kelvin"] = {n: dict(b=k[n]["b"], by_way=k[n]["by_way"]) for n in ("stop", "through")}
    out["kelvin"]["told apart"] = (k["through"]["b"] - k["stop"]["b"]) / 2 * (K0 * WIDEST * cube) ** 2
    print("kelvin", short(out["kelvin"]))
    json.dump(out, open(os.path.join(ho.OUT, "limits.json"), "w"), indent=1)
