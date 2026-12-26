"""Q1457 to Q1461: how hard is it for the bubbles of a foam to change neighbors, with light alone and with all known kinds of waves on it?

settle  32 bubbles are thrown and settled under the noise averaged over their own sway (u for each bubble and direction, from ht_sway.py). Each step
        takes new draws of the sway, and the steps are made ever smaller (ht_lib.Swayed).
find    Two neighbors with a small wall are drawn apart, or two bubbles that hardly touch are pushed together, slowly, while all others follow. The mean
        push needed is written down. From which stage on does the foam no longer come back, when the two are let go? The first pattern it goes to from
        there is the other side of the swap (by halving, so to a stage).
weigh   The way between the two patterns is let down: nine points along it, each settled across the way, all with the same draws, spread evenly again
        and again. Then the noise at the nine points for the same 160 pairs of new draws, and the inertia of each kind along each piece. Here the foam
        is swayed across the way only, since the passage along it is what the exponent counts. The exponent is S = integral of sqrt(2 M (V - V0)), V0 the
        higher of the two sides. The way found need not be the easiest, so S is a most.
        The walls turn out to move about as quickly as light's own waves at a voxel, so S is also taken with the drag at the pace of the passage: a pair
        of waves that needs D beats to be set going answers a motion of pace w by D^2/(D^2 + w^2) of its slow drag; w = (pi/2)/(time spent above half the
        hump), found by going round until it fits.

ht_swaps.py settle|find|weigh name,name seed ...      writes out/swaps_<name>_<seed>.json, one for each foam, and adds to it"""
import json
import os
import sys
import time
from multiprocessing import Pool

import ht_lib as ht
import numpy as np
from ht_lib import even, far

SETTINGS = {"light": (dict(light=1), 0.07),
            "area0.3": (dict(ht.KNOWN, tie=("area", 0.3)), 0.07),
            "area0.81": (dict(ht.KNOWN, tie=("area", 0.81)), 0.08),
            "gap0.3": (dict(ht.KNOWN, tie=("gap", 0.3)), 0.065),
            "gap0.5": (dict(ht.KNOWN, tie=("gap", 0.5)), 0.07),
            # added after: with the sway that the best Gaussian of ht_solid.py has, which gives every motion its own width
            "light-wide": (dict(light=1), 0.14),
            "area0.3-wide": (dict(ht.KNOWN, tie=("area", 0.3)), 0.09),
            "area0.81-wide": (dict(ht.KNOWN, tie=("area", 0.81)), 0.09)}
N, STAGE, PER, MOST = 32, 0.07, 40, 12                                       # bubbles; a stage of the drag, its steps, how many stages
POINTS, PAIRS, DRAWS = 9, 160, 12
PACES = np.array([0, 1, 2, 4, 8, 16, 32, 64, 128.0])


def many(mix):
    return sum(mix.get(k, 0) for k in ("light", "plain", "seas"))


def path_of(name, seed):
    return os.path.join(ht.OUT, f"swaps_{name}_{seed}.json")


def say(d):
    json.dump(d, open(path_of(d["name"], d["seed"]), "w"), indent=1)


# ---------------------------------------------------------------- settle
def settle(a):
    name, seed = a
    mix, u = SETTINGS[name]
    t0 = time.time()
    pts, side = ht.throw(N, seed)
    w = ht.Swayed(N, side, mix, u, seed=seed)
    out = dict(name=name, seed=seed, u=u, side=side, swaps=[])
    try:
        x = w.settle(pts)
    except ht.RunsAway:
        out["runs_away"] = True
        say(out)
        return f"{name} foam {seed}: runs away in settling; {time.time()-t0:.0f} s"
    T = ht.table_of_levels([x], side, u, 60, seed, [mix["tie"]] if "tie" in mix else [], only_light="tie" not in mix)[0] / N
    num = ht.numbers(mix, [mix["tie"]] if "tie" in mix else [])[:T.shape[1]]
    e = T @ num
    out.update(x=x.tolist(), level=float(e.mean()), error=float(e.std() / np.sqrt(len(e))), single_waves=T.mean(0).tolist(),
               neighbors=2 * len(ht.Foam(x, side).neighbors()) / N)
    say(out)
    return f"{name} foam {seed}: settled at {e.mean():.2f} +- {out['error']:.2f} beats a bubble, {out['neighbors']:.2f} neighbors; {time.time()-t0:.0f} s"


