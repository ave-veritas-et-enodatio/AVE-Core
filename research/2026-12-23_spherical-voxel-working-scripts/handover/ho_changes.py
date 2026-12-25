"""Q2000. Foams of 200 bubbles whose middles move on straight lines to new places: every change of
neighbors, whether it is one wall that opens or shuts, and what its shape says of the hump.

Writes ho_changes.json, with the five bubbles of every change for the scripts that need real ones.
"""
import itertools
import time

import numpy as np
from scipy.optimize import brentq, minimize_scalar

import ho_common as h

t0 = time.time()

# the hump of one contact in its own units: n^2 / x^2 + x (1 - cos theta)
top = minimize_scalar(lambda x: -h.lowest(1 / x**2, x), bounds=(0.3, 2), method="bounded",
                      options=dict(xatol=1e-10))
HUMP, AT = -top.fun, top.x
print(f"one contact in its own units: hump {HUMP:.4f} E*, at a side of {AT:.4f} s*")


def ball(q, four):
    return h.center(q[list(four)])


def shape(five0, vel, ends, rnd, tau):
    """Sides (for each bubble round), area of the wall, gap and ring areas at tau."""
    q = five0 + tau * vel
    c = {pair: ball(q, ends + pair) for pair in itertools.combinations(rnd, 2)}
    side = []
    for x in rnd:
        two = [c[p] for p in c if x in p]
        side.append(np.linalg.norm(two[0] - two[1]))
    area = h.tri_area(np.array(list(c.values())))
    gap = np.linalg.norm(q[ends[0]] - q[ends[1]])
    rings = [h.tri_area(q[[ends[0], ends[1], x]]) for x in rnd]
    return np.array(side), area, gap, np.array(rings)


events, odd = [], 0
for seed in (1, 2):
    pts, side = h.fn.throw(200, seed)
    rng = np.random.default_rng(100 + seed)
    to = pts + 0.12 * rng.normal(size=pts.shape)
    got = h.changes(pts, to, side, 260)
    odd += sum(g[-1] == 0 for g in got)
    for x0, x1, five, ends, rnd, w in got:
        if w == 0:
            continue
        p0, p1 = h.place(five, pts, side), h.place(five, to, side)
        vel = p1 - p0
        idx = {b[0]: i for i, b in enumerate(five)}
        e, r = tuple(idx[b] for b in ends), tuple(idx[b] for b in rnd)

        def off(x):
            q = p0 + x * vel
            c = ball(q, (e[0],) + r)
            return np.sum((q[e[1]] - c) ** 2) - np.sum((q[e[0]] - c) ** 2)

        x = brentq(off, x0, x1, xtol=1e-15)
        five0 = p0 + x * vel
        eps = 1e-5
        sd, ar, gap, ra = shape(five0, vel, e, r, w * eps)
        sd2, ar2, _, _ = shape(five0, vel, e, r, w * 2 * eps)
        s = np.sqrt(ar / h.TRI)                                # side of the equal-sided wall
        alpha = 0.5 * h.G * gap / h.TRI                        # ec = alpha / s^2
        beta = (sd / s / ra).sum() / h.G                       # the three rings: k = beta s
        Es, ss = (alpha * beta**2) ** (1 / 3), (alpha / beta) ** (1 / 3)
        events.append(dict(seed=seed, x=x, opened=w, five=[list(b) for b in five], ends=ends,
                           round=rnd, gap=gap, ring_areas=ra, sides=sd / s, alpha=alpha,
                           beta=beta, E=Es, s=ss, hump=HUMP * Es, at=AT * ss,
                           area_power=np.log(ar2 / ar) / np.log(2),
                           side_power=np.log(sd2.sum() / sd.sum()) / np.log(2)))
    print(f"foam {seed}: {len(got)} changes, {sum(g[-1] == 0 for g in got)} not single, "
          f"{time.time() - t0:.0f} s")

hump = np.array([e["hump"] for e in events])
at = np.array([e["at"] for e in events])
q = np.quantile(hump, [0.05, 0.25, 0.5, 0.75, 0.95])
print(f"{len(events)} single changes, {odd} that were not; opened {sum(e['opened'] == 1 for e in events)}, "
      f"shut {sum(e['opened'] == -1 for e in events)}")
print("the area goes with the way to the power", np.quantile([e["area_power"] for e in events], [0, 1]).round(4),
      "and the rim to the power", np.quantile([e["side_power"] for e in events], [0, 1]).round(4))
print("hump in beats, at 5, 25, 50, 75, 95 of 100:", q.round(2), "| between 4 and 11:",
      np.mean((hump > 4) & (hump < 11)).round(3))
print("at a side of:", np.quantile(at, [0.05, 0.5, 0.95]).round(3))
print("gap:", np.quantile([e["gap"] for e in events], [0.05, 0.5, 0.95]).round(3),
      "ring areas:", np.quantile([e["ring_areas"] for e in events], [0.05, 0.5, 0.95]).round(3))
reg = (0.5 * h.G / h.TRI * (3 / 0.5 / h.G) ** 2) ** (1 / 3)
print(f"equal sides, gap 1, rings of 0.5: hump {HUMP * reg:.3f} at {AT * (0.5 * h.G / h.TRI / (6 / h.G)) ** (1 / 3):.4f}")
h.save("ho_changes.json", dict(hump_own=HUMP, at_own=AT, odd=odd, events=events, quantiles=q))
print(f"{time.time() - t0:.0f} s")
