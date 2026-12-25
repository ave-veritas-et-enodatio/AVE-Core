"""How sharp is the count of waves side by side, once the line's own noise is let in? Line Q1318, and the same with Q1323 in place of the average step.

Light, the weak force and the strong force each have a line that is nothing but its loads. Each line's noise turns the steps of the waves that feel it. For
one half h of a known kind the mean square turn through a ring is
  X_h = J / (6 N) [ C3 + C2 + 3/5 Y^2 ],
J: the jitter of a ring by one wave of charge one (out/fast.json, all beats, with a store of the line's own), N: waves a side, C3 = 4/3 for a quark, C2 = 3/4 for
a left half, Y: the charge that is left over. (Each of the three lines carries 6 N waves' worth of load, as three families do.)

average    first way, as frozen: a step is weaker by u_h = exp(-X_h / 12), the store is set to 4 u_h so that the light wave stays, the wound part stays.
mended     second way: every step is made stronger by hand so that all halves run alike again. The average step drops out. What is left is what frozen noise does
           beyond the average, from tr_noise.py: the root of stiffness times store, as a function of X.
Each line's strength is taken from the root of its two sides, the electric and the magnetic load. Then down to 91.19 GeV by the known particles, as in tr_lanes.py,
with the voxel's level left free. Writes out/sharp.json."""
import json, math, os, sys, time

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
import tr_count as tc                                        # noqa: E402
import tr_lanes as tl                                        # noqa: E402
import tr_net as net                                         # noqa: E402

read = lambda *n: json.load(open(os.path.join(HERE, "out", *n)))
HALVES = ("left quark", "right up", "right down", "left lepton", "right electron")
C3, C2, Y = np.array([4 / 3, 4 / 3, 4 / 3, 0, 0]), np.array([.75, 0, 0, .75, 0]), np.array([1 / 6, 2 / 3, -1 / 3, -1 / 2, -1.])
# how much of each line's load comes from which half: rest of the charge, weak force, strong force
MANY = np.array([6, 3, 3, 2, 1])                             # in one family
SHARE = np.array([.3 * MANY * Y ** 2, [.75, 0, 0, .25, 0], [.5, .25, .25, 0, 0]])
assert np.allclose(SHARE.sum(1), 1)
HOW = {"tied part 1": {}, "tied part 1.39": dict(tied=1.39)}
SPEED = {"tied part 1": read("tool.json")["speed at the end of a row of 12"], "tied part 1.39": read("tied.json")["top speed"]}


def loads(name, us=(1., .95, .9, .85, .8, .7)):
    """Electric and magnetic load of one wave with weaker steps, for long light, and its top speed."""
    k, w = net.grid(12)
    out = []
    for u in us:
        how = dict(strong=u, wound=.5 / u, **HOW[name])
        x = [net.sides(net.row(12, **how), net.UP, net.SIDE, q, k, w, SPEED[name]) for q in (.2, .1)]
        out.append([(4 * b - a) / 3 for a, b in zip(*x)] + [u * net.edge(12, wound=.5 / u, **HOW[name])])
    return np.array(us), np.array(out)


LEVELS = np.linspace(math.log(tc.LOW), math.log(1.25e19), 400)
GRIP = np.array([tc.KNOWN[2](x)[3] ** 2 for x in LEVELS])    # the top quark's grip on the coat, squared


def down(y, level):
    f = lambda x, z: tc.slope(np.maximum(z, 1e-9), 0, 2, np.interp(x, LEVELS, GRIP))
    return solve_ivp(f, (math.log(level), math.log(tc.LOW)), y, rtol=1e-6, atol=1e-8).y[:, -1]


def noise(J, N):
    return J / (6 * N) * (C3 + C2 + .6 * Y ** 2)


def lines(name, N, side):
    """One over the three strengths at the voxel's level. `side`: the two loads of each half's waves."""
    c = [tl.LOADS[name][1][s] for s in tl.SIDES]
    e, m = (3 * (2 * N * SHARE @ side[:, i] + c[i] - tl.OPEN) for i in (0, 1))
    return np.sqrt(e * m), np.sqrt(m / e)


