"""Where every handoff rule ends, and how wide a voxel may be for any rule at all (Q2750 to Q2758). Reads the saved b and p of earlier steps and out/light_*.json. Writes out/limits.json.

Electron  E^2 = m^2 + k^2 [1 + p ms - b_e (ks)^2],  light  w^2 = k^2 [1 - b_g (ks)^2].  With y = s k^2/m (so y = s/ONE at 2.3 PeV) an electron of wave number k
    keeps pace         if  -1 <= 3 b_e y^2 - p y <= 1
    sheds hard light   if  F(x) = p y + y^2 [b_g x^2 - b_e (3 - 3x + x^2)] - 1/(1-x)  > 0 for some share x
and light of wave number q (y = s q^2/m) splits into a pair if  G(x) = y^2 [b_e (1 - 3x(1-x)) - b_g] - p y - 1/(x(1-x)) > 0."""
import json
import os
import sys

import numpy as np
from scipy.optimize import linprog

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
HBARC, ME, EV, ALPHA, C = 1.973269804e-7, 510998.95, 1.602176634e-19, 1 / 137.035999, 299792458.0
E0, SEEN, B0 = 2.3e15, 1.12e15, 112e-10                                                        # eV, eV, tesla (112 microgauss)
LEAST = 1.03e15                                                                               # the hardest light of the Crab less one error
ONE = ME / E0 ** 2 * HBARC
WIDEST = 3.5e-29
TEV = lambda s: 2300 * np.sqrt(s / WIDEST)                                                     # top energy at the widest voxel, for a rule that allows s at 2.3 PeV
FINE = np.r_[np.linspace(0, 0.98, 9801), 1 - np.geomspace(0.02, 1e-6, 2000)][1:]
HALF = np.linspace(0.5, 1, 5001)[:-1]


def load(*p):
    return json.load(open(os.path.join(HERE, *p)))


def first(A, B, c):
    """the smallest y > 0 at which A y^2 + B y - c > 0 for some entry (c > 0 all along). One that only touches nought does not count: on cubes, along an edge, an electron with one of the
    two signs just reaches light's pace and falls back, since there its hop and light's have the same shape"""
    A, B, c = np.broadcast_arrays(np.asarray(A, float), np.asarray(B, float), np.asarray(c, float))
    d = B * B + 4 * A * c
    real = d > 1e-9 * (B * B + 4 * abs(A) * c)
    q = B + np.sqrt(np.where(real, d, 0))
    return float(np.where(real & (q > 0), 2 * c / np.where(q > 0, q, 1), np.inf).min())


def F(x, y, be, p, bg):
    return p * y + y * y * (bg * x * x - be * (3 - 3 * x + x * x)) - 1 / (1 - x)


def G(x, y, be, p, bg):
    return y * y * (be * (1 - 3 * x * (1 - x)) - bg) - p * y - 1 / (x * (1 - x))


def ends(be, p, bg, T=1.0):
    """in units of ONE: how wide a voxel may be at 2.3 PeV by each test"""
    out = dict(lags=first(3 * be, -p, T), outruns=first(-3 * be, p, 1), hard=first(bg * FINE ** 2 - be * (3 - 3 * FINE + FINE ** 2), p, 1 / (1 - FINE)),
               split=first(be * (1 - 3 * HALF * (1 - HALF)) - bg, -p, 1 / (HALF * (1 - HALF))) * (E0 / SEEN) ** 2)
    out["pace"] = min(out["lags"], out["outruns"])
    return out


