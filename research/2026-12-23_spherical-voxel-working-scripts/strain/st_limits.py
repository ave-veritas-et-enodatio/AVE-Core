"""All of Q2700 to Q2713 in meters, joules and beats, from the stored sums. Writes out/limits.json.

Fog: an electron wave k that meets an uneven push without memory is thrown off its way at a rate given by the golden rule. With a scatter of S a voxel (beats):
  weight   1/way = S^2 k^2 s / 2 pi      (turns one half into the other, half of all directions)
  level    the same
  step     1/way = w k^4 s^3 / 6 pi      w = 6 <|k'.(half of k + k').push|^2> over both directions, as in section 9UB
Pace: E^2 = m^2 + k^2 [1 + p ms - b (ks)^2]; the Crab's electrons ask for |p ms (k/m)^2 - 3 b s^2 k^4/m^2| < 1 at every k up to that of 2.3 PeV."""
import glob
import json
import os
import sys

import numpy as np

import st_box as sb

HERE = sb.HERE
OUT = os.path.join(HERE, "out")
HBARC, ME, EV, ALPHA = 1.973269804e-7, 510998.95, 1.602176634e-19, 1 / 137.035999
E0, B, C = 2.3e15, 112e-10, 299792458.0
K0, TURN = E0 / HBARC, E0 / (C * B)
ONE, PLANCK, LAM = ME / E0 ** 2 * HBARC, 1.616255e-35, HBARC / ME
CUBE = 3.5e-29                                                                             # the branch's ceiling, taken as the side of a cube
AP = ALPHA / np.pi
beat = lambda s: HBARC * EV / s                                                            # in joules


def load(name):
    return json.load(open(os.path.join(OUT, name)))


def side(b, p, f=np.linspace(0.005, 1, 800), s=np.geomspace(1e-34, 1e-27, 4000)):
    """largest cube that keeps pace at every speed; b and p are functions of the share f of 2.3 PeV and of the cube's side"""
    ok = [np.abs(p(f, q) * q / ONE * f ** 2 - 3 * b(f, q) * (q / ONE) ** 2 * f ** 4).max() < 1 for q in s]
    return float(s[np.argmin(ok)])


