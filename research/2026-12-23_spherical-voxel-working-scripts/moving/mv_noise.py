"""Q1724: how much light's noise and the electron's filled sea mind where a bubble lies.

Part 1. Foams of 125 bubbles. One bubble is moved by a tenth of the spacing, any way: the change of light's noise, plainly, and with the walls
under 0.2 wide taken with whole lines as in mv_wall.py; and the change of the electron's filled sea, with the second tie and without.
Part 2 (not among the fixed lines). Foams in good order, a bubble for each point of a body-centered net: how much light's noise and the filled
sea rise when the net is stretched by a little without a change of room. That is a stiffness, in hbar c/s^4.
Part 3 (not among the fixed lines). In the same foams one bubble alone is moved: the spring that holds it, and by Lindemann's rule of thumb the
inertia under which its own unrest would melt the pattern, as helium's does. Writes out/noise.json."""
import itertools
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mv_net as mv                                                                                           # noqa: E402
import mv_swap as ms                                                                                          # noqa: E402
import numpy as np                                                                                            # noqa: E402

t0 = time.time()


def light(raw):
    """noise, plain; and with the small walls' own levels counted with whole lines"""
    C, K, R = mv.light_parts(raw)
    plain = 0.5 * mv.noise(raw).sum()
    Kk = np.asarray(abs(R).T @ K).ravel() if R.shape[0] == len(K) else np.asarray(abs(R) @ K).ravel()
    width = np.sqrt(raw["dual_area"] * 4 / np.sqrt(3))
    fix = 0.0
    for k in np.nonzero(width < 0.2)[0]:
        fix += ms.whole(Kk[k] / ms.E2, ms.E2 / C[k], 30) - 0.5 * np.sqrt(Kk[k] / C[k])
    return plain, plain + fix


rows = []
for seed in range(6):
    rng = np.random.default_rng(900 + seed)
    pts, side = mv.throw(125, 400 + seed)
    raw = mv.settle(pts, side)
    a0 = light(raw)
    net = mv.on(raw, "foam")
    b0, c0 = mv.sea(net, 1.0), mv.sea(net, 0.0)
    for _ in range(16):
        d = rng.standard_normal(3)
        d *= 0.1 / np.linalg.norm(d)
        p = pts.copy()
        p[rng.integers(125)] += d
        r1 = mv.settle(p, side)
        a1 = light(r1)
        net = mv.on(r1, "foam")
        rows.append([a1[0] - a0[0], a1[1] - a0[1], mv.sea(net, 1.0) - b0, mv.sea(net, 0.0) - c0])
    print(seed, a0[0] / 125, a0[1] / 125, b0 / 125, c0 / 125, f"{time.time()-t0:.0f} s", flush=True)
rows = np.array(rows)
med = np.median(abs(rows), 0)
out = dict(moves=len(rows), change=rows.tolist(),
           median=dict(light_plain=float(med[0]), light_whole_lines=float(med[1]), sea_tied=float(med[2]), sea_bare=float(med[3])),
           middle_80=dict(light_whole_lines=np.percentile(abs(rows[:, 1]), [10, 90]).tolist(), sea_tied=np.percentile(abs(rows[:, 2]), [10, 90]).tolist()),
           per_bubble=dict(light_plain=a0[0] / 125, light_whole_lines=a0[1] / 125, sea_tied=b0 / 125, sea_bare=c0 / 125),
           like_each_other=float(np.corrcoef(rows[:, 1], rows[:, 2])[0, 1]))
print(json.dumps({k: v for k, v in out.items() if k != "change"}, indent=1))

# part 2: a body-centered foam, two bubbles a cube, m cubes a side; s = 1 means a cube of side 2^(1/3)
stiff = {}
for m in (3, 4):
    cube = 2 ** (1 / 3)
    side = m * cube
    base = np.array(list(itertools.product(range(m), repeat=3))) * cube
    pts = np.vstack([base, base + cube / 2]) + 0.123
    pts = pts + 1e-9 * np.random.default_rng(0).standard_normal(pts.shape)  # so that rounding cuts all images alike
    raw = mv.settle(pts, side)
    vol = side ** 3
    res = {}
    for name, F in (("along the cube", lambda e: np.diag([np.exp(e), np.exp(-e), 1.0])),
                    ("slant", lambda e: np.array([[np.cosh(e / 2), np.sinh(e / 2), 0], [np.sinh(e / 2), np.cosh(e / 2), 0], [0, 0, 1.0]]))):
        got = []
        for e in (-0.04, 0.0, 0.04):
            r = mv.bend(raw, F(e))
            net = mv.on(r, "foam")
            got.append([0.5 * mv.noise(r).sum(), mv.sea(net, 1.0), mv.sea(net, 0.0)])
        got = np.array(got) / vol
        second = (got[0] + got[2] - 2 * got[1]) / 0.04 ** 2
        # energy a room = 2 C' e^2 for the first (strains e and -e), G e^2/2 for the second (turnless shear, e/2 each way)
        second = second / (4 if name == "along the cube" else 1)
        res[name] = dict(light=float(second[0]), sea_tied=float(second[1]), sea_bare=float(second[2]))
        res["noise a bubble"] = got[1].tolist()
    stiff[f"{2*m**3} bubbles"] = res
    print(m, json.dumps(res), f"{time.time()-t0:.0f} s", flush=True)
out["ordered"] = stiff

# part 3: one bubble of the body-centered foam of 54 or 128, moved by a little; energy = half the spring times the way squared
cube = 2 ** (1 / 3)
near = cube * np.sqrt(3) / 2                                                 # the nearest neighbor's distance
spring = {}
for m in (3, 4):
    side = m * cube
    base = np.array(list(itertools.product(range(m), repeat=3))) * cube
    pts = np.vstack([base, base + cube / 2]) + 0.123 + 1e-9 * np.random.default_rng(0).standard_normal((2 * m ** 3, 3))

    def both(p):
        r = mv.settle(p, side)
        return np.array([0.5 * mv.noise(r).sum(), mv.sea(mv.on(r, "foam"), 1.0)])
    e0 = both(pts)
    got = {}
    for name, d in (("100", (1, 0, 0)), ("110", (1, 1, 0)), ("111", (1, 1, 1))):
        d = 0.04 * np.array(d) / np.linalg.norm(d)
        p, q = pts.copy(), pts.copy()
        p[0] += d
        q[0] -= d
        got[name] = ((both(p) + both(q) - 2 * e0) / 0.04 ** 2).tolist()
    spring[f"{2*m**3} bubbles"] = got
    print(m, json.dumps(got), f"{time.time()-t0:.0f} s", flush=True)
light_k = float(np.mean([v[0] for v in got.values()]))
# mean square of the way of a mass M on a spring k in its lowest state: 3 hbar/(2 sqrt(k M)); it melts when the root passes gamma times `near`
melt = {str(g): float((3 / (2 * g ** 2 * near ** 2)) ** 2 / light_k) for g in (0.26, 0.29, 0.3)}
out["one_bubble"] = dict(spring=spring, light_alone=light_k, melts_under_inertia_in_beats=melt)
print(json.dumps(melt))
json.dump(out, open(os.path.join(mv.OUT, "noise.json"), "w"), indent=1)
