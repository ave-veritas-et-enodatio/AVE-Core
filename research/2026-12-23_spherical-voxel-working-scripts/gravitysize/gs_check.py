"""After the independent check of test 18 (2026-12-28, 03:51Z, ten points T1 to T10): its points tried again, and what came of it.

gs_check.py cone            area times span in bent space by a closed formula, on one block and on the flat nets (T3); out/check_cone.txt and .json
gs_check.py light K         light's noise counted a second way in bent space, so that long waves keep their pace and 377 ohms there, on nets evened by K (T3); out/check_light_K.txt
gs_check.py read            everything else, after gs_shares.py; out/check.txt and out/check.json

Area times span, less three rooms, is nought on every flat net, because each room is made of pyramids on its walls. So any amount of it may ride on any wall law
and no sum in flat space can see it. In a space bent by R it comes to  -R/6 (sum of A l^3/30 + 3/10 sum of l x integral of t^2 over the wall)  to first order,
t the way within the wall from the point halfway between the two voxels. Nets stand still; nothing is stepped in time."""
import json
import os
import sys
from multiprocessing import Pool

import gs_lib as gs
import numpy as np

bd, bb = gs.bd, gs.bb


def cone(h, a, b, m=400):
    """a wall in the closed space of radius 1: a triangle foot, a, b (ways within the wall, plane polar: a at angle 0 and way a, b at a right angle and way b) at the way h
    from a voxel. Returns area times 2h over six times the room of the block between voxel and wall, by a sum over the wall's directions"""
    u, w = np.polynomial.legendre.leggauss(m)
    f, wf = (u + 1) * np.pi / 4, w * np.pi / 4
    # the wall is part of a unit sphere of two dimensions, foot at its pole, a and b on two great circles at a right angle: the side a-b is a great circle too
    ta, tb = np.tan(a), np.tan(b)
    T = np.arctan(1 / (np.cos(f) / ta + np.sin(f) / tb))                       # from the foot to that side
    area = (wf * (1 - np.cos(T))).sum()
    t = (u[None, :] + 1) / 2 * T[:, None]
    wt = w[None, :] / 2 * T[:, None]
    r = np.arccos(np.cos(h) * np.cos(t))                                      # from the voxel to a point of the wall
    room = (wf[:, None] * wt * np.sin(t) * (np.sin(h) / np.sin(r)) / np.sin(r) ** 2 * (r / 2 - np.sin(2 * r) / 4)).sum()
    t2 = (wf[:, None] * wt * np.sin(t) * t ** 2).sum() / area
    return area * 2 * h / (6 * room), t2


def by_formula(raw):
    """minus this, for each R s^2 = 1: what area times span loses, a voxel, from the flat net alone"""
    n = raw["n"]
    A, l = raw["dual_area"], raw["len"]
    return (A * l ** 3).sum() / n / 180 + (l * gs.around(raw)).sum() / n / 20, (A * l).sum() / n


def flat_net(job):
    k, seed = job
    return by_formula(bd.Flat(gs.even("flat", bd.throw("flat", 216, seed, 0.8), k)).raw)


def two(job):
    """light's noise as gs_even.py has it, and once more with every wall's store and every seam's spring set so that long waves of light keep their pace and 377 ohms in
    the bent space too: area times span, and seam times triangle, both add up to three rooms on a flat net and not on a bent one"""
    space, n, seed, k = job
    f = bd.FOAM[space](gs.even(space, bd.throw(space, n, seed, 0.8), k))
    a, b = (f.area * f.gap).sum() / 3 / n, (f.seam * f.face).sum() / 3 / n
    ring = np.asarray(abs(f.ring).T @ f.K).ravel()
    e = bd.noise(bd.rates(f)) / n
    return [a, b, e, e + bb.alone(f.C, ring).sum() / n, e * (a / b) ** 0.5, e * (a / b) ** 0.5 + bb.alone(f.C / a, ring / b).sum() / n]


