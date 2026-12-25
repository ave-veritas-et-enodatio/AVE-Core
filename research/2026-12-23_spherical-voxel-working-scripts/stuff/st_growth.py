"""Q851 to Q854 and Q859. How the strengths grow from what is measured up to the voxel's scale, and what ripple each make of the coat would have.

Growth two steps deep, for the three pushes, the top quark's pull on the coat and the coat's self-push; starting values at the top quark's weight from Buttazzo and others, 2013 (arXiv:1307.3536, eqs. 55 to 60).
V = lambda |H|^4, so the ripple's weight squared is 2 lambda (246.22 GeV)^2. Of the matter only the top quark counts. t = ln(scale)."""
import json, math, os
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
V, HC, F = 246.21964, 1.973269804e-16, 16 * math.pi ** 2
MT, MH, AS = 172.57, 125.13, .1180
SPACINGS = {"5e-28 m": HC / 5e-28, "3.5e-29 m": HC / 3.5e-29, "Planck length": 1.220890e19}


def start(mt=MT, mh=MH, a3=AS):
    """g1^2 (5/3 of the plain one), g2^2, g3^2, y^2, lambda at the top quark's weight."""
    d, m = (a3 - .1184) / .0007, mt - 173.34
    return [5 / 3 * (.35830 + .00011 * m) ** 2, (.64779 + .00004 * m) ** 2, (1.1666 + .00314 * d - .00046 * m) ** 2, (.93690 + .00556 * m - .00042 * d) ** 2, .12604 + .00206 * (mh - 125.15) - .00004 * m]


def slope(t, z, steps=2):
    a, b, c, y, l = z
    one = [41 / 10 * a * a, -19 / 6 * b * b, -7 * c * c, y * (9 / 2 * y - 8 * c - 9 / 4 * b - 17 / 20 * a),
           l * (12 * l + 6 * y - 9 / 2 * b - 9 / 10 * a) - 3 * y * y + 9 / 16 * b * b + 27 / 400 * a * a + 9 / 40 * a * b]
    if steps == 1:
        return [2 * q / F for q in one]
    two = [a * a * (199 / 50 * a + 27 / 10 * b + 44 / 5 * c - 17 / 10 * y), b * b * (9 / 10 * a + 35 / 6 * b + 12 * c - 3 / 2 * y), c * c * (11 / 10 * a + 9 / 2 * b - 26 * c - 2 * y),
           y * (y * (-12 * y - 12 * l + 36 * c + 225 / 16 * b + 393 / 80 * a) + 6 * l * l - 108 * c * c - 23 / 4 * b * b + 1187 / 600 * a * a + 9 * b * c + 19 / 15 * a * c - 9 / 20 * a * b),
           l * l * (-156 * l - 72 * y + 54 * b + 54 / 5 * a) + l * y * (-3 / 2 * y + 40 * c + 45 / 4 * b + 17 / 4 * a) + l * (-73 / 16 * b * b + 1887 / 400 * a * a + 117 / 40 * a * b)
           + y * y * (15 * y - 16 * c - 4 / 5 * a) + y * (-9 / 8 * b * b - 171 / 200 * a * a + 63 / 20 * a * b) + 305 / 32 * b ** 3 - 3411 / 4000 * a ** 3 - 289 / 160 * b * b * a - 1677 / 800 * b * a * a]
    return [2 * (q / F + r / F ** 2) for q, r in zip(one, two)]


def go(z, mu0, mu1, steps=2, dense=False):
    s = solve_ivp(slope, (math.log(mu0), math.log(mu1)), z, args=(steps,), rtol=1e-10, atol=1e-13, dense_output=dense, method="LSODA")
    assert s.success, s.message
    return s if dense else s.y[:, -1]


def up(mu, **k):
    return go(start(**k), k.get("mt", MT), mu)


