"""Test 16, the numbers that carry the answer a second way. The distances, the sound's way, the supernovae with their full covariance
and the minimizer without slopes are those of test 13's second program (../drift/dr_check.py), which shares with the first only the
reading of the files. The payers' books are done anew here, each stepped by an 8th-order rule with its own error control and with no
closed formula: a flow back from today, the matter that leaves over the event horizon with a horizon that knows the level it feeds
(the first program took that of a steady level), holes whose inside pulls, and a level tied to the event horizon.
Writes out/check.json."""
import json
import math
import os
import sys
import time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "drift")]
import dr_check as K                                                 # noqa: E402
import numpy as np                                                   # noqa: E402
from scipy.integrate import solve_ivp                                # noqa: E402
from scipy.optimize import brentq, minimize                          # noqa: E402

old = K.world
RULE = {"method": "DOP853", "rtol": 1e-10, "atol": 1e-14}


def books(sol, a, lo, hi, first):
    """a stepped quantity at growths of any shape; before its start it is 'first'"""
    a = np.asarray(a, float)
    n = np.log(np.ravel(a))
    v = np.atleast_2d(sol(np.clip(n, lo, hi)))
    return np.where(n < lo, first, v).reshape((v.shape[0],) + a.shape)


JUMP = []                                                            # redshift at which a flow sets in; the sums over redshift are cut there


def way(e2, z):
    """test 13's rule of Gauss in 48 places, but with a cut where the level jumps"""
    z = np.atleast_1d(np.asarray(z, float))
    cut = np.minimum(z, JUMP[0]) if JUMP else z
    s = 0.0
    for lo, hi in ((np.zeros_like(z), cut), (cut, z)):
        x = lo[:, None] + (K.GX[None, :] + 1) / 2 * (hi - lo)[:, None]
        s = s + (1 / np.sqrt(e2(1 / (1 + np.maximum(x, 0)))) @ K.GW) * (hi - lo) / 2
    return K.C / 100 * s


def far_way(e2, z):
    edges = np.unique(np.concatenate([np.linspace(0, math.log(1 + z), 13), [math.log(1 + j) for j in JUMP]]))
    s = 0.0
    for lo, hi in zip(edges[:-1], edges[1:]):
        x = lo + (K.GX + 1) / 2 * (hi - lo)
        s += (hi - lo) / 2 * float(np.sum(K.GW * np.exp(x) / np.sqrt(e2(np.exp(-x)))))
    return K.C / 100 * s


