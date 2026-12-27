"""Test 16 of the plan (lines Q2772 to Q2785): what each payer does to the growth of space.

The survey tools are test 13's (../drift/dr_sky.py). What a survey calls the level is everything that is not matter as the early sky
saw it. So a payer made of matter enters as matter that is missing. All levels here are over today's critical density; a is the
growth over today's; om, orad and ol are matter, light and today's level as the survey reads them.

  Flow     something under way pays the share d[0] of the bill since redshift zs and is just used up today. n = 4: it travels like
           light; n = 3: it is slow. born 'outside': it is there all at once at zs; 'matter': it is made out of matter at zs
  Leaves   the share d[0] of the matter that recedes over the event horizon turns into level; the vacuum starts empty
  Holes    matter that falls in turns into stuff that pulls as the level does; the level goes with all the stars made so far
  Horizon  the level goes as one over the square of a horizon's size: 'event', 'farthest' (light in view), 'recede' (light's speed)
  Added after the first fits:
  Spread   as Flow from outside, but it sets in over a stretch of ln(1+z) and not at one stroke
  Edge     a flow like light that came over the place where space recedes at light's speed, at all times past and to come, and pays
           the share d[0] of the bill as it gets here
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "drift")]

import numpy as np                                                   # noqa: E402
from scipy.integrate import cumulative_simpson                       # noqa: E402
from scipy.interpolate import CubicSpline, PchipInterpolator         # noqa: E402

import dr_sky as D                                                   # noqa: E402

KINDS = [None] + D.NEW
_plain = D.space


def space(make, dials, a, h, wbc, wb):
    """test 13's books, and besides them any payer with its own law"""
    if not hasattr(make, "level"):
        return _plain(make, dials, a, h, wbc, wb)
    h2 = h * h
    ol = h2 - wbc - D.OREST
    lev = h2 * make.level(dials, a, (wbc + D.ONU0) / h2, (D.OG + 2 * D.ONU) / h2, ol / h2)
    return wbc * a ** -3 + D.OG * a ** -4 + D.neutrinos(a) + lev, lev, wbc


D.space = space

N = np.linspace(-9.0, 0.0, 3001)                                     # ln(growth)
AN = np.exp(N)
CELL = float(D.LG[1] - D.LG[0])                                      # a jump is drawn as a ramp over one cell of dr_sky's grid, so that sums over it come out right


def horizon_event(om, orad, ol):
    """the event horizon over c/H, on the grid N: how far something can still get that sets out then, for a steady level"""
    x = np.concatenate([np.linspace(0, 1, 401)[:-1], np.exp(np.linspace(0, 9.0, 3001))])     # x = 1/a
    way = np.concatenate([[0.0], np.cumsum(np.diff(x) * _gauss(lambda t: 1 / np.sqrt(om * t ** 3 + orad * t ** 4 + ol), x))])
    chi = way[400:][::-1]                                            # comoving, over c/H0, at a = exp(N)
    return AN * chi * pace(om, orad, ol)


def pace(om, orad, ol, lev=None):
    return np.sqrt(om * AN ** -3 + orad * AN ** -4 + (ol if lev is None else lev))


def _gauss(f, x):
    """mean of f over each step of x, three points"""
    m, h = (x[1:] + x[:-1]) / 2, np.diff(x) / 2
    k = math.sqrt(0.6)
    return (5 * f(m - k * h) + 8 * f(m) + 5 * f(m + k * h)) / 18


def total(f):
    """the running integral over N"""
    return cumulative_simpson(f, x=N, initial=0)


def drawn(lev, a, first=None):
    """a level given on the grid N, at any growth a; before the grid it stays as at its start"""
    n = np.log(a)
    return np.where(n < N[0], lev[0] if first is None else first, PchipInterpolator(N, lev)(np.clip(n, N[0], 0.0)))


class Flow:
    def __init__(self, zs, n=4, born="outside"):
        self.zs, self.n, self.born = zs, n, born

    def parts(self, f, a):
        """what is under way, and what was taken out of matter for it, both over the vacuum's own level"""
        s = 1 / (1 + self.zs)
        on = np.clip(np.log(a / s) / CELL + 0.5, 0.0, 1.0)
        way = 3 * f / self.n * (a ** -self.n - 1)
        taken = 3 * f / self.n * (s ** -self.n - 1) * s ** 3 if self.born == "matter" else 0.0
        return on * way, on * taken * a ** -3, taken

    def level(self, d, a, om, orad, ol):
        way, gone, taken = self.parts(d[0], a)
        return ol * (1 + way - gone) / (1 - taken)

    def stroke(self, f, om, ol):
        """what it takes at one stroke, over all matter there is at that time"""
        s = 1 / (1 + self.zs)
        way = 3 * f / self.n * (s ** -self.n - 1)
        taken = self.parts(f, 1.0)[2]
        u = ol / (1 - taken)                                         # the vacuum's own level
        return way * u / (om * s ** -3)


class Spread:
    """added after: the onset is spread evenly in ln(1+z) as a bell of half-width 'over', drawn with nine flows"""
    def __init__(self, zs, over):
        x, w = np.polynomial.hermite_e.hermegauss(9)
        self.flows = [(k / w.sum(), Flow(math.exp(max(1e-3, math.log(1 + zs) + over * t)) - 1)) for t, k in zip(x, w)]

    def level(self, d, a, om, orad, ol):
        return ol * (1 + sum(k * f.parts(d[0], a)[0] for k, f in self.flows))


