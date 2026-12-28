"""Asked after the result (Grant, 2026-12-28, 01:30Z: "Range might make sense, rms average"): how much do voxels in one foam really differ in width, which average
does gravity read, and how much of 7.3 to 12.2 Planck lengths is that?

gs_spread.py chance         rooms in foams thrown by pure chance, against the closed formula for their spread, and in the foams of gs_even.py
gs_spread.py loose          what walls and light's noise lose when space is bent on foams thrown by pure chance, as gs_even.py has it for the others
gs_spread.py settle LAW K   K foams of 48 voxels, thrown, slid downhill in places, sizes and box under one wall law with light's noise (wl_other.settle, section 9LB)
gs_spread.py even LAW K     the same, but started from foams evened by 60 moves
gs_spread.py read           the tables, out/spread.txt and out/spread.json

A voxel's width is the cube root of its room. Every number of gs_shares.py is for the mean room of its foam. Nothing is stepped in time."""
import json
import os
import sys
from multiprocessing import Pool

import gs_lib as gs
import numpy as np

bd = gs.bd
CELLS = 48


def flat_rooms(p, n):
    raw = bd.mv.settle(p, n ** (1 / 3))
    A, m, _ = bd.mv.walls(raw)
    a, b = raw["e_ends"].T
    v = np.linalg.norm(A, axis=1) * raw["len"] / 6
    return np.bincount(a, v, n) + np.bincount(b, v, n)


def shaken(p, n):
    """how much a voxel's room changes for each unit by which all places stray by chance, each by itself: root of the summed squares of the slopes of its room"""
    raw = bd.mv.settle(p, n ** (1 / 3))
    A, m, _ = bd.mv.walls(raw)
    a, b = raw["e_ends"].T
    L, d = raw["len"], raw["e_vec"]
    area = np.linalg.norm(A, axis=1)
    from_b = (area / L)[:, None] * (d - m)                                    # slope of the room of a by the place of b: area (x_b - middle)/gap
    from_a = (area / L)[:, None] * -m                                         # of the room of b by the place of a
    S = np.zeros(n)
    np.add.at(S, a, (from_b ** 2).sum(1))
    np.add.at(S, b, (from_a ** 2).sum(1))
    own = np.zeros((n, 3))
    np.add.at(own, a, from_b)
    np.add.at(own, b, from_a)
    return np.sqrt((S + (own ** 2).sum(1)).mean())                            # moved all together nothing changes, so a voxel's own slope is minus the others' sum


def thrown(job):
    a, k, seed = job
    p = gs.even("flat", bd.throw("flat", 216, seed, a), k)
    return flat_rooms(p, 216), shaken(p, 216)


LOOSE = [("bent", 700, 24), ("bent", 400, 96), ("bent", 250, 240), ("bent", 150, 480), ("bent", 100, 960), ("bent", 70, 1280), ("flat", 216, 480), ("flat", 400, 96)]


def loose(job):
    space, n, seed = job
    return gs.weigh(space, bd.throw(space, n, seed, 0.0))


def second_moment():
    """mean of the squared room of a voxel thrown by pure chance: the chance that two places x, y both belong to the one in the middle, summed over both"""
    g, wg = np.polynomial.legendre.leggauss(60)
    c, wc = g, wg                                                             # cosine between the two ways
    t, wt = (g + 1) / 2, wg / 2                                               # shorter way over the longer
    C, T = np.meshgrid(c, t, indexing="ij")
    d = np.sqrt(1 + T ** 2 - 2 * T * C)                                       # between the balls' middles, radii 1 and T, both through the voxel's own point
    both = np.pi * (1 + T - d) ** 2 * (d ** 2 + 2 * d * (1 + T) - 3 * (1 - T) ** 2) / (12 * d)
    U = 4 * np.pi / 3 * (1 + T ** 3) - both                                   # room of the two balls together, for a longer way of 1
    # int 2 (x longer) 4 pi x^2 dx 2 pi y^2 dy dc exp(-U x^3), y = T x: int x^5 exp(-U x^3) dx = 1/(3 U^2)
    return 2 * 4 * np.pi * 2 * np.pi * (wc[:, None] * wt[None, :] * T ** 2 / (3 * U ** 2)).sum()