def world(make, dial, h, wbc, wb):
    JUMP[:] = [dial[0]] if make == "flow" else []
    if make not in ("flow", "leaves", "holes", "event"):
        return old(make, dial, h, wbc, wb)
    ol = K.rest(h, wbc)
    if make == "flow":
        zs, share, n, matter = dial
        s = -math.log(1 + zs)
        r = solve_ivp(lambda x, y: [-n * y[0] - 3 * share], (0, s), [0.0], dense_output=True, **RULE)
        taken = r.y[0, -1] * math.exp(3 * s) if matter else 0.0
        u = ol / (1 - taken)

        def e2(a):
            a = np.asarray(a, float)
            on = a >= math.exp(s)
            w = np.where(on, books(r.sol, np.maximum(a, math.exp(s)), s, 0.0, 0.0)[0], 0.0)
            return (wbc - np.where(on, taken * u, 0.0)) * a ** -3 + K.warm(a) + u * (1 + w)
        return e2, wbc
    if make == "leaves":
        share = dial[0]
        n = np.linspace(-8.0, 12.0, 8001)
        a = np.exp(n)
        rad = K.warm(np.minimum(a, 1.0)) * np.where(a > 1, a ** -4.0, 1.0)
        e = np.sqrt(wbc * a ** -3 + rad + ol)
        start = None
        for _ in range(8):
            f = 1 / (a * e)
            x = np.concatenate([np.cumsum((0.5 * (f[1:] + f[:-1]) * np.diff(n))[::-1])[::-1], [0.0]]) + f[-1]        # comoving event horizon with its tail
            lg = np.log(1 / (a * x * e))

            def step(m, y):                                          # ln of the matter that would be left, and what it gave, for a start long ago
                q = 3 * share * math.exp(np.interp(m, n, lg))
                return [-3 - q, q * math.exp(y[0])]
            done = solve_ivp(step, (-7.5, 12.0), [22.5, 0.0], method="DOP853", rtol=1e-10, atol=1e-12, dense_output=True, max_step=0.2).sol

            def since(b, m):                                         # matter and level at m if it all begins at b
                y, y0 = done(m), done(b)
                k = wbc * math.exp(-3 * b - y0[0])
                return k * np.exp(y[0]), k * (y[1] - y0[1])
            b = brentq(lambda b: sum(since(b, 0.0)) - wbc - ol, -7.4, -0.2, xtol=1e-11)
            v = since(b, np.maximum(n, b))
            e = np.sqrt(np.where(n < b, wbc * a ** -3, v[0] + v[1]) + rad)
            if start is not None and abs(b - start) < 1e-8:
                break
            start = b

        def e2(a):
            a = np.asarray(a, float)
            m = np.clip(np.log(np.ravel(a)), b, 0.0)
            v = [q.reshape(a.shape) for q in since(b, m)]
            return np.where(a > math.exp(b), v[0] + v[1], wbc * a ** -3) + K.warm(a)
        return e2, wbc
    if make == "holes":
        def stars(z):
            return 0.015 * (1 + z) ** 2.7 / (1 + ((1 + z) / 2.9) ** 5.6)
        lo = math.log(1 / 2001.0)

        def step(m, y, k):
            a = math.exp(m)
            q = k * stars(1 / a - 1) / math.sqrt(wbc * a ** -3 + float(K.warm(np.array(a))) + max(y[0] - y[1] * a ** -3, 0.0))
            return [q * a ** -3, q]                                  # what pulls, for each volume; matter it took, for each volume of today

        def run(k, dense=False):
            return solve_ivp(step, (lo, 0.0), [0.0, 0.0], args=(k,), method="DOP853", rtol=1e-9, atol=1e-13, dense_output=dense)
        k = brentq(lambda k: run(k).y[0, -1] - run(k).y[1, -1] - ol, 0.0, 200.0, xtol=1e-10)
        s = run(k, True).sol

        def e2(a):
            a = np.asarray(a, float)
            v = books(s, np.maximum(a, math.exp(lo)), lo, 0.0, 0.0)
            return np.where(a > math.exp(lo), v[0] - v[1] * a ** -3, 0.0) + wbc * a ** -3 + K.warm(a)
        return e2, wbc
    c = dial[0]                                                      # the level goes as one over the event horizon squared

    def step(m, y):
        a = math.exp(m)
        lev = math.exp(y[0])
        return [-2 + 2 / c * math.sqrt(lev / (wbc * a ** -3 + float(K.warm(np.array(a))) + lev))]
    s = solve_ivp(step, (0.0, -9.0), [math.log(ol)], dense_output=True, **RULE).sol

    def e2(a):
        a = np.asarray(a, float)
        n = np.log(np.ravel(a))
        lev = np.exp(s(np.maximum(n, -9.0))[0] + np.where(n < -9, -2 * (n + 9), 0.0)).reshape(a.shape)
        return wbc * a ** -3 + K.warm(a) + lev
    return e2, wbc


K.world, K.way, K.far_way = world, way, far_way


class Full(K.Full):
    """chi squared with test 13's second formula for the galaxies' ruler, or with the first program's, to see what that alone does"""
    same = False

    def chi(self, make, dial, h, wbc, wb):
        e2, early = world(make, dial, h, wbc, wb)
        m, k = way(e2, K.BZ), K.C / 100 / np.sqrt(e2(1 / (1 + K.BZ)))
        rd = K.d.yard(wb, early) if self.same else 147.05 * (wb / 0.02236) ** -0.13 * ((early + K.REST - K.OG) / 0.1432) ** -0.23 * (3.044 / 3.04) ** -0.1
        t = np.array([{"DV_over_rs": (z * x * x * y) ** (1 / 3), "DM_over_rs": x, "DH_over_rs": y}[q] for z, x, y, q in zip(K.BZ, m, k, K.BK)]) / rd
        v = np.array([K.TURN * K.theta(e2, wb, early), wb, early]) - K.d.SKY
        c = float(np.sum((K.BROOT @ (t - K.BV)) ** 2)) + float(v @ np.linalg.solve(K.d.SKYCOV, v))
        if self.name:
            r = self.m - 5 * np.log10((1 + self.zh) * way(e2, self.z))
            c += float(r @ self.inv @ r - (self.one @ r) ** 2 / self.one.sum())
        return c


