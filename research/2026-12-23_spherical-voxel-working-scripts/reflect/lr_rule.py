"""Q2510 to Q2513. The books' rule, put in by hand on a chain: wall by wall, and as seen from outside.

Wall by wall: J = sum over junctions of Gamma^2, Gamma = tanh((s' - s)/2). Walls and seams both go down its slope. A step is one tick of every cell.
"""
from lr_lib import *
from scipy.optimize import minimize


def down(lc, ll, ticks, ends=(0., 0.), ring=False, hold_walls=False, rate=1.):
    """Every tick each wall and each seam moves down the slope of J. rate = 1: a cell that can move both goes half way to the mean of its neighbors."""
    lc, ll = lc.copy(), ll.copy()
    for _ in range(ticks):
        s = .5 * (ll - lc); x = np.concatenate([[s[-1]], s, [s[0]]]) if ring else np.concatenate([[ends[0]], s, [ends[1]]])
        G = np.tanh(np.diff(x) / 2); slope = G * (1 - G * G); dJ = slope[:-1] - slope[1:]                      # dJ/ds of each cell (x derivative 1/2 twice over)
        ll -= rate * .5 * dJ; lc += 0 if hold_walls else rate * .5 * dJ
    return lc, ll


def by_walls(N=60):
    rng = np.random.default_rng(8); lc, ll = .2 * rng.normal(size=N), .2 * rng.normal(size=N); a, b = down(lc, ll, 60000); s = .5 * (b - a); out = {}
    out["free walls and seams"] = {"largest step of the ohms left, start and end": [np.abs(np.diff(.5 * (ll - lc))).max(), np.abs(np.diff(s)).max()], "ohms off the outside line's, start and end": [np.abs(.5 * (ll - lc)).max(), np.abs(s).max()],
        "largest change of a cell's delay": np.abs((a + b) - (lc + ll)).max() / 2, "largest difference between a wall's rise and its seam's fall": np.abs((a - lc) + (b - ll)).max()}
    x = np.arange(N); load = .1 * np.exp(-((x - N / 2) ** 2) / (2 * 6. ** 2)); a, b = down(load, np.zeros(N), 120000, hold_walls=True); i = load > 1e-3
    out["walls carry a load and are held"] = {"seams' rise over walls' rise, least and most": [(b[i] / a[i]).min(), (b[i] / a[i]).max()], "delay's rise over the load": [((a + b) / 2 / load)[i].min(), ((a + b) / 2 / load)[i].max()], "walls alone would give": .5}
    return out


def on_a_ring(N=40):
    out = {}
    for seed, mean in ((1, .1), (2, -.3)):
        z = np.random.default_rng(seed).normal(size=N) * .2; s0 = z - z.mean() + mean; a, b = down(-s0, s0, 60000, ring=True); s = .5 * (b - a); out["ring %d" % seed] = {"mean of ln Z at the start": s0.mean(), "ln Z at the end, least and most": [s.min(), s.max()], "in ohms, if 0 is 376.73": 376.73 * math.exp(s.mean())}
    return out


def how_slow():
    t = []; W = (8, 12, 16, 24, 32)
    for w in W:
        N = 12 * w; x = np.arange(N) - N / 2; s = .01 * np.exp(-x ** 2 / (2 * w * w)); n = 0
        while s.max() > .005:
            s = s + .25 * (np.roll(s, 1) - 2 * s + np.roll(s, -1)); n += 1                                       # the same rule for small steps
        t.append(n)
    p = np.polyfit(np.log(W), np.log(t), 1)[0]; age = 13.8e9 * 3.156e7
    # halving a patch of half-width w takes c1 w^2 ticks; fastest thinkable: a cell goes all the way to the mean of its neighbors at every tick, twice as fast
    c1 = t[-1] / W[-1] ** 2 / 2; reach = lambda a: math.sqrt(age * CL / a / c1) * a
    return {"half-width of the patch in cells, ticks to halve it": list(zip(W, t)), "power": p, "half-width that is halved in 13.8 billion years at one tick per voxel time, m, at 3.5e-29 m": reach(WIDE), "at the Planck length": reach(PLANCK), "ticks to halve a patch as wide as the Earth, years, at 3.5e-29 m": c1 * (6.4e6 / WIDE) ** 2 * WIDE / CL / 3.156e7}


def from_outside(N=40, seed=3):
    rng = np.random.default_rng(seed); x = np.arange(N); smooth = np.exp(-((x[:, None] - x[None]) ** 2) / (2 * 3. ** 2)); f = lambda: smooth @ rng.normal(size=N)
    a, b = f(), f(); lc0, ll0 = .1 * a / a.std(), .1 * b / b.std(); v0 = np.concatenate([lc0, ll0])

    def back(v, ws):
        C, L = np.exp(v[:N]), np.exp(v[N:]); J = 0.; g = np.zeros(2 * N)
        for w in ws:
            V, I, r, _ = scatter(C, L, w); c = 2 * math.cos(math.asin(w / 2)); dr = np.concatenate([1j * w * C * V * V, -1j * w * L * I * I]) / c   # first-order change of what comes back
            J += abs(r) ** 2 / len(ws); g += 2 * np.real(np.conj(r) * dr) / len(ws)
        return J, g
    e = 1e-6; i = 7; probe = v0.copy(); probe[i] += e; q = v0.copy(); q[i] -= e; ws = np.linspace(.05, 1.5, 30); check = [(back(probe, ws)[0] - back(q, ws)[0]) / (2 * e), back(v0, ws)[1][i]]
    ohms = lambda v: .5 * (v[N:-1] - .5 * (v[:N - 1] + v[1:N])); delay = lambda v: .5 * (v[N:-1] + .5 * (v[:N - 1] + v[1:N])); out = {"slope by differences and by the formula": check}
    for name, w in (("30 colors from 0.05 to 1.5 of the voxel's rate", ws), ("one color, 0.5", [.5])):
        s = 1e4 if len(w) > 1 else 1e2; r = minimize(lambda v: tuple(s * y for y in back(v, w)), v0, jac=True, method="L-BFGS-B", options=dict(maxiter=20000, maxfun=40000, maxcor=60, ftol=1e-18, gtol=1e-13)); v = r.x
        z0, z1 = ohms(v0), ohms(v); d0, d1 = delay(v0), delay(v)
        out[name] = {"power back, start, end, start over end": [back(v0, w)[0], back(v, w)[0], back(v0, w)[0] / back(v, w)[0]], "ohms uneven (root mean square about nought), start, end, end over start": [np.sqrt((z0 ** 2).mean()), np.sqrt((z1 ** 2).mean()), math.sqrt((z1 ** 2).mean() / (z0 ** 2).mean())],
                     "delays, start against end: correlation": np.corrcoef(d0, d1)[0, 1], "steps downhill": r.nit}
    return out


if __name__ == "__main__":
    save("rule", {"Q2510": by_walls(), "Q2511": on_a_ring(), "Q2512": how_slow(), "Q2513": from_outside()})