def any_law(U=None, n=220, T=1.0, least=0.05):
    """linear program: g on a grid of wave numbers (in 2.3 PeV, energies in m^2/2K) and b_g u as unknowns; b_g u as large as pace and shedding let it"""
    q = np.r_[np.geomspace(least, 0.25, 30)[:-1], np.linspace(0.25, 1, n - 29)]
    i, j = np.tril_indices(len(q), -1)
    A = np.zeros((len(i), len(q) + 1))
    A[np.arange(len(i)), i], A[np.arange(len(i)), j], A[:, -1] = 1, -1, (q[i] - q[j]) ** 3
    step = 1 / q[:-1] - 1 / q[1:]
    D = np.zeros((len(q) - 1, len(q) + 1))
    D[np.arange(len(q) - 1), np.arange(1, len(q))], D[np.arange(len(q) - 1), np.arange(len(q) - 1)] = 1, -1
    c = np.zeros(len(q) + 1)
    c[-1] = -1
    eq = np.zeros((1, len(q) + 1))
    eq[0, 0] = 1
    r = linprog(c, A_ub=np.vstack([A, D, -D]), b_ub=np.r_[1 / q[j] - 1 / q[i], step, T * step], A_eq=eq, b_eq=[0], bounds=[(None, None)] * len(q) + [(0, None)], method="highs")
    assert r.status == 0, r.message
    slope = np.diff(r.x[:-1]) / step                                                         # -T is as slow as pace allows
    return float(r.x[-1]), float(slope[q[:-1] > 0.4].min()), float(slope[q[:-1] > 0.4].max())


def shed(y, be, p, bg, k):
    """hard light given off by an electron of wave number k (1/m): how many in a meter, and the mean share"""
    x = np.linspace(0, 1, 400001)[1:-1]
    f = F(x, y, be, p, bg)
    d = np.where(f > 0, (1 + (1 - x) ** 2) * f + x * x / (1 - x), 0) * (x[1] - x[0])
    unit = ALPHA * (ME / HBARC) ** 2 / (2 * k)
    return unit * d.sum(), float((x * d).sum() / d.sum()) if d.sum() else 0.0


def splits(y, be, p, bg, q):
    """pairs out of one light quantum of wave number q (1/m): how many in a meter; y = s q^2/m"""
    x = np.linspace(0, 1, 400001)[1:-1]
    g = G(x, y, be, p, bg)
    return ALPHA * (ME / HBARC) ** 2 / (2 * q) * (np.where(g > 0, (x * x + (1 - x) ** 2) * g + 1 / (x * (1 - x)), 0)).sum() * (x[1] - x[0])


def holds(s, be, p, bg):
    """the three tests worked out point by point: all passed at every energy below, one of them not just above"""
    ok = lambda y: -1 <= 3 * be * y * y - p * y <= 1 and F(FINE, y, be, p, bg).max() <= 0 and G(HALF, y * (SEEN / E0) ** 2, be, p, bg).max() <= 0
    return all(ok(y) for y in np.linspace(0.001, 0.9995, 60) * s) and not ok(1.0005 * s)


def checks():
    """the same golden rule for a heavy light that falls into a pair, and for light in glass, against the textbook"""
    x = np.linspace(0, 1, 2000001)[1:-1]
    rows = []
    for r in (4.5, 10.0, 400.0):                                                              # square of the heavy light's weight over the electron's
        g = r - 1 / (x * (1 - x))
        mine = 0.5 * (np.where(g > 0, (x * x + (1 - x) ** 2) * g + 1 / (x * (1 - x)), 0)).sum() * (x[1] - x[0])
        book = r / 3 * (1 + 2 / r) * np.sqrt(1 - 4 / r)
        rows.append(float(mine / book - 1))
    angle2 = 3.7e-5                                                                           # Frank and Tamm: alpha times the square of the angle, for each unit of wave number
    k = 5.0
    f = angle2 * k ** 2                                                                       # F at small x, with m = 1
    rows.append(float((1 / (2 * k)) * 2 * f / k / angle2 - 1))
    return rows


def sync(E, B=B0):
    """critical energy of synchrotron light, eV"""
    return 0.665e3 * (E / 1e9) ** 2 * B