# ---------------------------------------------------------------- find
def pairs(foam):
    """the smallest walls between neighbors, and the closest pairs that are none, by turns"""
    near = foam.neighbors()
    pull = sorted(near, key=near.get)
    gap = {}
    for i in range(foam.n):
        for j in range(i + 1, foam.n):
            v = foam.pts[j] - foam.pts[i]
            for s in np.ndindex(3, 3, 3):
                img = tuple(int(q) - 1 for q in s)
                if (i, j, img) not in near and (j, i, tuple(-q for q in img)) not in near:
                    gap[i, j, img] = float(np.linalg.norm(v + foam.side * np.array(img)))
    push = sorted(gap, key=gap.get)
    return [(how, p) for two in zip(pull[:4], push[:4]) for how, p in zip(("pull", "push"), two)]


def find(a):
    name, seed, i = a
    d = json.load(open(path_of(name, seed)))
    mix, u = SETTINGS[name]
    t0 = time.time()
    x0, side = np.array(d["x"]), d["side"]
    w = ht.Swayed(N, side, mix, u, seed=1000 * seed + i)
    foam = ht.Foam(x0, side)
    how, (a1, b1, img) = pairs(foam)[i]
    img = np.array(img)
    sign = 1 if how == "pull" else -1
    q0 = np.linalg.norm(x0[b1] - x0[a1] + side * img)
    x, work, stages = x0.copy(), [0.0], [x0]
    r = dict(i=i, how=how)
    try:
        for k in range(MOST):
            f, mean = [], 0.0
            for j in range(PER):
                g = w.slope(x)
                v = x[b1] - x[a1] + side * img
                v /= np.linalg.norm(v)
                f.append(0.5 * (g[b1] - g[a1]) @ v * sign)
                x = w.run(x, [4e-5], hold=(a1, b1, img, q0 + sign * STAGE * (k + (j + 1) / PER)), given=g)
                if j >= PER // 2:
                    mean = mean + x / (PER - PER // 2)
            work.append(work[-1] + float(np.mean(f)) * STAGE)
            stages.append(mean)

        def let_go(k):
            z = w.run(stages[k], np.geomspace(4e-5, 1e-5, 250))
            return w.run(z, np.full(250, 1e-5), keep=250)
        wander = far(x0, let_go(0))                                          # how far the foam goes when it is not pushed at all
        lo, hi, z = 0, MOST + 1, None                                        # the last stage that comes back, the first that does not
        for _ in range(4):
            k = (lo + hi) // 2
            if k in (lo, hi):
                break
            y = let_go(k)
            if far(x0, y) > max(0.06, 1.5 * wander):
                hi, z = k, y
            else:
                lo = k
    except ht.RunsAway:
        r["runs_away"] = True
        return name, seed, r, f"   {name} {seed} {how}: runs away; {time.time()-t0:.0f} s"
    r.update(work=work, comes_back_to=lo, wander=wander, swap=z is not None)
    if z is None:
        return name, seed, r, f"   {name} {seed} {how}: comes back from every stage up to {lo}, work {max(work):.0f} beats (unpushed it wanders {wander:.3f}); {time.time()-t0:.0f} s"
    here, there = set(foam.neighbors()), set(ht.Foam(z, side).neighbors())
    by = np.sqrt((even(z - x0) ** 2).sum(1))
    r.update(first=hi, moved=far(x0, z), most_moved=float(by.max()), changed=len(here ^ there), z=z.tolist(), over=[stages[lo].tolist(), stages[hi].tolist()] if lo else [stages[hi].tolist()])
    return name, seed, r, (f"   {name} {seed} {how}: SWAP from stage {hi} on (comes back from {lo}), moved {r['moved']:.3f} (one by {by.max():.2f}, {(by > 0.1).sum()} by over 0.1), {r['changed']} contacts changed, "
                           f"work up to there {work[lo]:.0f} to {work[hi]:.0f} beats (unpushed it wanders {wander:.3f}); {time.time()-t0:.0f} s")


# ---------------------------------------------------------------- weigh
def spread(path, m):
    """m points evenly along a way"""
    p = np.array(path)
    p = p - p.mean(1, keepdims=True) + p[0].mean(0)                          # the even drift of all bubbles is no motion
    ell = np.concatenate([[0], np.cumsum(np.sqrt(((p[1:] - p[:-1]) ** 2).sum((1, 2))))])
    at = np.linspace(0, ell[-1], m)
    k = np.clip(np.searchsorted(ell, at, side="right") - 1, 0, len(p) - 2)
    f = ((at - ell[k]) / np.maximum(ell[k + 1] - ell[k], 1e-12))[:, None, None]
    return p[k] * (1 - f) + p[k + 1] * f


def let_down(w, x, steps):
    """all points of the way take the same draws, so what the draws scatter moves the way as a whole and leaves it smooth"""
    for h in steps:
        d = w.u * even(w.rng.standard_normal(x[0].shape))
        new = [x[0]]
        for k in range(1, len(x) - 1):
            g = w.slope(x[k], d)
            t = even(x[k + 1] - x[k - 1])
            t /= np.linalg.norm(t)
            g = g - (g * t).sum() * t
            s = -w.unit * h * g
            most = np.linalg.norm(s, axis=1).max()
            new.append(x[k] + (s if most < 0.05 else s * 0.05 / most))
        x = spread(new + [x[-1]], len(x))
    return x


def inertia(path, side, mix, u, seed):
    """of each kind, for each piece of the way and each pace of PACES, over DRAWS draws of the sway"""
    rng, out = np.random.default_rng(660000 + seed), {}
    for p, q in zip(path[:-1], path[1:]):
        rows = []
        for _ in range(DRAWS // 2):
            d = u * even(rng.standard_normal(p.shape))
            rows += [ht.drag(ht.Foam((p + q) / 2 + s * d, side), [even(q - p)], mix, rates=PACES) for s in (1, -1)]
        for k in rows[0]:
            out.setdefault(k, []).append(np.mean([r[k][:, 0, 0] for r in rows], 0))
    return {k: np.array(v) for k, v in out.items()}


def exponent(V, M, fine=4000):
    """S over the higher side for the drag of slow walls, and for the drag at the pace of the passage. V at the points, M pieces x paces"""
    V = np.asarray(V, float)
    base = max(V[0], V[-1])

    def take(pace):
        m = np.array([np.interp(pace, PACES, row) for row in M])
        ell = np.concatenate([[0], np.cumsum(np.sqrt(np.maximum(m, 0)))])
        s = np.linspace(0, ell[-1], fine)
        over = np.maximum(ht.PchipInterpolator(ell, V)(s) - base, 0)
        dx, top = s[1] - s[0], over.max()
        if top <= 0:
            return 0.0, 0.0, 0.0, ell
        high = over > top / 2
        return float(np.sqrt(2 * over).sum() * dx), float(np.pi / 2 / max((dx / np.sqrt(2 * over[high])).sum(), 1e-9)), float(top), ell
    slow, fast, top, ell = take(0.0)
    pace, S = 0.0, slow
    for _ in range(60):
        S, new, _, _ = take(pace)
        if abs(new - pace) < 1e-3 * new or pace > PACES[-1] or top == 0:
            break
        pace = 0.5 * (pace + new)
    return dict(S=slow, S_quick=S, hump=top, pace=pace, pace_slow=fast, long=float(ell[-1]))


def rate(x, way, side, mix, u, m, seed, pairs=150):
    """the rate of the sway along a way at a resting place: root of curvature over inertia. The curvature of a mean over a Gaussian sway is the mean of
    slope times shift over u (*identity*)"""
    t = even(way) / np.linalg.norm(even(way))
    rng, k = np.random.default_rng(330000 + seed), []
    for _ in range(pairs):
        xi = even(rng.standard_normal(x.shape))
        g = [(ht.total(ht.Foam(x + s * u * xi, side), mix)[1] * t).sum() for s in (1, -1)]
        k.append(0.5 * (g[0] - g[1]) * (xi * t).sum() / u)
    k, e = float(np.mean(k)), float(np.std(k) / np.sqrt(pairs))
    return dict(curve=k, curve_error=e, rate=float(np.sqrt(max(k, 0) / m)))


def weigh(a):
    name, seed, r = a
    d = json.load(open(path_of(name, seed)))
    mix, u = SETTINGS[name]
    t0 = time.time()
    side, tie = d["side"], [mix["tie"]] if "tie" in mix else []
    w = ht.Swayed(N, side, mix, u, seed=5000 + 1000 * seed + r["i"])
    x = spread([d["x"]] + r["over"] + [r["z"]], POINTS)
    try:
        x = let_down(w, x, np.geomspace(4e-5, 1e-5, 150))
    except ht.RunsAway:
        r["runs_away"] = True
        return name, seed, r, f"   {name} {seed} way {r['i']}: runs away when let down"
    along = [even(x[min(k + 1, len(x) - 1)] - x[max(k - 1, 0)]) for k in range(len(x))]
    T = ht.table_of_levels(x, side, u, PAIRS, 100 * seed + r["i"], tie, only_light=not tie, along=[t / np.linalg.norm(t) for t in along])
    num = ht.numbers(mix, tie)[:T.shape[2]]
    E = T @ num
    V = E.mean(1)
    M = inertia(x, side, mix, u, seed)
    all_ = sum(M.values())
    e = exponent(V, all_)
    blocks = [exponent(E[:, k::8].mean(1), all_) for k in range(8)]          # an eighth of the draws each
    err = lambda q: float(np.std([b[q] for b in blocks]) / np.sqrt(8))
    diff = E[-1] - E[0]
    r["sway"] = [rate(x[i], x[j] - x[i], side, mix, u, all_[k, 0] / np.linalg.norm(even(x[j] - x[i])) ** 2, seed) for i, j, k in ((0, 1, 0), (-1, -2, -1))]
    r.update(e, V=(V - V[0]).tolist(), errors={q: err(q) for q in ("S", "S_quick", "hump")}, mismatch=float(diff.mean()), mismatch_error=float(diff.std() / np.sqrt(PAIRS)),
             single_waves=T.mean(1).tolist(), M={k: v.tolist() for k, v in M.items()}, path=np.round(x, 6).tolist())
    return name, seed, r, (f"   {name} {seed} way {r['i']} ({r['how']}): S {e['S']:.1f} +- {err('S'):.1f}, at its own pace {e['S_quick']:.1f} (pace {e['pace']:.1f}), hump {e['hump']:.1f} +- {err('hump'):.1f}, "
                           f"sides differ by {r['mismatch']:.1f} +- {r['mismatch_error']:.1f}, half the sway's rate {r['sway'][0]['rate']/2:.1f} and {r['sway'][1]['rate']/2:.1f}, moved {r['moved']:.2f}; {time.time()-t0:.0f} s")


if __name__ == "__main__":
    what, names, seeds = sys.argv[1], sys.argv[2].split(","), [int(s) for s in sys.argv[3].split(",")]
    foams = [(n, s) for s in seeds for n in names]
    with Pool(4) as pool:
        if what == "settle":
            for t in pool.imap_unordered(settle, foams, chunksize=1):
                print(t, flush=True)
        else:
            tries = [int(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 else range(4)
            jobs = []
            for n, s in foams:
                d = json.load(open(path_of(n, s)))
                if "x" in d:
                    old = {r["i"]: r for r in d["swaps"]}
                    jobs += [(n, s, i) for i in tries if i not in old] if what == "find" else [(n, s, old[i]) for i in tries if i in old and old[i].get("swap") and "S" not in old[i]]
            for n, s, r, t in pool.imap_unordered(find if what == "find" else weigh, jobs, chunksize=1):
                d = json.load(open(path_of(n, s)))
                d["swaps"] = sorted([q for q in d["swaps"] if q["i"] != r["i"]] + [r], key=lambda q: q["i"])
                say(d)
                print(t, flush=True)