def main():
    out = {}
    even, light, law = load("even.json"), load("light.json"), load("log.json")
    print(f"2.3 PeV: k {K0:.4e} per m, one turn {TURN:.3e} m, m/k^2 {ONE:.4e} m, k times {CUBE} m = {K0*CUBE:.3e}")

    # ---- how strong, and where
    g0, g1 = 0.2527310098, 0.2527310098 - 1 / 6
    e2 = sb.E2
    out["even net"] = dict(field_beats=e2 * g0 / 2, field_J=e2 * g0 / 2 * beat(CUBE), own_walls=(6 / 36 / 2) / (g0 / 2), next=g1 / g0, saved=e2 / 6, saved_J=e2 / 6 * beat(CUBE), step=0.5)
    print("even net", {k: round(v, 4) for k, v in out["even net"].items()})
    rows = {}
    for f in sorted(glob.glob(os.path.join(OUT, "uneven_*_1.json"))):
        d = json.load(open(f))
        L = d["n"] ** (1 / 3)
        own = np.array([x["volt"] for x in d["all"]]) + 2.837297 / 4 / np.pi / L                     # the box's own images taken off
        nx = np.array([x["next_diff"] for x in d["all"]])
        rows[d["n"]] = dict(field_beats=float(e2 * own.mean() / 2), differs=float(np.mean([x["volt_scatter"] for x in d["all"]]) / own.mean()), next=float(1 - nx.mean() / own.mean()),
                            saved=float(e2 * np.mean([x["save"] for x in d["all"]])), saved_by_area=float(e2 * np.mean([x["save_by_area"] for x in d["all"]])), step=float(np.mean([x["hop"] for x in d["all"]])),
                            step_by_area=float(np.mean([x["hop_by_area"] for x in d["all"]])), walls=float(np.mean([x["walls"] for x in d["all"]])))
        print("bubbles", d["n"], {k: round(v, 4) for k, v in rows[d["n"]].items()})
    out["bubbles"] = rows

    # ---- pace
    x, y, z = law["law"]["x"], law["law"]["y"], law["law"]["z"]
    bl = light["b"]
    lng = json.load(open(os.path.join(HERE, "..", "clear", "out", "long.json")))
    r_, b_ = np.array(lng["r"]), np.array(lng["foam343"]["b"])
    use = (r_ >= 0.5) & (r_ <= 1.5)                                                                # weaker ties leave slow waves close by
    slope_r, bh = np.polyfit(r_[use] ** 2, b_[use], 1)
    b1, p1 = float(np.interp(1.0, r_, b_)), float(np.interp(1.0, r_, lng["foam343"]["pull"]))
    rr, bh = float(-slope_r), float(bh)                                                            # what the tie at strength 1 takes off the hop's own b
    print(f"bubbles: b = {bh:.4f} - {rr:.4f} r^2, off the line by at most {np.abs(np.polyval([slope_r, bh], r_[use] ** 2) - b_[use]).max():.4f}; nought at r = {np.sqrt(bh / rr):.3f}")
    f001 = next(q for q in even["fits"] if q["r"] == 1.0 and q["way"] == "001")
    ks = K0 * CUBE
    strain_b = f001["at_1"] + f001["per_e"] * np.log(1 / ks)                                       # strain's b on the even net at the Crab's ks, strength 1, along an edge
    pull = law["pull"]
    pull_at = lambda s: pull["at_1"] + pull["per_e"] * np.log(LAM / s)                             # per_e: for a wave, or an electron, e times longer than before
    out["pace"] = dict(top_speed=f001["top_speed"], bare_b=1 / 12, strain_b_in_reach={str(p): q for p, q in zip(f001["p"], f001["strain_b"])}, strain_b_at_crab=float(strain_b), share_taken_off=float(-strain_b * 12),
                       pull_change_at_crab=float(pull_at(CUBE)), per_e=f001["per_e"])
    print("pace, even net along an edge, strength 1:", {k: v for k, v in out["pace"].items()})
    # bubbles at strength 1: the law for nets alike in every direction; the constant part is taken from the even net's mean over directions at strength 0.5 and is small
    slope1 = -AP * (x * bh - y * bl - z * rr)
    print(f"bubbles: hop's own b {bh:.4f}, at strength 1 {b1:.4f}, pull {p1:.4f}; the strain changes b by {slope1:+.2e} for a wave e times longer at strength 1")
    bare1 = min(side(lambda f, s: b1, lambda f, s: p1), side(lambda f, s: b1, lambda f, s: -p1))
    byb = [float(ONE / np.sqrt(3 * v)) for v in (1 / 12, 1 / 12 + f001["at_1"] + f001["per_e"] * np.log(1 / (K0 * 3.8e-32)))]
    out["pace"]["even net along an edge, b alone"] = byb
    print(f"   even net along an edge, b alone: {byb[0]:.3e}, with the strain {byb[1]:.3e} m")
    with1 = min(side(lambda f, s: b1 + slope1 * np.log(1 / (f * K0 * s)), lambda f, s, q=q: q * p1 * (1 + pull_at(s))) for q in (1, -1))
    out["pace"]["bubbles at strength 1"] = dict(bare=bare1, with_strain=with1, ratio=with1 / bare1, slope=float(slope1))
    print(f"   cubes at strength 1: bare {bare1:.3e}, with the strain {with1:.3e} m, {with1/bare1:.3f} times")
    # one strength set by hand, and the pull against b: the best of them, with and without the strain
    P = lambda r: float(np.interp(r, r_, lng["foam343"]["pull"]))
    few, fine = np.linspace(0.02, 1, 200), np.geomspace(1e-32, 3e-31, 1500)
    best = {}
    for on in (0, 1):
        rows = []
        for r in np.arange(0.80, 1.001, 0.005):
            slope = -AP * (x * bh - y * bl - z * rr * r * r)
            rows += [(side(lambda f, s: bh - rr * r * r + on * slope * np.log(1 / (f * K0 * s)), lambda f, s: q * P(r) * (1 + on * pull_at(s)), few, fine), float(r)) for q in (1, -1)]
        best["with_strain" if on else "bare"] = max(rows)
    out["pace"]["bubbles, best strength"] = dict(best, ratio=best["with_strain"][0] / best["bare"][0])
    print("   cubes at the best single strength:", out["pace"]["bubbles, best strength"])
    tuned = AP * ((z - x) * bh + y * bl)                                                              # at the strength that sets b to nought
    tuned0 = AP * (z - x) * bh                                                                        # and light's own lag cured as well
    allowed = lambda f, s: (ONE / s) ** 2 / 3 / f ** 4
    half = tuned * np.log(2) / allowed(0.5, CUBE)

    def ceiling(slope):
        d = np.linspace(0, 0.2, 2001)[:, None]
        lx = np.linspace(0, 6, 6001)[None]
        worst = (np.abs(lx - d) * np.exp(-4 * lx)).max(1).min()
        return float(ONE / np.sqrt(3 * slope * worst)), float(worst)
    out["set by hand"] = dict(slope=float(tuned), slope_light_cured=float(tuned0), half_energy_over_allowed=float(half), half_light_cured=float(tuned0 * np.log(2) / allowed(0.5, CUBE)), ceiling=ceiling(tuned)[0], ceiling_light_cured=ceiling(tuned0)[0], worst=ceiling(tuned)[1])
    fr = np.linspace(0.02, 1, 4000)
    bad = fr[tuned * np.log(1 / fr) > allowed(fr, CUBE)]
    out["set by hand"]["wrong from"] = float(bad.min()) if len(bad) else None
    print("set by hand at 2.3 PeV:", out["set by hand"])
    out["hard light"] = dict(b=bl, cube=light["cube_bubbles"], even=light["cube_even"])
    g = E0 / ME
    out["ahead"] = dict(gamma=g, field=1 / g ** 2, flight=2 * g ** 2 * CUBE)
    print("hard light", out["hard light"], "ahead", out["ahead"])

    # ---- fog
    rng = np.random.default_rng(3)
    k, q = rng.standard_normal((2, 40000, 3))
    k, q = k / np.linalg.norm(k, axis=1)[:, None], q / np.linalg.norm(q, axis=1)[:, None]

    def up(v):
        th, ph = np.arccos(np.clip(v[:, 2], -1, 1)), np.arctan2(v[:, 1], v[:, 0])
        return np.stack([np.cos(th / 2) + 0j, np.exp(1j * ph) * np.sin(th / 2)], 1)
    uk, uq = up(k), up(q)
    sg = np.einsum("ps,ist,pt->pi", uq.conj(), sb.SIG, uk)
    mid = (k + q) / 2
    way1 = lambda S, s: 2 * np.pi / (S ** 2 * K0 ** 2 * s)
    size1 = lambda S: 2 * np.pi / (S ** 2 * K0 ** 2 * TURN)
    way3 = lambda w, s: 6 * np.pi / (w * K0 ** 4 * s ** 3)
    size3 = lambda w: (6 * np.pi / (w * K0 ** 4 * TURN)) ** (1 / 3)
    fog = {}
    for f in sorted(glob.glob(os.path.join(OUT, "uneven_*_1.json"))):
        d = json.load(open(f))
        st = np.array([a["step"] for a in d["all"]]) * e2
        D = st - st.mean(0)
        amp = np.einsum("pi,pj,bij->bp", sg, mid, D, optimize=True)
        w = 6 * d["n"] * (abs(amp) ** 2).mean() * len(D) / (len(D) - 1)
        one = float(np.sqrt(w / 6 / 0.5))                                                          # the same fog from a step that differs alike in all directions
        fog[d["n"]] = dict(step_w=float(w), step_a_voxel=one, step_size=float(size3(w)), step_way=float(way3(w, CUBE)))
        print("fog from the step", d["n"], fog[d["n"]])
    wv = {}
    for f in sorted(glob.glob(os.path.join(OUT, "waves_*.json"))):
        d = json.load(open(f))
        rec = {}
        for nme in ("weight", "level"):
            lo, hi = d[nme]["box_to_box"], d[nme]["by_wave"][0]
            rec[nme] = dict(mean=d[nme]["mean"], number_fixed=lo, longest_waves=hi, way=[float(way1(hi, CUBE)), float(way1(lo, CUBE))], size=[float(size1(hi)), float(size1(lo))])
        wv[f"{d['n']} r={d['r']:g}"] = rec
        print("fog", d["n"], d["r"], {a: {b_: (["%.2e" % c for c in v] if isinstance(v, list) else "%.2e" % v) for b_, v in r_.items()} for a, r_ in rec.items()})
    out["fog"] = dict(step=fog, weight_and_level=wv, bare=load_bare(), alike_needed=[float(np.sqrt(2 * np.pi / (K0 ** 2 * TURN * s))) for s in (CUBE, PLANCK)])
    print("the push would have to be alike from voxel to voxel to", out["fog"]["alike_needed"], "beats, at", CUBE, "m and at a Planck length; bare fog", out["fog"]["bare"])
    klep = 104.5e9 / HBARC
    S = [min(v["weight"]["number_fixed"] for k_, v in wv.items() if k_.endswith("r=1")), max(v["weight"]["longest_waves"] for k_, v in wv.items() if k_.endswith("r=1"))]
    L_ = [min(v["level"]["number_fixed"] for k_, v in wv.items() if k_.endswith("r=1")), max(v["level"]["longest_waves"] for k_, v in wv.items() if k_.endswith("r=1"))]
    far = lambda a, k_, s: 2 * np.pi / (a ** 2 * k_ ** 2 * s)
    out["ranges at strength 1"] = dict(weight=S, level=L_, way_crab=[far(a, K0, CUBE) for a in S], way_crab_planck=[far(a, K0, PLANCK) for a in S], way_level=[far(a, K0, CUBE) for a in L_], size_weight=[size1(a) for a in S], size_level=[size1(a) for a in L_], way_lep=[far(a, klep, CUBE) for a in S], way_lep_level=[far(a, klep, CUBE) for a in L_])
    print("strength 1, all boxes:", {k_: ["%.2e" % c for c in v] for k_, v in out["ranges at strength 1"].items()})
    out["weight push J"] = float(even["weight"]["1.0"]["coulomb"] * e2 * beat(CUBE))
    json.dump(out, open(os.path.join(OUT, "limits.json"), "w"), indent=1)


def load_bare():
    d = json.load(open(os.path.join(HERE, "..", "clear", "out", "count.json")))
    w = d["w0_foam"][0]
    return dict(w0=w, size=float((6 * np.pi / (K0 ** 6 * w * TURN)) ** (1 / 5)), way=float(6 * np.pi / (K0 ** 6 * CUBE ** 5 * w)))


if __name__ == "__main__":
    main()
