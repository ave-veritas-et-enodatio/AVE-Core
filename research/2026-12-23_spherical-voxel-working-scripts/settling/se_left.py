"""Q2642 to Q2645: what is left over once the foam has settled, in J/m^3 for voxels of 1e-31 m, its sign, and how it fades as space grows. Reads out/skin.npz and out/skin2_*.json.
The survey part is a second program beside section 9QE's fits: own integrals, DESI's second release and Planck's three numbers only, no supernovae.
usage: se_left.py left | survey"""
from se_lib import *
import glob
import json

from scipy.optimize import minimize

R = EDGE
if sys.argv[1] == "left":
    say = Say("se_left.txt")
    one = BEAT / S ** 2                                                       # J/m^2 for one beat a s^2
    say("one beat for each s^2 is %.3e N/m; a skin of tension t on a ball of radius R = %.3e m leaves 2 t/R" % (one, R))
    z = np.load(os.path.join(OUT, "skin.npz"))
    for i, name in enumerate(z["names"][:3]):
        for a in (1.0, 2.0, 5.0, 7.0):
            t = z["noise"][i] + a * z["film"][i] / A1 * NW
            say("  cut square to the cube's %-6s, film %g N: tension %+7.3f beats/s^2 = %+.2e N/m, leftover %+.2e J/m^3 of outside push on the inside, %.1e times the measured level" % (name, a, t, t * one, 2 * t * one / R, abs(2 * t * one / R) / LEVEL))
    q = {}
    for f in glob.glob(os.path.join(OUT, "skin2_*.json")):
        o = json.load(open(f))
        q.setdefault((o["a"], o["kind"]), []).append((o["n"], o["settled"]))
    for (a, kind), v in sorted(q.items(), key=lambda x: (x[0][1], x[0][0])):
        v.sort()
        t = v[-1][1]
        far = (v[-1][1] * v[-1][0] - v[0][1] * v[0][0]) / (v[-1][0] - v[0][0]) if len(v) > 1 else None
        say("  settled, film %g N, %-4s: %s; without end in depth %s; leftover %+.2e J/m^3, %.1e times the measured level" % (
            a, kind, ", ".join("%d layers %.3f" % x for x in v), "%.3f beats/s^2" % far if far is not None else "not worked", 2 * (far if far is not None else t) * one / R, abs(2 * (far if far is not None else t) * one / R) / LEVEL))
    h = {a: [(n, e) for (b, k), v in q.items() if b == a and k == "heat" for n, e in sorted(v)] for a in (1.5, 2.0)}
    e = {a: (h[a][-1][1] * h[a][-1][0] - h[a][0][1] * h[a][0][0]) / (h[a][-1][0] - h[a][0][0]) for a in h}
    say("  a settled skin holds a drop together over a film of %.2f N (six layers %.2f)" % (1.5 - e[1.5] * .5 / (e[2.0] - e[1.5]), 1.5 - h[1.5][0][1] * .5 / (h[2.0][0][1] - h[1.5][0][1])))

    say("\nwhat strews by chance: voxel-beats in all that can have reached us")
    Om, Or = 0.315, 9.2e-5
    a = np.exp(np.linspace(np.log(1e-9), 0, 20001))
    E = np.sqrt(Om / a ** 3 + Or / a ** 4 + 1 - Om - Or)
    la = np.log(a)
    f = 1 / (a * E)
    way = np.concatenate([[0], np.cumsum(.5 * (f[1:] + f[:-1]) * np.diff(la))])
    way = way[-1] - way
    V4 = 4 * np.pi / 3 * np.trapezoid(a ** 3 * way ** 3 / E, la) * EDGE ** 4
    chance = HC / (S ** 2 * np.sqrt(V4))
    say("  space times time of our past %.3e m^4, voxel-beats %.2e; the root of that number times one beat, spread over it: %.2e J/m^3, %.1e of the measured level, either sign; times N in beats %.1e" % (V4, V4 / S ** 4, chance, chance / LEVEL, NW * chance / LEVEL))
    second = HC * (H0 / C) ** 2 / S ** 2
    say("  second power of size over radius: %.2e J/m^3, %.1e of the measured level; times N %.1e; times K of the laws (0.5 to 10.4 N) %.1e to %.1e" % (second, second / LEVEL, NW * second / LEVEL, .5 * NW * second / LEVEL, 10.44 * NW * second / LEVEL))
    push = CMB / 3
    say("  the light that fills space pushes with %.2e J/m^3; a settled drop answers with as much pull: %.2e of the measured level; it fades as 1/width^4, so at redshift 1 it was %.1e and at 1,100 %.1e of it" % (push, push / LEVEL, push * 16 / LEVEL, push * 1101 ** 4 / LEVEL))
    say.keep()