def best(name, side_of, numbers=range(10, 23)):
    """The best number of waves a side. `side_of[N]`: the two loads of each half's waves for that number."""
    table = {}
    for N in numbers:
        y, v = lines(name, N, side_of[N])
        cost = lambda x: float(abs(tc.miss(down(y, math.exp(x)), 2)).max())
        xs = np.linspace(math.log(3e12), math.log(1.2e19), 10)
        at = xs[int(np.argmin([cost(x) for x in xs]))]
        r = minimize_scalar(cost, bounds=(max(at - 1.8, xs[0]), min(at + 1.8, xs[-1])), method="bounded", options=dict(xatol=2e-3))
        table[N] = {"miss": float(r.fun), "spacing, m": tc.HOP / math.exp(r.x), "errors": dict(zip(tc.NAMES, tc.miss(down(y, math.exp(r.x)), 2).tolist())), "one over the three strengths there": y.tolist(),
                    "speeds of the three lines over the electron's in the quiet": v.tolist()}
    N = min(table, key=lambda n: table[n]["miss"])
    return {"waves a side": N, **table[N], "within 10 per cent": [n for n in table if table[n]["miss"] < .1], "each": {n: table[n]["miss"] for n in table}}


def job(x):
    return best(*x)


def main():
    from multiprocessing import Pool
    fast, out = read("fast.json"), {"what the halves feel, C3 + C2 + 3/5 Y^2": dict(zip(HALVES, (C3 + C2 + .6 * Y ** 2).tolist()))}
    frozen = {x: read("noise_frozen_%s_mended.json" % x) for x in ("0.5", "1", "2")}
    numbers, jobs, label = range(10, 23), [], []
    for name in HOW:
        us, table = loads(name)
        out[name] = {"loads and top speed against the step": {"%g" % u: t.tolist() for u, t in zip(us, table)}}
        jobs.append((name, {N: np.tile(table[0, :2], (5, 1)) for N in numbers}))
        label.append((name, "quiet", None, None))
        f = np.array([(0, 1., 1.)] + [(float(x), *(frozen[x][name]["over the quiet line"][s] for s in ("store", "stiffness"))) for x in frozen])
        for own, J in zip(fast["own store, as a part of what the waves bring"], fast[name]["jitter of one wave, all beats"]):
            if own not in (.03, .1):
                continue
            # beyond the average: worked up to 2 square radians, carried on straight to 4
            f4 = np.vstack([f, [4., *(f[-1, 1:] + 2 * (f[-1, 1:] - f[-2, 1:]))]])
            jobs.append((name, {N: np.array([[np.interp(-u, -us, table[:, i]) for i in (0, 1)] for u in np.exp(-noise(J, N) / 12)]) for N in numbers}))
            jobs.append((name, {N: np.array([[table[0, i] * np.interp(x, f4[:, 0], f4[:, i + 1]) for i in (0, 1)] for x in noise(J, N)]) for N in numbers}))
            label += [(name, "own store %g" % own, "average", J), (name, "own store %g" % own, "mended", J)]
    with Pool(4) as pool:
        got = pool.map(job, jobs, chunksize=1)
    for (name, own, way, J), x in zip(label, got):
        if way is None:
            out[name]["quiet"] = x
            continue
        X = noise(J, x["waves a side"])
        x["turn through a ring, square radians"], x["average step"] = dict(zip(HALVES, X.tolist())), dict(zip(HALVES, np.exp(-X / 12).tolist()))
        out[name].setdefault(own, {})[way] = x
    json.dump(out, open(os.path.join(HERE, "out", "sharp.json"), "w"), indent=1)
    for name in HOW:
        r = out[name]
        print(name, "\n  loads", {k: [round(x, 4) for x in v] for k, v in r["loads and top speed against the step"].items()})
        for label, x in [("quiet", r["quiet"])] + [("%s, %s" % (o, w), r[o][w]) for o in ("own store 0.03", "own store 0.1") for w in ("average", "mended")]:
            print("  ", label, "| best", x["waves a side"], "miss %.1f %%" % (100 * x["miss"]), "at %.2g m" % x["spacing, m"], {k: round(100 * v, 1) for k, v in x["errors"].items()}, "within 10:", x["within 10 per cent"],
                  "speeds", [round(v, 3) for v in x["speeds of the three lines over the electron's in the quiet"]], {k: round(v, 3) for k, v in x.get("average step", {}).items()})


if __name__ == "__main__":
    clock = time.time()
    main()
    print("%.0f s" % (time.time() - clock))