def do_cone():
    say = gs.Say("check_cone.txt")
    for h, a, b in ((0.02, 0.03, 0.01), (0.05, 0.02, 0.06), (0.2, 0.3, 0.1)):
        q, t2 = cone(h, a, b)
        say(f"one block, h = {h}, wall {a} by {b}: area x span over three rooms less one {q - 1:+.3e}, by formula {-(2 / 15 * h * h + 0.3 * t2):+.3e}")
    out = {}
    for k in (0, 10, 35, 60, 200):
        with Pool(4) as p:
            r = np.array(p.map(flat_net, [(k, s) for s in range(24)], chunksize=1))
        out[k] = [float(r[:, 0].mean()), float(r[:, 0].std(ddof=1) / len(r) ** .5)]
        say(f"nets evened by {k}: area x span {r[:, 1].mean():.10f} rooms' worth on the flat nets (off by {abs(r[:, 1] - 3).max():.0e} at most), loses {out[k][0]:.4f} +- {out[k][1]:.4f} for each R s^2 = 1 by formula")
    X, L = gs.hd.bcc(3)
    F = bd.Flat(X + 1e-7 * np.random.default_rng(2).standard_normal(X.shape) + 0.1)
    say("Kelvin's foam by formula: %.4f, area x span %.6f" % by_formula(F.raw))
    json.dump(out, open(f"{gs.OUT}/check_cone.json", "w"), indent=1)
    say.keep()


def do_light(k):
    say = gs.Say(f"check_light_{k}.txt")
    plan = [("bent", 250, 16), ("bent", 150, 32), ("bent", 100, 48), ("bent", 70, 64), ("flat", 125, 8)]
    with Pool(4) as p:
        r = np.array(p.map(two, [(s, n, i, k) for s, n, m in plan for i in range(m)], chunksize=1))
    at, x, d, e = 0, [], [], []
    for s, n, m in plan:
        v = r[at:at + m]
        at += m
        q = bd.bend_of(n) if s == "bent" else 0.0
        w = v[:, 5] - v[:, 3]
        say(f"evened by {k}, {s} {n}, x = {q:.3f}, {m} foams: area x span {v[:, 0].mean():.6f} and seam x triangle {v[:, 1].mean():.6f} of three rooms; noise {v[:, 3].mean():.3f}, "
            f"the second way {w.mean():+.4f}({w.std(ddof=1) / m ** .5:.4f}); springs {(v[:, 4] - v[:, 2]).mean():+.4f}")
        if q:
            x.append(q), d.append(w.mean() / q), e.append(w.std(ddof=1) / m ** .5 / q)
    b, db, chi = gs.fit(np.array(x), np.array(d), np.array(e), 1)
    say(f"  light's share the second way less the first: {-b[0]:+.4f} +- {db[0]:.4f} beats (chi^2 {chi:.1f} on {len(x)} points)")
    say.keep()


def smooth(kind, waves, top=90.0, soft=3.0):
    """beats a voxel that the closed smooth space has more than a flat one of the same room, for each x = 1, of light (2(m^2-1) waves at rate m, m = 2, 3 ...) or of a plain
    wave (m^2 waves at rate root of m^2-1). First if each voxel keeps its number of waves, then with one cut at the same rate. The cut is soft over a few shells, so that no
    shell counts for itself"""
    from scipy.optimize import brentq
    m = np.arange(1, 400.0)
    g, w = (2 * (m * m - 1), m) if kind == "light" else (m * m, np.sqrt(m * m - 1))
    h = 0.01
    u = (np.arange(40000) + 0.5) * h
    many = (2 if kind == "light" else 1) * u * u * h
    fill = lambda r, t: 1 / (1 + np.exp(np.clip((r - t) / soft, -700, 700)))
    N, E = (g * fill(w, top)).sum(), (g * w * fill(w, top)).sum() / 2
    same = brentq(lambda t: (many * fill(u, t)).sum() - N, top / 2, 2 * top)
    n = N / waves
    side = (2 * np.pi ** 2 / n) ** (1 / 3)
    return [float((E - (many * u * fill(u, t)).sum() / 2) / n * side / (6 * side ** 2)) for t in (same, top)]