if sys.argv[1] == "survey":
    say = Say("se_left_survey.txt")
    D = [(.510, 13.588, .167, 21.863, .425, -.459), (.706, 17.351, .177, 19.455, .330, -.404), (.934, 21.576, .152, 17.641, .193, -.416), (1.321, 27.601, .318, 14.176, .221, -.434),
         (1.484, 30.512, .760, 12.817, .516, -.500), (2.330, 38.988, .531, 8.632, .101, -.431)]                                           # DESI's second release, as in wl_check.py
    inv = np.linalg.inv(1e-8 * np.array([[1598.9554, 17112.007, -36.311179], [17112.007, 811208.45, -494.79813], [-36.311179, -494.79813, 2.1242182]]))
    c, Og = 299792.458, 2.4728e-5
    Orr = Og * (1 + .2271 * 3.046)
    y = np.linspace(0, np.log(1e9), 6001)                                     # ln(1 + z)
    y = np.unique(np.r_[np.linspace(0, np.log(4), 1200), np.linspace(np.log(4), np.log(1200), 2400), np.linspace(np.log(1200), np.log(1e9), 2400)])
    u = np.exp(y)
    cum = lambda f: np.concatenate([[0], np.cumsum(.5 * (f[1:] + f[:-1]) * np.diff(y))])

    def hub(om, h, p):
        """growth rate over today's, with a level that goes as the growth rate to the power p"""
        base = om * u ** 3 + Orr / h ** 2 * u ** 4
        L0 = 1 - om - Orr / h ** 2
        e2 = base + L0
        for _ in range(200):
            new = base + L0 * e2 ** (p / 2)
            if p > 1:
                f = e2 - base - L0 * e2 ** (p / 2)                            # Newton
                new = e2 - f / (1 - L0 * p / 2 * e2 ** (p / 2 - 1))
            if abs(new / e2 - 1).max() < 1e-13:
                break
            e2 = new
        return 100 * h * np.sqrt(e2)

    def chi(x, p, fix):
        om, h, wb = x
        if not (.05 < om < .95 and .3 < h < 1.2 and .01 < wb < .04):
            return 1e6
        H = hub(om, h, p)
        rb = 3 * wb / 4 / Og
        dm = cum(c / H * u)
        s = c / H * u / np.sqrt(3 * (1 + rb / u))
        rs = cum(s)
        rs = rs[-1] - rs + s[-1]
        at = lambda f, z: np.interp(np.log1p(z), y, f)
        rd = at(rs, 1060.) * fix
        q = ((.295 * at(dm, .295) ** 2 * c / at(H, .295)) ** (1 / 3) / rd - 7.942) ** 2 / .075 ** 2
        for z, m, sm, k, sk, r in D:
            a, b = (at(dm, z) / rd - m) / sm, (c / at(H, z) / rd - k) / sk
            q += (a * a + b * b - 2 * r * a * b) / (1 - r * r)
        w = om * h * h
        g1 = .0783 * wb ** -.238 / (1 + 39.5 * wb ** .763)
        g2 = .56 / (1 + 21.1 * wb ** 1.81)
        zs = 1048 * (1 + .00124 * wb ** -.738) * (1 + g1 * w ** g2)
        v = np.array([np.sqrt(om) * 100 * h * at(dm, zs) / c, np.pi * at(dm, zs) / at(rs, zs), wb]) - (1.74963, 301.80845, .02237)
        return q + v @ inv @ v

    h, wb, om = .6736, .02237, .1430 / .6736 ** 2
    H = hub(om, h, 0.)
    s = c / H * u / np.sqrt(3 * (1 + 3 * wb / 4 / Og / u))
    rs = cum(s)
    fix = 147.09 / np.interp(np.log1p(1060.), y, rs[-1] - rs + s[-1])
    base = None
    x = np.array([.31, .68, .0224])
    rows = []
    for p in (0., .05, .1, .15, .2, .25, .5, 1., 1.5, 2., -.1, -.2):
        x0 = x if abs(p) > .01 else np.array([.31, .68, .0224])
        best = min((minimize(chi, a, args=(p, fix), method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-5, maxiter=2000)) for a in (x0, np.array([.31, .68, .0224]), np.array([.36, .62, .0224]))), key=lambda r: r.fun)
        base = best.fun if base is None else base
        x = best.x
        rows.append((p, best.fun - base))
        say("level goes as the growth rate to the power %5.2f: chi squared %9.2f, %+9.2f against a steady level (matter %.4f, h %.4f)" % (p, best.fun, best.fun - base, *best.x[:2]))
    rows.sort()
    pp, cc = np.array(rows).T
    k = np.polyfit(pp[abs(pp) < .26], cc[abs(pp) < .26], 3)
    g = np.linspace(-.2, .3, 5001)
    v = np.polyval(k, g)
    say("best at the power %.3f; over that by 4 at %.3f" % (g[v.argmin()], g[(g > g[v.argmin()]) & (v > v.min() + 4)][0]))
    say("section 9QE's fits as saved, upper end at two sigma: no supernovae 0.112, Pantheon+ 0.225, Union3.1 0.181, Dark Energy Survey 0.212")
    say.keep()