def ripple_without_push(mu, mt=MT, a3=AS):
    """The ripple's weight if the self-push is nought at the scale mu."""
    return brentq(lambda mh: up(mu, mt=mt, mh=mh, a3=a3)[4], 110, 145, xtol=1e-6)


def ripple_with_push(mu, push, mt=MT, a3=AS, steps=2):
    """The ripple's weight if the self-push is `push` at the scale mu. The other strengths at mu are set so that the measured ones come out at the top quark's weight. push = None: boundless, one step deep, followed as 1/lambda."""
    z0 = start(mt=mt, a3=a3); high = go(z0, mt, mu, steps)
    if push is None:
        def f(t, w):
            a, b, c, y, x = w; o = slope(t, [a, b, c, y, 0.], 1)
            return o[:4] + [-2 / F * (12 + x * (6 * y - 9 / 2 * b - 9 / 10 * a) + x * x * (-3 * y * y + 9 / 16 * b * b + 27 / 400 * a * a + 9 / 40 * a * b))]
        h1 = go(z0, mt, mu, 1)
        s = solve_ivp(f, (math.log(mu), math.log(50.)), list(h1[:4]) + [0.], rtol=1e-10, atol=1e-13, dense_output=True, method="LSODA")
        lam = lambda m: 1 / s.sol(math.log(m))[4]
    else:
        y = high[3]
        for _ in range(12):                                                             # the self-push works back on the top quark's pull; put that right at the lower end
            s = solve_ivp(slope, (math.log(mu), math.log(50.)), list(high[:3]) + [y, push], args=(steps,), rtol=1e-10, atol=1e-13, dense_output=True, method="LSODA")
            y *= z0[3] / s.sol(math.log(mt))[3]
        lam = lambda m: s.sol(math.log(m))[4]
    return brentq(lambda m: 2 * lam(m) * V * V - m * m, 60, 600)


def pairs_of_top_quarks(mu, a3=AS):
    """Pull and self-push boundless at mu (one step deep; the ratio of the two starts as the plain sum over pairs has it, 1). Returns top quark and ripple."""
    s0 = go(start(a3=a3), MT, mu, 1)
    def f(t, w):
        a, b, c, x, r = w                                                               # x = 1/y^2, r = lambda/y^2
        y = 1 / x; o = slope(t, [a, b, c, y, r * y], 1)
        return o[:3] + [-o[3] * x * x, o[4] * x - r * o[3] * x]
    s = solve_ivp(f, (math.log(mu), math.log(100.)), list(s0[:3]) + [1e-4, 1.], rtol=1e-10, atol=1e-13, dense_output=True, method="LSODA")
    at = lambda m: s.sol(math.log(m))
    top = brentq(lambda m: V * V / 2 / at(m)[3] - m * m, 110, 900)
    rip = brentq(lambda m: 2 * at(m)[4] / at(m)[3] * V * V - m * m, 110, 900)
    return top, rip


def share_of_the_top_quark(mu, **k):
    """How much of the coat's stiffness at the top quark's weight comes from the top quark's loops between there and mu. First from the growth of the stiffness, then as a sum over all scales of what each adds."""
    mt = k.get("mt", MT); s = go(start(**k), mt, mu, dense=True).sol
    t = np.linspace(math.log(mt), math.log(mu), 20001); y = s(t)[3]
    grow = np.concatenate([[0], np.cumsum((y[1:] + y[:-1]) / 2 * np.diff(t))]) * 6 / F
    adds = 6 / F * y * np.exp(-grow)
    return {"from the growth": 1 - math.exp(-grow[-1]), "from the sum": float(np.trapezoid(adds, t))}


def vanishes(**k):
    """Power of ten of the scale at which the self-push goes through nought; None if it does not below the Planck scale."""
    s = go(start(**k), k.get("mt", MT), 1.2209e19, dense=True).sol
    g = np.linspace(3, 19.08, 400); v = [s(x * math.log(10))[4] for x in g]
    for i in range(399):
        if v[i] > 0 >= v[i + 1]:
            return brentq(lambda x: s(x * math.log(10))[4], g[i], g[i + 1])