def averages(V):
    """V: rooms, mean 1 in each foam. All widths against the width of the mean room"""
    s = np.cbrt(V)
    m = lambda k: (s ** k).mean()
    return dict(rooms=float(V.std()), widths=float(s.std() / s.mean()), low=float(np.quantile(s, 0.05)), high=float(np.quantile(s, 0.95)), mean=float(m(1)), rms=float(m(2) ** .5),
                noise=float((m(3) / m(1)) ** .5), film=float(m(4) / m(3)), least=float(s.min()), most=float(s.max()))


def law_of(name):
    import wl_other as wo
    kind, x = name.split(":")
    x = float(x)
    return {"room": lambda: wo.RoomW(x), "film": lambda: wo.Bubble(x), "wave": lambda: wo.Bubble(x, 1 / 3), "spring": lambda: wo.Tether(x, wo.NW)}[kind]()


def level(name, V, walls, noise):
    """what one unit of room holds more than in Kelvin's foam, in beats, for films and favorite sizes, once more with all of light's waves (the slide itself uses one wave number)"""
    import wl_other as wo
    law, n = law_of(name), len(V)
    cost = law.rooms(V).sum() if name[:4] == "room" else wo.NW * (law.a * walls * n / wo.A1 + law.push(V).sum() - law.b * n)
    return (cost + noise.sum()) / V.sum()


def own_noise(F):
    """light's noise shared out: half of what sits on a wall to each of its two voxels, a third of what sits on a seam to each of its three"""
    import wl_other as wo
    E, dC, dK, _ = wo.noise(F, gs.hd.grid(2, F.L), tol=1e-7)
    C = np.maximum(F.A / F.l, 1e-10)
    w, t = -dC * C, dK * F.K
    e = np.zeros(F.n)
    for q in (F.i, F.j):
        np.add.at(e, np.asarray(q) % F.n, w / 2)
    for k in range(3):
        np.add.at(e, F.tp[:, k] % F.n, t / 3)
    assert abs(e.sum() - E) < 1e-6 * E, (e.sum(), E)
    return e


def one(job):
    import wl_other as wo
    name, seed, start = job
    p = None
    if start == "even":
        p = (gs.even("flat", bd.throw("flat", CELLS, 700 + seed, 0.8), 60), np.eye(3) * CELLS ** (1 / 3))
    J, F, steps = wo.settle(law_of(name), seed, CELLS, start=p)
    return J, steps, F.V, own_noise(F), F.A.sum() / F.n


LAWS = ["room:2.6667", "room:10", "film:0.85", "film:1", "film:2", "film:4", "film:7", "wave:1", "wave:7", "spring:6.25", "spring:10", "spring:19"]
SAID = {"room": "favorite size %g N", "film": "film %g N, vapor at one temperature", "wave": "film %g N, a trapped wave", "spring": "springy wall %g"}