def plain(x):
    """for the file: numbers as they are, and "never" for what has no end"""
    if isinstance(x, dict):
        return {k: plain(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [plain(v) for v in x]
    if isinstance(x, (float, np.floating)):
        return float(x) if np.isfinite(x) else "never"
    return x


def main():
    light = {q: load("out", f"light_{q}.json") for q in ("order", "evened", "dual", "walls")}
    long, order, spread, stages, hand, hop, pull = (load(*q) for q in (("..", "clear", "out", "long.json"), ("..", "clear", "out", "order.json"), ("..", "clear", "out", "spread.json"),
                                                                      ("..", "stages", "out", "pace.json"), ("..", "handoff", "out", "limits.json"), ("..", "strain", "out", "light.json"), ("out", "pull.json")))
    out = dict(one=ONE, k=E0 / HBARC, widest=WIDEST, y_widest=WIDEST / ONE)
    out["checks"] = checks()
    print(f"ONE {ONE:.4e} m, y at the widest voxel {WIDEST/ONE:.1f}; checks of the golden rule (all should be nought): {out['checks']}")

    # ---------------------------------------------------------------- light's lag, all in one table
    fell, even = hop["b"], light["evened"]["b"]
    lags = {"as they fell, area over gap": fell, "evened, area over gap": even, "as they fell, in the walls": light["walls"]["fell walls"]["b"], "evened, in the walls": light["walls"]["evened walls"]["b"]}
    ordered = light["order"]["order"]
    for r in ordered:
        lags[f"{r['net']}, {'area over gap' if r['how'] == 'gap' else 'in the walls'}"] = r["kindest circle"]["worst"]
    cap = lambda b, T=1.0: float(np.sqrt(6.75 * (1 + T) / b) * ONE)
    out["cap"] = {k: dict(b=b, perfect=cap(b, 0), any=cap(b), loose=cap(b, 10), kindest=cap(b) * (E0 / LEAST) ** 2, top_TeV=float(TEV(cap(b))), top_perfect_TeV=float(TEV(cap(b, 0)))) for k, b in lags.items()}
    for k, r in out["cap"].items():
        print(f"{k:42s} b {r['b']:.4f}  perfect handoff {r['perfect']:.3e} m ({r['top_perfect_TeV']:.0f} TeV at the widest)  any law {r['any']:.3e} ({r['top_TeV']:.0f} TeV)  any with T=10 {r['loose']:.2e}  kindest reading {r['kindest']:.2e}")
    kind = max(r["kindest"] for r in out["cap"].values())
    out["kindest of all"] = dict(m=kind, widest_over=WIDEST / kind)
    print(f"kindest of all {kind:.3e} m, {WIDEST/kind:.1f} times under the widest")

    # ---------------------------------------------------------------- a search over all laws
    out["search"] = {}
    for T in (0.0, 1.0, 3.0):
        for n in (120, 220):
            U, a, b = any_law(n=n, T=T)
            out["search"][f"T={T:g} grid {n}"] = dict(found=U, formula=6.75 * (1 + T), ratio=U / (6.75 * (1 + T)), slope=[a, b])
            print(f"search over all laws, T = {T:g}, grid {n}: b u up to {U:.4f}, formula {6.75*(1+T):.4f}, ratio {U/(6.75*(1+T)):.5f}; slope of the best law in the textbook's lag from {a:.3f} to {b:.3f}")

    # ---------------------------------------------------------------- one number set by hand for the electron's own lag
    both = lambda b, p=0.0: (lambda e: min(e["pace"], e["hard"]))(ends(b, p, fell))
    bs = np.linspace(-0.004, 0.006, 201)
    w = [both(b) for b in bs]
    i = int(np.argmax(w))
    two = max((both(b, p), float(b), float(p)) for b in np.linspace(-0.012, 0.012, 97) for p in np.linspace(-0.4, 0.4, 81))
    out["one setting"] = dict(b=float(bs[i]), m=float(w[i] * ONE), at_nought=both(0.0) * ONE, finer={f"{b:g}": both(b) * ONE for b in (0.003, 0.002, 0.0015, 0.001, 0.0005, -0.0005, -0.001, -0.002, -0.003)}, two_numbers=dict(m=two[0] * ONE, b=two[1], p=two[2]))
    print("the electron's own lag set by one number:", out["one setting"])

    # ---------------------------------------------------------------- our rules
    rows = {}

    def rule(name, section, be, p, bg, cube=1.0, both=True):
        """cube: side of the cube that b and p are given in, over the side of a voxel's cube"""
        got = {}
        for sign in ((1, -1) if both and abs(p) > 1e-3 else (1,)):
            e = ends(be, sign * p, bg)
            s = min(e["pace"], e["hard"], e["split"])
            by = min(("lags", "outruns", "hard", "split"), key=lambda q: e[q])
            assert holds(s, be, sign * p, bg), name
            got[sign] = dict(m=float(s * ONE / cube), by=by, pace=float(e["pace"] * ONE / cube), hard=float(e["hard"] * ONE / cube), split=float(e["split"] * ONE / cube), top_TeV=float(TEV(s * ONE / cube)))
        rows[name] = dict(section=section, b=be, p=p, light=bg, cube=cube, least=min(got.values(), key=lambda q: q["m"]), most=max(got.values(), key=lambda q: q["m"]))
        r = rows[name]
        print(f"{name:58s} {section:4s} {r['least']['m']:.3e} ({r['least']['by']}, {r['least']['top_TeV']:.0f} TeV)  to {r['most']['m']:.3e} ({r['most']['by']}, {r['most']['top_TeV']:.0f} TeV);  hard light alone {r['least']['hard']:.2e}, {r['most']['hard']:.2e}; splitting {r['least']['split']:.2e}, {r['most']['split']:.2e}")
        return r

    r_ = np.array(long["r"])
    at = lambda net, what, r: float(np.interp(r, r_, long[net][what]))
    blocks = np.mean([d["corners_a_bubble"] for d in light["dual"] if d["kind"] == "fell"]) ** (-1 / 3)        # cube of a four-port voxel in bubbles' cubes
    out["cube of a four-port voxel"] = float(blocks)
    rule("simplest hop, foam as it fell, strength 1", "9UB", at("foam343", "b", 1), at("foam343", "pull", 1), fell)
    rule("simplest hop, four ports as they fell, strength 1", "9UB", at("ports216", "b", 1), at("ports216", "pull", 1), fell / blocks ** 2)

    def best(net, bg, lo=0.7, hi=1.05):
        """the strength set by hand to a hundredth"""
        q = r_[(r_ >= 0.5) & (r_ <= 1.5)]
        slope, b0 = np.polyfit(q ** 2, np.interp(q, r_, long[net]["b"]), 1)
        top = (0, None)
        for r in np.arange(lo, hi, 0.01):
            for sg in (1, -1):
                e = ends(b0 + slope * r * r, sg * at(net, "pull", r), bg)
                top = max(top, (min(e["pace"], e["hard"], e["split"]), float(r)))
        return top[1], float(b0 + slope * top[1] ** 2), at(net, "pull", top[1])
    r1, b1, p1 = best("foam343", fell)
    rule(f"the same, strength set to {r1:.2f}", "9UB", b1, p1, fell)
    r2, b2, p2 = best("ports216", fell / blocks ** 2)
    rule(f"four ports as they fell, strength set to {r2:.2f}", "9UB", b2, p2, fell / blocks ** 2)
    d4 = next(q for q in ordered if q["net"] == "four ports")
    o4 = next(q for q in order["four"]["rows"] if q["r"] == 1.0)
    for q in ("least", "most"):
        rule(f"simplest hop, four ports in good order, {q} b", "9UB", o4[q], order["four"]["pull_at_1"], d4["most"])
    for way, n4 in (("edge", 1.0), ("face", 0.5), ("body", 1 / 3)):
        rule(f"simplest hop, cubes, along {way}", "9UB", n4 / 3 - 0.25, 1.0, n4 / 12)
    f = spread["foam216"]
    g0 = f["g_nought"]
    pg = float(np.interp(g0, [0, 0.1, 0.2], [f["pull_q"][2]] + f["pull_g"]))
    for sg in (1, -1):
        rule(f"tie over the neighbors' neighbors, set to 1 per cent, b {'+' if sg > 0 else '-'}", "9UB", sg * 0.01 * f["b_q"][2], pg, fell)
    for q in stages["sets"]:
        if (q["kind"], q["n"]) in (("foam", 125), ("ports", 27)):
            rule(f"row of 28 stages, {'foam' if q['kind'] == 'foam' else 'four ports'} as it fell, tie by {'area' if q['how'] == 'area' else 'area over gap'}", "9UC", q["b"], q["pull"], fell if q["kind"] == "foam" else fell / blocks ** 2)
    for kind, bg in (("evened", even), ("fell", fell)):
        for name in ("stop", "through"):
            h = hand[kind][name]
            cube = {"evened": 6.50, "fell": 6.53}[kind] ** (-1 / 3)
            rule(f"test 7, {name}, foam {'evened out' if kind == 'evened' else 'as it fell'}", "9QB", h["b"], h["p"], bg * cube ** -2, cube)
            assert abs(rows[f"test 7, {name}, foam {'evened out' if kind == 'evened' else 'as it fell'}"]["least"]["pace"] / h["pace"][0] - 1) < 0.01
    kel = next(q for q in ordered if q["net"] == "Kelvin" and q["how"] == "gap")
    cube = 6.0 ** (-1 / 3)
    for i, name in enumerate(("stop", "through")):
        for way, b, sp in zip(("edge", "face", "body"), hand["kelvin"][name]["by_way"], ("edge", "face diagonal", "body diagonal")):
            rule(f"test 7, {name}, Kelvin's foam along {way}", "9QB", b, pull["kelvin 54"][name][0], max(kel["special"][sp]) * cube ** -2, cube)
    rule("a perfect handoff, foam as it fell", "", 0.0, 0.0, fell)
    out["rules"] = rows
    ours = [r for n, r in rows.items() if "perfect" not in n]
    out["ours"] = dict(least=min(r["least"]["m"] for r in ours), most=max(r["most"]["m"] for r in ours), bound_by_light=[n for n, r in rows.items() for q in ("least", "most") if r[q]["by"] in ("hard", "split")])
    print("our rules from", out["ours"], "TeV at the widest:", TEV(out["ours"]["least"]), TEV(out["ours"]["most"]))
    quoted = {"simplest hop with its own field, strength 1": 2.42e-32, "simplest hop with its own field, strength set": 1.305e-31, "weight a quarter turn from the tie, set to 1 per cent": 1.5e-31, "one lossless voxel with four ports (9ZA)": 3.3e-32,
              "the block run's rule, foam (9ZC)": 4.0e-32, "six ports in step with their own past (9PC)": 1.4e-32}
    out["quoted"] = {k: dict(m=v, top_TeV=float(TEV(v))) for k, v in quoted.items()}
    print("quoted:", {k: (v["m"], round(v["top_TeV"], 1)) for k, v in out["quoted"].items()})

    # ---------------------------------------------------------------- how sharp the top is
    out["sharp"] = {}
    s = ends(0.0, 0.0, fell)["hard"]                                                          # a perfect handoff, on voxels at the width where it ends at 2.3 PeV
    for over in (1.01, 1.03, 1.1, 1.3, 2.0):
        n, share = shed(s * over ** 2, 0.0, 0.0, fell, E0 / HBARC * over)
        out["sharp"][f"{over:g}"] = dict(way=float(1 / n), share=share)
        print(f"a perfect handoff {100*(over-1):.0f} per cent over its top: one hard quantum in {1/n:.3g} m, with {share:.3f} of the energy on the mean")
    r1w = rows["simplest hop, foam as it fell, strength 1"]
    e = ends(r1w["b"], r1w["p"], fell)
    for over in (1.1, 2.0):
        n, share = shed(e["outruns"] * over ** 2, r1w["b"], r1w["p"], fell, E0 / HBARC * np.sqrt(e["outruns"] * ONE / WIDEST) * over)
        out["sharp"][f"simplest hop at the widest voxel, {over:g}"] = dict(way=float(1 / n), share=share)
        print(f"the simplest hop at the widest voxel, {100*(over-1):.0f} per cent over its top: one quantum in {1/n:.3g} m, with {share:.3f} of the energy")
    out["push"] = dict(eV_a_meter=C * B0, turn=E0 / (C * B0))
    out["splits"] = {}
    for n in ("simplest hop, foam as it fell, strength 1", "row of 28 stages, foam as it fell, tie by area"):                # added after the lines
        r = rows[n]
        a = splits(WIDEST / ONE * (SEEN / E0) ** 2, r["b"], r["p"], fell, SEEN / HBARC)
        out["splits"][n] = float(1 / a) if a else np.inf
        print(f"light of 1.12 PeV on the widest voxel, electrons by the {n}: splits within {out['splits'][n]:.3g} m")
    # ---------------------------------------------------------------- the second witness
    wit = {}
    top = WIDEST / ONE
    f_ = np.geomspace(1e-4, 30, 200001)                                                       # energy over 2.3 PeV
    for n, r in rows.items():
        cube = r["cube"]
        T = 3 * r["b"] * (top * cube) ** 2 * f_ ** 4 + abs(r["p"]) * top * cube * f_ ** 2     # with the sign of the pull that lags
        if r["b"] > 0:
            wit[n] = float((sync(E0) * f_ ** 2 * (1 + T) ** -1.5).max())
    e198 = TEV(out["cap"]["as they fell, area over gap"]["perfect"]) * 1e12
    out["witness"] = dict(lagging=wit, least=min(v for n, v in wit.items() if "perfect" not in n), most=max(v for n, v in wit.items() if "perfect" not in n), perfect=float(sync(e198)), crab=float(sync(E0)), flare=375e6, field_times=float(375e6 / sync(e198)))
    print("synchrotron light at the widest voxel ends at (eV):", {k: f"{v:.3g}" for k, v in wit.items()}, f"; a perfect handoff {sync(e198):.3g}; 2.3 PeV {sync(E0):.3g}; the flare asks for {375e6/sync(e198):.0f} times the field")

    # ---------------------------------------------------------------- what it would take
    y = WIDEST / ONE
    need = dict(light=13.5 / y ** 2, light_perfect=6.75 / y ** 2, light_ahead=-4 / (y * (SEEN / E0) ** 2) ** 2, electron=1 / (3 * y ** 2), pull=1 / y)
    need.update(light_too_large=fell / need["light"], electron_too_large=at("foam343", "b", 1) / need["electron"], pull_too_large=at("foam343", "pull", 1) / need["pull"])
    out["needed"] = need
    print("needed at the widest voxel:", need)
    c = out["cap"]["as they fell, area over gap"]["any"]
    out["energy"] = dict(beat_widest=HBARC * EV / WIDEST, beat_cap=HBARC * EV / c, times=WIDEST / c, weight=ME * EV, motion=E0 * EV, taken=out["sharp"]["1.1"]["share"] * 1.1 * E0 * EV, light=SEEN * EV)
    print("energy, J:", out["energy"])
    out["showers"] = dict(s_root_b=HBARC / 1.7e22, fell=HBARC / 1.7e22 / np.sqrt(fell))
    print("light alone, by showers (published limit):", out["showers"])
    json.dump(plain(out), open(os.path.join(OUT, "limits.json"), "w"), indent=1)


if __name__ == "__main__":
    np.set_printoptions(legacy="1.25")
    main()