fits = json.load(open(os.path.join(HERE, "out", "fits.json")))
more = json.load(open(os.path.join(HERE, "out", "more.json")))


def low(sky, make, dial, p, scale=(0.004, 0.0006, 0.0001), rounds=6):
    """lowest chi squared over the three numbers of space, by a rule that takes no slopes"""
    f = minimize(lambda y: sky.chi(make, dial, *(np.array(p) + y * np.array(scale))), np.zeros(3), method="Powell", options={"xtol": 1e-2, "ftol": 1e-7, "maxiter": rounds})
    return float(f.fun), list(np.array(p) + f.x * np.array(scale))


def job(what):
    sn, make, key = what
    t = time.time()
    r = fits[str(sn)]
    sky = Full(sn)
    out = {"set": str(sn), "what": f"{make} {key}"}
    if make == "limit":                                              # chi squared at the share that the first program calls the most, over a steady level
        nm, zs = key
        d = more[str(sn)]["edge"][nm] if zs == "edge" else r["flows"][f"{nm} | {zs}"]
        z = more[str(sn)]["edge"]["redshift"] if zs == "edge" else zs
        kind, dial, p, first = "flow", (z, d["at most"], 4 if nm.startswith("light") else 3, nm.endswith("matter")), d["p there"], 4 - d["gain"]
        out["share"] = d["at most"]
    elif make == "drift":
        d = r["drift"][key]
        kind, dial, p, first = "flow", (d["zs"], d["share"], 4, False), d["p"], -d["gain"]
    elif make == "leaves":
        d = r["leaves"]
        kind, dial, p, first = make, (d["at most"]["share"],), d["p there"], 4 - d["gain"]
    elif make == "holes":
        d = r["holes"]["Madau and Dickinson"]
        kind, dial, p, first = make, (), d["p"], d["against steady"]
    else:
        d = r["event"]
        kind, dial, p, first = make, (d["dial"],), d["p"], d["against steady"]
    base = sky.chi("steady", (), *r["p"])
    out |= {"first": first, "second": sky.chi(kind, dial, *p) - base}
    if sn in (None, "Union3.1") and make in ("limit", "leaves"):     # its own lowest place, for the steady level and with the payer
        n = 2 if make == "leaves" else 6
        out["own lowest"] = low(sky, kind, dial, p, rounds=n)[0] - low(sky, "steady", (), r["p"])[0]
    sky.same = True
    out["same ruler"] = sky.chi(kind, dial, *p) - sky.chi("steady", (), *r["p"])
    out["seconds"] = time.time() - t
    return out


if __name__ == "__main__":
    sets = [None, "Pantheon+", "Union3.1", "DES-Dovekie"]
    jobs = [(s, "leaves", "") for s in sets] + [(s, "holes", "") for s in sets]
    jobs += [(s, "limit", ("light, from outside", z)) for z in (0.5, 1.0, 2.0, "edge") for s in sets]
    jobs += [(s, "limit", (nm, 0.5)) for nm in ("light, out of matter", "slow, out of matter") for s in sets]
    jobs += [(s, "drift", "light, from outside") for s in sets] + [(s, "event", "") for s in sets]
    with Pool(4) as pool:
        got = pool.map(job, jobs, chunksize=1)
    worst = {"second": 0.0, "same ruler": 0.0}
    print("chi squared over a steady level: first way | second way | second way with the first one's formula for the galaxies' ruler | second way at its own lowest place")
    for q in got:
        for k in worst:
            worst[k] = max(worst[k], abs(q["first"] - q[k]))
        print(f"{q['set']:12s} {q['what']:44s} {q['first']:8.3f} | {q['second']:8.3f} | {q['same ruler']:8.3f}" + (f" | {q['own lowest']:8.3f}" if "own lowest" in q else "") + f"   ({q['seconds']:.0f} s)")
    print(f"worst difference between the two ways {worst['second']:.3f}, with the same ruler {worst['same ruler']:.3f}")
    json.dump({"rows": got, "worst": worst}, open(os.path.join(HERE, "out", "check.json"), "w"), indent=1)