if __name__ == "__main__":
    what = sys.argv[1]
    if what in ("settle", "even"):
        name, many = sys.argv[2], int(sys.argv[3])
        with Pool(4) as p:
            r = p.map(one, [(name, s, what) for s in range(many)], chunksize=1)
        np.savez_compressed(f"{gs.OUT}/spread_{what}_{name.replace(':', '_')}.npz", level=[q[0] for q in r], steps=[q[1] for q in r], rooms=[q[2] for q in r], noise=[q[3] for q in r], walls=[q[4] for q in r])
        V = np.array([q[2] for q in r])
        V = V / V.mean(1)[:, None]
        print(what, name, "rooms spread %.3f, widths %.3f" % (V.std(), np.cbrt(V).std()), flush=True)
        sys.exit()
    if what == "chance":
        r = dict(formula=second_moment() - 1)
        for tag, a, k, many in (("pure chance", 0.0, 0, 400), ("as they fell", 0.8, 0, 200), ("evened by 10", 0.8, 10, 60), ("evened by 60", 0.8, 60, 60), ("evened by 200", 0.8, 200, 40)):
            with Pool(4) as p:
                got = p.map(thrown, [(a, k, s) for s in range(many)], chunksize=2)
            r[tag] = dict(averages(np.concatenate([q[0] for q in got])), shaken=float(np.mean([q[1] for q in got])), foams=many)
            print(tag, r[tag], flush=True)
        json.dump(r, open(f"{gs.OUT}/spread_chance.json", "w"), indent=1)
        sys.exit()

    if what == "loose":
        jobs = [(s, n, i) for s, n, m in LOOSE for i in range(m)]
        order = np.argsort([-n for _, n, _ in jobs], kind="stable")
        with Pool(4) as p:
            got = p.map(loose, [jobs[i] for i in order], chunksize=2)
        rows = np.empty((len(jobs), len(gs.NAMES)))
        rows[order] = got
        np.savez_compressed(f"{gs.OUT}/spread_loose.npz", rows=rows, space=[j[0] for j in jobs], n=[j[1] for j in jobs])
        sys.exit()

    say = gs.Say("spread.txt")
    r = json.load(open(f"{gs.OUT}/spread_chance.json"))
    say(f"spread of rooms squared for pure chance: closed formula {r['formula']:.4f}, foams {r['pure chance']['rooms'] ** 2:.4f}")
    head = "spread of rooms | of widths | nine voxels in ten between | plain mean, rms | average that light's noise reads, a film reads  (all against the width of the mean room)"
    row = lambda q: f"{q['rooms']:.3f} | {q['widths']:.4f} | {q['low']:.3f} to {q['high']:.3f} | {q['mean']:.4f} {q['rms']:.4f} | {q['noise']:.4f} {q['film']:.4f}"
    say(head)
    for t in ("pure chance", "as they fell", "evened by 10", "evened by 60", "evened by 200"):
        say(f"  {t:44s} {row(r[t])}")
    sh = json.load(open(f"{gs.OUT}/shares.json"))
    z = np.load(f"{gs.OUT}/spread_loose.npz")
    x, M, E = [], [], []
    for s, n, _ in LOOSE:
        v = z["rows"][(z["space"] == s) & (z["n"] == n)]
        x.append(0.0 if s == "flat" else bd.bend_of(n))
        M.append(v.mean(0))
        E.append(v.std(0, ddof=1) / len(v) ** .5)
    x, M, E = np.array(x), np.array(M), np.array(E)
    walls, noise = (gs.NAMES.index(q) for q in ("walls", "noise, whole lines"))
    fw, fn = gs.fit(x, M[:, walls], E[:, walls]), gs.fit(x, M[:, noise], E[:, noise])
    closed = json.load(open(f"{gs.OUT}/exact.json"))["chance_slope"] / gs.A1 * gs.N
    weak = x < 2.5
    fn2 = gs.fit(x[weak], M[weak, noise], E[weak, noise])
    r["loose"] = dict(film=float(-fw[0][1] / gs.A1 * gs.N), film_error=float(fw[1][1] / gs.A1 * gs.N), noise=float(-fn[0][1]), noise_error=float(fn[1][1]), noise_weak=float(-fn2[0][1]), noise_weak_error=float(fn2[1][1]),
                      flat_noise=float(fn[0][0]), flat_walls=float(fw[0][0]))
    q = r["loose"]
    say(f"what a real spread does to the share, at a given mean room. Pure chance (widths by 14 to 15 per cent): noise {q['flat_noise']:.2f} beats, kappa {q['noise']:.2f} +- {q['noise_error']:.2f} "
        f"(without the strongest bending {q['noise_weak']:.2f} +- {q['noise_weak_error']:.2f}), a film {q['film']:.3f} +- {q['film_error']:.3f} f (closed formula {closed:.3f}): {gs.planck(q['noise']):.1f} Planck lengths with a favorite size, "
        f"{gs.planck(q['noise'] + 7 * q['film']):.1f} with a film of 7 N")
    say("  the nets of this step: " + ", ".join(f"{k}: {sh['noise'][k]:.2f} and {sh['film'][k]:.3f} f" for k in ("0", "10", "60", "200")))
    say(f"foams of {CELLS} voxels, settled under a wall law with light's noise, from a throw; and from evened foams")
    r["laws"] = {}
    for start in ("settle", "even"):
        for name in LAWS:
            f = f"{gs.OUT}/spread_{start}_{name.replace(':', '_')}.npz"
            if not os.path.exists(f):
                continue
            z = np.load(f)
            V = z["rooms"]
            v = V / V.mean(1)[:, None]
            q = averages(v.ravel())
            each = np.cbrt(v).std(1) / np.cbrt(v).mean(1)
            y, x = np.log(z["noise"]).ravel(), np.log(np.cbrt(V)).ravel()
            q.update(foams=len(V), each_low=float(each.min()), each_high=float(each.max()), wider=float(np.cbrt(V.mean(1)).mean()), noise_goes_as=float(np.polyfit(x, y, 1)[0]), noise_a_voxel=float(z["noise"].mean()),
                     walls=float((z["walls"] / V.mean(1) ** (2 / 3)).mean()), noise_even=float((z["noise"].mean(1) * np.cbrt(V.mean(1))).mean()), level=[float(z["level"].min()), float(z["level"].max())])
            kind, val = name.split(":")
            if kind != "spring":
                again = [level(name, a, b, c) for a, b, c in zip(V, z["walls"], z["noise"])]
                q["level"] = [float(min(again)), float(max(again))]
            tag = SAID[kind] % float(val)
            r["laws"][start + " " + name] = dict(q, said=tag)
            say(f"  {('from even: ' if start == 'even' else '') + tag:44s} {row(q)} | one foam {q['each_low']:.3f} to {q['each_high']:.3f}; mean room {q['wider']:.3f} as wide as Kelvin's; walls {q['walls']:.3f} and noise {q['noise_even']:.2f} at a mean room of 1; within a foam noise goes as width^{q['noise_goes_as']:+.1f}; "
                f"it holds {q['level'][0]:.1f} to {q['level'][1]:.1f} beats a room more than Kelvin's; {len(V)} foams")

    say("trembling, a guide: a voxel's room strays because its neighbors do, each by itself")
    N = gs.N
    t = json.load(open(f"{gs.OUT}/tremble.json"))
    for m in (0.91, 12.0):
        for nm in ("favorite size 2.67 N", "sealed film 2 N", "sealed film 7 N"):
            half = t[nm]["kelvin"] * (0.91 / m) ** .5                         # half the sum of three rates
            stray = np.sqrt(1 / (2 * m * (2 * half / 3)))
            dv = stray * r["evened by 60"]["shaken"]
            r.setdefault("tremble", {})[f"{nm}, inertia {m:g}"] = dict(stray=float(stray), rooms=float(dv), widths=float(dv / 3))
            say(f"  {nm:24s} inertia {m:5g}: a voxel strays by {stray:.3f} of its width in each direction, rooms by {dv:.3f}, widths by {dv / 3:.3f}")

    far = max(max(t[q]["size"] for q in t) for t in sh["table"].values()) / min(min(t[q]["size"] for q in t) for t in sh["table"].values())
    say(f"rms over plain mean is the root of 1 + spread squared, for any foam: a factor of {far:.2f} would need widths that differ by {100 * (far ** 2 - 1) ** .5:.0f} per cent")
    say("what the range is made of (light alone, whole lines): sizes in Planck lengths")
    T = {k: {q: v["size"] for q, v in t.items()} for k, t in sh["table"].items()}
    every = [v for t in T.values() for v in t.values()]
    r["parts"] = dict(all=[min(every), max(every)], law=[min(T["60"].values()), max(T["60"].values())], net=[min(t["favorite size"] for t in T.values()), max(t["favorite size"] for t in T.values())])
    for k, (a, b) in r["parts"].items():
        say(f"  {dict(all='all together', law='the law of the wall, foams evened by 60', net='how voxels lie, favorite size')[k]:42s} {a:.2f} to {b:.2f}, a factor of {b / a:.2f}")
    c = r["pure chance"]
    mid = 7.3 / c["low"]
    say(f"  a foam thrown by pure chance whose mean room is {mid:.1f} wide has nine voxels in ten between {mid * c['low']:.1f} and {mid * c['high']:.1f}: as wide as the range, and it means nothing")
    json.dump(r, open(f"{gs.OUT}/spread.json", "w"), indent=1)
    say.keep()