class Edge:
    """added after: what is under way at growth a is all that will be given over later and has set out already"""
    M = np.linspace(-9.0, 7.0, 6401)

    def way(self, a, om, orad, ol):
        g = np.exp(self.M)
        run = 1 / np.sqrt(om * g ** -3 + orad * g ** -4 + ol) / g    # d(comoving way)/d ln(growth), over c/H0
        chi = cumulative_simpson(run, x=self.M, initial=0)
        far = np.interp(chi + run, chi, self.M)                      # c/(aH) further on: when what sets out now from c/H arrives
        return 0.75 * (np.exp(4 * (np.interp(np.log(np.maximum(a, math.exp(-9))), self.M, far) - np.log(np.maximum(a, math.exp(-9))))) - 1)

    def level(self, d, a, om, orad, ol):
        return ol * (1 + d[0] * self.way(a, om, orad, ol)) / (1 + d[0] * float(self.way(np.array([1.0]), om, orad, ol)[0]))


class Leaves:
    def books(self, share, om, orad, ol):
        g = 1 / horizon_event(om, orad, ol)                          # c/(H R)
        G = total(g)
        thin = np.exp(-3 * share * G)
        took = total(np.exp(-3 * N) * thin * g)
        M0 = om * (1 - np.exp(-3 * share * (G[-1] - G)))             # matter missing today, by when it began
        u0 = 3 * share * om * np.exp(3 * share * G) * (took[-1] - took)
        k = u0 - M0 - ol                                             # has to be nought; falls with a later beginning
        if k[0] < 0:
            return None
        i = int(np.argmax(k < 0))
        t = k[i - 1] / (k[i - 1] - k[i])
        Gb, tb = G[i - 1] + t * (G[i] - G[i - 1]), took[i - 1] + t * (took[i] - took[i - 1])
        on = N >= N[i - 1] + t * (N[i] - N[i - 1])
        u = np.where(on, 3 * share * om * math.exp(3 * share * Gb) * (took - tb), 0.0)
        M = np.where(on, om * np.exp(-3 * N) * (1 - np.exp(-3 * share * (G - Gb))), 0.0)
        return g, u, M, N[i - 1] + t * (N[i] - N[i - 1])

    def level(self, d, a, om, orad, ol):
        b = self.books(d[0], om, orad, ol) if d[0] > 1e-6 else None
        if b is None:                                                # too little to fill the vacuum since a = exp(-9): steady since then
            return np.full_like(a, ol)
        return drawn(b[1] - b[2], a, 0.0)


def stars_md(z):
    """stars made, in suns a year and cubic megaparsec of today's room (Madau and Dickinson 2014, their equation 15)"""
    return 0.015 * (1 + z) ** 2.7 / (1 + ((1 + z) / 2.9) ** 5.6)


def stars_mf(z):
    """the same by Madau and Fragos 2017"""
    return 0.01 * (1 + z) ** 2.6 / (1 + ((1 + z) / 3.2) ** 6.2)


class Holes:
    def __init__(self, stars=stars_md):
        self.made = stars(1 / AN - 1)

    def books(self, om, orad, ol):
        """the stuff inside, the matter it took, both scaled to today's level; and the energy scale"""
        lev = None
        for _ in range(4):
            e = pace(om, orad, ol, lev)
            took, inside = total(self.made / e), total(self.made / e * AN ** -3)
            k = ol / (inside[-1] - took[-1])
            lev = k * (inside - took * AN ** -3)
        return k * inside, k * took * AN ** -3, k

    def level(self, d, a, om, orad, ol):
        u, M, _ = self.books(om, orad, ol)
        return drawn(u - M, a, 0.0)


class Horizon:
    def __init__(self, which):
        self.which = which

    def level(self, d, a, om, orad, ol):
        if self.which == "recede":                                   # a fixed share of everything, always
            return ol * (om * a ** -3 + orad * a ** -4) / (om + orad)
        sign = {"event": 1.0, "farthest": -1.0}[self.which]
        k = 900
        n = np.linspace(0, -9.0, k + 1)
        dn = n[1] - n[0]
        c = 2 * sign / max(d[0], 1e-3)

        def rate(m, y):
            r = math.exp(y)
            return -2 + c * math.sqrt(r / (r + om * math.exp(-3 * m) + orad * math.exp(-4 * m)))
        y = [math.log(ol)]
        for m in n[:-1]:
            k1 = rate(m, y[-1])
            k2 = rate(m + dn / 2, y[-1] + dn / 2 * k1)
            k3 = rate(m + dn / 2, y[-1] + dn / 2 * k2)
            k4 = rate(m + dn, y[-1] + dn * k3)
            y.append(y[-1] + dn / 6 * (k1 + 2 * k2 + 2 * k3 + k4))
        ln = np.clip(np.log(a), -9.0, 0.0)
        return np.exp(CubicSpline(n[::-1], np.array(y)[::-1])(ln)) * np.where(np.log(a) < -9.0, (a / math.exp(-9.0)) ** -2.0, 1.0)


def highest(sky, make, base, top=0.95, first=0.02, rise=4.0, low=0.0):
    """best share of nought or more, the share at which chi squared stands 4 above that, and the three numbers fitted there"""
    b = sky.best(make, (first,), low=[low], high=[top])
    bare = sky.best(make, (low,), fixed=True)
    if bare["chi2"] < b["chi2"]:
        b = bare
    lo, hi = b["dials"][0], max(2 * b["dials"][0], first)
    p = b["p"]

    def over(d):
        nonlocal p
        r = sky.best(make, (d,), fixed=True, p0=p)
        p = r["p"]
        return r["chi2"] - b["chi2"] - rise
    while over(hi) < 0:
        lo, hi = hi, min(1.6 * hi, top)
        if hi >= top:
            return b, top, p
    for _ in range(14):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if over(m) < 0 else (lo, m)
    return b, (lo + hi) / 2, p