def read():
    say = gs.Say("check.txt")
    load = lambda p: json.load(open(p))
    S = load(f"{gs.OUT}/shares.json")
    exact = load(f"{gs.OUT}/exact.json")
    slide = {0: (3.34, 0.04), **{int(k): (v["sliding"], v["error"]) for k, v in load(f"{gs.OUT}/slide.json").items()}}
    old = load(os.path.join(gs.HERE, "..", "bending", "out", "bend_thrown.json"))["fits"]
    N, A1, X = gs.N, gs.A1, gs.planck
    T = "walls", "walls x span", "walls x span^2"
    even = {k: load(f"{gs.OUT}/even_{k}.json")["fits"] for k in (0, 10, 35, 60, 200)}
    for q in even[200].values():
        if "slope" in q:
            q.update(slope=q["slope_without_strongest"], slope_error=q["slope_without_strongest_error"], flat=q["flat_without_strongest"])
    W = {k: (old if k == 0 else even[k])["noise, whole lines"] for k in even}
    noise = {k: -W[k]["slope"] for k in even}
    dn = {k: W[k]["slope_error"] for k in even}
    film = {k: -even[k]["walls"]["slope"] / A1 * N for k in even}
    out = {}

    say("T3. HOW A WALL LAW COUPLES TO BENDING")
    by = load(f"{gs.OUT}/check_cone.json")
    for k in even:
        q = even[k]["walls x span"]
        say(f"  evened by {k:3d}: area x span {q['flat']:.6f} on flat nets; loses {-q['slope']:.4f} for each x = 1 on the bent nets, {by[str(k)][0]:.4f} +- {by[str(k)][1]:.4f} by the formula from the flat nets alone; "
            f"so a price of one beat for each s^3 of it moves the share by as much; 48 beside a favorite size give {X(noise[k] - 48 * q['slope']):.1f} Planck lengths, no gravity is left at {noise[k] / q['slope']:.0f}")
    say("  the springy wall, set to rest at level nought on each foam, booked three ways: all of it on the walls; a bare spring with a favorite gap on the walls and the rest on the room; the whole middle term on the room")
    ways = {}
    for k in even:
        m = [even[k][q]["flat"] for q in T]
        d = [even[k][q]["slope"] for q in T]
        e0 = W[k]["flat"]

        def law(stiff):
            c2 = stiff * N / (2 * A1)
            c0, c1 = np.linalg.solve([[m[0], m[1]], [2 * m[0], 3 * m[1]]], [-e0 - c2 * m[2], e0 - 4 * c2 * m[2]])
            return c0, c1, c2
        a, b = law(0.0)[0], law(1.0)[0] - law(0.0)[0]
        t = []
        for stiff in (10, 19):
            c0, c1, c2 = law(stiff)
            bare = -2 * np.sqrt(c0 * c2)
            q = [-(c0 * d[0] + c * d[1] + c2 * d[2]) for c in (c1, bare, 0.0)]
            ways[k, stiff] = q
            t.append(f"stiffness {stiff}: c0 {c0:.1f}, c1 {c1:.1f}, c2 {c2:.1f}; {q[0]:+.2f}, {q[1]:+.2f}, {q[2]:+.2f} beats: " + ", ".join(f"{X(noise[k] + v):.1f}" for v in q) + f" Planck lengths, the wall's part {100 * q[2] / (noise[k] + q[2]):.0f} per cent the third way; "
                     f"the room gives back {-(c1 - bare) * m[1]:.0f} beats the second way and the springs hold {c0 * m[0] + bare * m[1] + c2 * m[2]:.0f}")
        say(f"  evened by {k:3d}: " + "; ".join(t))
        say(f"      T10: at stiffness 6.25 c0 = {law(6.25)[0]:.1f}, so a wall squeezed flat would give energy back; the softest that doesn't is {-a / b:.1f}")
    for i, nm in enumerate(("all on the walls", "a bare spring", "the middle term on the room")):
        v = [X(noise[k] + ways[k, s][i]) for k in (0, 10, 60, 200) for s in (10, 19)]
        say(f"  {nm}: {min(v):.1f} to {max(v):.1f} Planck lengths on the four kinds of foam")
        out["springy, " + nm] = [float(min(v)), float(max(v))]
    want = (1e-31 / gs.LP) ** 2 / (16 * np.pi)
    say(f"  at 1e-31 m gravity's strength takes {want:.4g} beats, so the tie would have to be {want:.3g} beats less the 1 to 3 of walls and noise: one number for the other")
    say("  if the tie is set so that gravity's waves keep light's pace (and costs nothing in sliding), bending equals sliding, and the size follows from sliding alone:")
    for k in even:
        s = 0.2 * N / A1 * even[k]["slide of a film"]["flat"]
        say(f"    evened by {k:3d}: sliding {slide[k][0]:.3f} + {s:.3f} f: {X(slide[k][0]):.1f} Planck lengths with a favorite size, {X(slide[k][0] + 7 * s):.1f} with a film of 7 N; the tie is then {slide[k][0] - noise[k]:+.2f} and {slide[k][0] - noise[k] + 7 * (s - film[k]):+.2f} beats")

    say("\nT1. WHERE GRAVITY'S WAVES WOULD KEEP LIGHT'S PACE")
    ks = [k for k in (10, 20, 35, 60, 200) if k in slide]
    for k in ks:
        if k in noise:
            s = 0.2 * N / A1 * even[k]["slide of a film"]["flat"]
            r = noise[k] / slide[k][0]
            say(f"  evened by {k:3d}: bending {noise[k]:.3f}({dn[k]:.3f}), sliding {slide[k][0]:.3f}({slide[k][1]:.3f}): {r:.2f}({r * np.hypot(dn[k] / noise[k], slide[k][1] / slide[k][0]):.2f}); " +
                ", ".join(f"film of {f:g} N {(noise[k] + film[k] * f) / (slide[k][0] + s * f):.2f}" for f in (0.85, 2, 4, 7)))
    have = [k for k in ks if k in noise]
    L = np.log(have)
    cross = {}
    for f in (0, 0.85, 2, 4, 7):
        gap = [noise[k] + film[k] * f - slide[k][0] - 0.2 * N / A1 * even[k]["slide of a film"]["flat"] * f for k in have]
        i = next((i for i in range(len(have) - 1) if gap[i] < 0 <= gap[i + 1]), None)
        if i is None:
            say(f"  film of {f:g} N: no crossing between the nets worked")
            continue
        t = -gap[i] / (gap[i + 1] - gap[i])
        at = np.exp(L[i] + t * (L[i + 1] - L[i]))
        tot = (1 - t) * (noise[have[i]] + film[have[i]] * f) + t * (noise[have[i + 1]] + film[have[i + 1]] * f)
        cross[f] = float(X(tot))
        say(f"  film of {f:g} N: equal near {at:.0f} moves, {tot:.2f} beats, {X(tot):.1f} Planck lengths")
    i, j = 35, 60
    v = [X(noise[k] + ways[k, s][0]) for k in (i, j) for s in (10, 19)]
    say(f"  the springy walls as booked, on foams evened by 35 and 60: {min(v):.1f} to {max(v):.1f} (what they pay for sliding is not worked)")
    out["cross"] = cross

    say("\nT4. THE FITS, WITH AND WITHOUT THE STRONGEST BENDING")
    for k in even:
        f = load(f"{gs.OUT}/even_{k}.json")["fits"]
        for nm in ("walls",) + (() if k == 0 else ("noise, whole lines",)):
            q = f[nm]
            say(f"  evened by {k:3d}, {nm:18s}: {q['slope']:+.4f} +- {q['slope_error']:.4f}, chi^2 {q['chi']:.1f} on 8 points; without {q['slope_without_strongest']:+.4f} +- {q['slope_without_strongest_error']:.4f}, chi^2 {q['chi_without_strongest']:.1f} on 7")
    say(f"  a film's share, in per cent of Kelvin's walls: " + ", ".join(f"{k}: {100 * film[k] / N:.2f}" for k in even))

    say("\nT5. A FAVORITE SIZE ON ROOMS THAT ARE NOT ALL ALIKE")
    for k in even:
        d = np.load(f"{gs.OUT}/rows_{k}.npz")
        c = gs.NAMES.index("spread of rooms")
        x, m, e = [], [], []
        for s, n in dict.fromkeys(zip(d["space"].tolist(), d["n"].tolist())):
            v = d["rows"][(d["space"] == s) & (d["n"] == n), c] ** 2
            x.append(bd.bend_of(n) if s == "bent" else 0.0), m.append(v.mean()), e.append(v.std(ddof=1) / len(v) ** .5)
        b, db, chi = gs.fit(np.array(x), np.array(m), np.array(e))
        say(f"  evened by {k:3d}: the rooms' spread squared {b[0]:.5f}, {b[1]:+.5f} +- {db[1]:.5f} for each x = 1; the share under a favorite size of 10 N {-10 * N / 2 * b[1]:+.3f}, of 300 N {-300 * N / 2 * b[1]:+.2f} beats")

    say("\nT6. CLOSED FOAMS WITH ALL VOXELS ALIKE, AGAINST KELVIN'S")
    rows = {r["foam"]: r for r in exact["rows"]}
    K = rows["Kelvin"]
    for n in (5, 8, 10, 48, 120):
        r = rows[f"{n} alike, closed"]
        say(f"  {n:3d}: x = {r['x']:.2f}, {2 * (r['corners'] + 1):.0f} neighbors, noise {r['whole']:.2f} against {K['whole']:.2f}: share {(K['whole'] - r['whole']) / r['x']:+.2f}; walls {100 * (K['walls'] - r['walls']) / r['x'] / A1:.2f} per cent")

    say("\nT8. SMOOTH SPACE, BEATS A VOXEL THAT BENDING BY x = 1 SAVES (closed formulas, and the levels of a closed space added up)")
    c = 3 ** (2 / 3) / (2 * np.pi ** 2) ** (1 / 3)
    two_, six, one_ = smooth("light", 2), smooth("light", 6), smooth("plain", 1)
    say(f"  each voxel keeps its number of waves: light, two waves a voxel, {-c / 12:+.4f} ({-two_[0]:+.4f}); six {-3 ** (2 / 3) * c / 12:+.4f} ({-six[0]:+.4f}); a plain wave, one a voxel, {c / 48:+.4f} ({-one_[0]:+.4f})")
    say(f"  waves above a rate cut off, as one observer at rest sees it, the same rate in flat and in bent space: light, two a voxel, {c / 12:+.4f} ({-two_[1]:+.4f}); a plain wave {-c / 48:+.4f} ({-one_[1]:+.4f}): every sign the other way round")

    say("\nT2. WHAT A FILM SEALS IN, AND THE TREMBLING")
    r02 = (3 / (4 * np.pi)) ** (2 / 3) / 6
    wave = (2 / 15 + 1 / np.pi ** 2) / 2 * r02
    tm, te = (2 / 15 - (2 / 3) / 2.743707 ** 2) / 2 * r02, (2 / 15 - (2 / 3) / 4.493409 ** 2) / 2 * r02
    for k in (0, 10, 60, 200):
        for f in (4, 5, 7):
            shut = (2 * f - 1) * N
            a, b, w = noise[k], film[k] * f, shut * wave
            say(f"  evened by {k:3d}, film of {f} N: light {a:.2f}, film {b:.2f}, a plain wave shut in {w:.2f}: {X(a + b + w):.1f} Planck lengths, light {100 * a / (a + b + w):.0f} per cent; light shut in {shut * tm:.2f} to {shut * te:.2f}: light's noise {100 * a / (a + b + shut * te):.0f} to {100 * a / (a + b + shut * tm):.0f} per cent")
    for k in (0, 10, 60, 200):
        f = (noise[k] + N * wave) / (film[k] + 2 * N * wave)
        say(f"  evened by {k:3d}: light under half from {f:.1f} N up, if a plain wave is shut in")
    out["sealed_top"] = [float(X(noise[k] + 7 * film[k] + 13 * N * wave)) for k in (0, 10, 60, 200)]
    tr = load(f"{gs.OUT}/tremble.json")
    part = []
    for nm, v in tr.items():
        f = float(nm.split()[2]) if nm.startswith("sealed") else 0.0
        part.append(noise[60] / (noise[60] + film[60] * f + v["share"]))
        say(f"  with the trembling, {nm}, inertia 0.91, evened by 60: light {100 * part[-1]:.0f} per cent")
    e = 1.616255e-35 * X(noise[60] + film[60])
    beat = gs.HBAR * gs.C / e
    say(f"  a voxel at rest, film of 1 N, evened by 60: {e / 1.616255e-35:.2f} Planck lengths; what is sealed in {N * beat:.3g} J if it is a wave; with it the share is {noise[60] + film[60] + N * wave:.3f} beats, {X(noise[60] + film[60] + N * wave):.2f} Planck lengths")

    say("\nT10. AT 1e-31 m")
    lo = {"whole lines": [], "springs": []}
    for k in (0, 10, 60, 200):
        sp = -(old if k == 0 else even[k])["noise, tick 0.0" if k == 0 else "noise, springs"]["slope"]
        for nm, a in (("whole lines", noise[k]), ("springs", sp)):
            for f in (0, .85, 7):
                lo[nm] += [(a + film[k] * f, a + film[k] * f + max(2 * f - 1, 0) * N * wave)]
            for s in (10, 19):
                lo[nm] += [(a + ways[k, s][0],) * 2]
    for nm, v in lo.items():
        v = np.array(v)
        say(f"  {nm}: walls and light's noise {v[:, 0].min():.2f} to {v[:, 0].max():.2f} beats, gravity {want / v[:, 0].max():.3g} to {want / v[:, 0].min():.3g} times too strong; with a plain wave shut in up to {v[:, 1].max():.2f} beats, {want / v[:, 1].max():.3g} times; {X(v[:, 0].min()):.1f} to {X(v[:, 0].max()):.1f}, {X(v[:, 1].max()):.1f} Planck lengths")
        out["at 1e-31 m, " + nm] = [float(want / v[:, 1].max()), float(want / v[:, 0].min())]
    json.dump(out, open(f"{gs.OUT}/check.json", "w"), indent=1)
    say.keep()


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "cone":
        do_cone()
    if what == "light":
        do_light(int(sys.argv[2]))
    if what == "read":
        read()