# what is measured, and how far it may lie off: top quark directly 0.29, by how often it is made 0.6 to 0.7; strong push 0.0009; ripple 0.11
SPREAD = [{}] + [{"mt": m} for m in (172.57 - .29, 172.57 + .29, 172.1 - .6, 172.1 + .6)] + [{"a3": a} for a in (.1171, .1189)] + [{"mh": h} for h in (125.02, 125.24)] + [{"mt": 171.5, "a3": .1189}, {"mt": 172.86, "a3": .1171}]
name = lambda k: ", ".join("%s %s" % ({"mt": "top", "a3": "strong push", "mh": "ripple"}[a], b) for a, b in k.items()) or "as measured"

if __name__ == "__main__":
    out = {"check: strengths at the Planck scale for the values of 2013 (published: lambda -0.0143, y 0.3825, g1 0.6154, g2 0.5055, g3 0.4873)":
           (lambda z: [z[4], math.sqrt(z[3]), math.sqrt(z[0]), math.sqrt(z[1]), math.sqrt(z[2])])(up(1.22089e19, mt=173.34, mh=125.15, a3=.1184)),
           "check: scale of no self-push for the values of 2013, power of ten": vanishes(mt=173.34, mh=125.15, a3=.1184)}
    out["self-push at 125 GeV"] = float(go(start(), MT, 125.13)[4])
    for w, mu in SPACINGS.items():
        z = up(mu)
        d = {"scale, GeV": mu, "self-push there": {name(k): float(up(mu, **k)[4]) for k in SPREAD},
             "ripple without self-push there, GeV": {name(k): ripple_without_push(mu, **k) for k in SPREAD if "mh" not in k},
             "strengths there: y, g1, g2, g3": [math.sqrt(z[3]), math.sqrt(z[0]), math.sqrt(z[1]), math.sqrt(z[2])],
             "ripple with a boundless self-push there, one step deep, GeV": ripple_with_push(mu, None), "the same with 2, one step deep": ripple_with_push(mu, 2., steps=1), "with 10, one step deep": ripple_with_push(mu, 10., steps=1),
             "with 2, two steps deep": ripple_with_push(mu, 2.), "with 1, two steps deep": ripple_with_push(mu, 1.), "with 0.5, two steps deep": ripple_with_push(mu, .5),
             "pairs of top quarks: top quark and ripple, GeV": pairs_of_top_quarks(mu), "share of the stiffness from the top quark": share_of_the_top_quark(mu)}
        out[w] = d
    out["check: boundless self-push, 1e19 GeV, top quark 175 (published: 180 +- 4 +- 5)"] = {"one step deep": ripple_with_push(1e19, None, mt=175.), "from 2, two steps deep": ripple_with_push(1e19, 2., mt=175.)}
    out["check: pairs of top quarks at 1e19, 1e17, 1e15 GeV (published 218 and 239, 223 and 246, 229 and 256)"] = [pairs_of_top_quarks(m) for m in (1e19, 1e17, 1e15)]
    out["scale of no self-push, power of ten"] = {name(k): vanishes(**k) for k in SPREAD}
    scan = [10 ** x for x in np.linspace(10.2, math.log10(1.22089e19), 30)]
    out["scan for the picture"] = {"scale, GeV": scan, "no self-push": [ripple_without_push(m) for m in scan], "no self-push, top quark 171.5": [ripple_without_push(m, mt=171.5) for m in scan], "no self-push, strong push 0.1171": [ripple_without_push(m, a3=.1171) for m in scan],
                                   "boundless, one step deep": [ripple_with_push(m, None) for m in scan], "from 2, two steps deep": [ripple_with_push(m, 2.) for m in scan], "pairs of top quarks": [pairs_of_top_quarks(m)[1] for m in scan]}
    json.dump(out, open(os.path.join(OUT, "growth.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if "scan" not in k}, indent=1))
