"""Rows at rest, voxel by voxel: Q1750 to Q1752, Q1765 to Q1767 and the row parts of Q1768 and Q1769. Writes out/rest_NAME.json.
Needs out/swaps_4_6_8.json (eg_swaps.py) and out/line.json (eg_line.py) for three of its sets.

A wave of one fixed rate mu on a row at rest obeys, voxel by voxel,

    b_up (F[j+1] - F[j]) - b_dn (F[j] - F[j-1]) + mu^2 F[j] / a[j] = 0,

a[j] the rate of voxel j and b the strength of the bond between two. It is marched outward from the inner end and split far
out into the wave that comes in and the one that goes back. Whole vacuum near an edge has a = y at a voxel and b = y at the
middle of a bond. A bond may lose energy; b is then a complex number.
Usage: python eg_rest.py [NAME ...]     (mirror sandwich alone keeping dropping heat pace slab dead; all of it takes about a minute)
"""
import cmath
import sys

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import hankel1

from eg_common import LIMIT, RING, load, math, save, smooth

FAR = 6000                                                            # voxels, where the wave is split


def split(F0, F1, y, mu):
    """Shares of F at two neighbors y and y+1 that run in and out, both with unit flow. Local lattice waves (section 9ED)."""
    k = lambda x: 2 * math.asin(mu / (2 * x))
    turn = quad(k, y, y + 1, epsabs=1e-15, epsrel=1e-14)[0]
    size = lambda x: 1 / math.sqrt(mu * math.cos(k(x) / 2))
    h0, h1 = size(y), size(y + 1) * cmath.exp(1j * turn)              # outward
    M = np.array([[h0, np.conj(h0)], [h1, np.conj(h1)]])
    out, inn = np.linalg.solve(M, np.array([F0, F1]))
    return inn, out


def march(a, b, F0, F1, mu):
    """From the first two voxels outward. b[j] is the bond between voxel j and j+1."""
    f0, f1, m2 = complex(F0), complex(F1), mu * mu
    a, b = a.tolist(), b.tolist()
    for j in range(1, len(a) - 1):
        f0, f1 = f1, f1 + (b[j - 1] * (f1 - f0) - m2 * f1 / a[j]) / b[j]
    return f0, f1


def back(a, b, y_last, mu, start=None):
    """The share of the power that comes back. Without `start` nothing is tied to the innermost voxel."""
    if start is None:
        start = (1.0, 1.0 - mu * mu / (a[0] * b[0]))
    f0, f1 = march(a, b, *start, mu)
    inn, out = split(f0, f1, y_last - 1, mu)
    return abs(out / inn) ** 2


def places(first, mu, far=FAR):
    """Voxels from `first` out, and the middles of the bonds above them."""
    y = np.arange(first, max(far, 60 * mu))
    return y, y + 0.5


# ---------------------------------------------------------------- Q1750: nothing behind

def mirror():
    rows = []
    for mu in (0.3, RING, 3.0, 30.0):
        for yb in (40.5,):
            for kind in ("cut", "alike", "alone", "blob"):
                for w in ((0,) if kind in ("cut", "blob") else (2, 8, 32)):
                    y, m = places(0.5, mu)
                    ramp = lambda x: smooth((x - yb) / w + 0.5) if w else np.where(x >= yb, 1.0, 0.0)
                    a = y * (ramp(y) if kind == "alike" else 1.0)
                    b = m * ramp(m)
                    first = int(np.argmax((a > 1e-12) & (b > 1e-12)))
                    a, b = a[first:], b[first:]
                    start = None
                    if kind == "blob":                                # tied to one stuff whose value is nought
                        start = (0.0, 1.0)
                    r = back(a, b, y[-1], mu, start)
                    rows.append(dict(mu=mu, kind=kind, w=w, back=r, off=abs(r - 1)))
    return rows


# ---------------------------------------------------------------- Q1751: solid vacuum behind

def sandwich_one(mu, yb, a_melt, b_melt):
    """Whole vacuum from yb out; the melt's voxels and bonds, inner end first; an endless even row behind at the pace of yb."""
    k = 2 * math.asin(mu / (2 * yb))
    y, m = places(yb, mu)
    a = np.concatenate([[yb, yb], a_melt, y])
    b = np.concatenate([[yb], b_melt, m])
    return back(a, b, y[-1], mu, (1.0, cmath.exp(-1j * k)))


def sandwich():
    rows = []
    mu = RING
    for yb in (100.0, 1000.0):
        for n in (1, 2, 4, 8, 16, 32):
            for shape in ("sudden", "smooth"):
                for ratio in (30.0, 100.0):                          # the slowest voxel's rate over the wave's
                    low = ratio * mu / yb
                    if low >= 1:
                        continue
                    x = (np.arange(n) + 0.5) / n
                    dip = np.ones(n) if shape == "sudden" else np.sin(math.pi * x) ** 2
                    p = low ** dip                                    # pace, over that of yb
                    ends = np.concatenate([[1.0], p, [1.0]])
                    mid = np.sqrt(ends[1:] * ends[:-1])
                    r = sandwich_one(mu, yb, yb * p, yb * mid)
                    rows.append(dict(what="alike", yb=yb, n=n, shape=shape, over_wave=ratio, back=r))
            for keep in (0.5, 0.1, 0.02, 0.005, 0.001):
                r = sandwich_one(mu, yb, np.full(n, yb), np.concatenate([[yb], np.full(n, yb * keep)]))
                X = mu * n * (1 / keep - 1) / (2 * yb)
                rows.append(dict(what="alone", yb=yb, n=n, keep=keep, back=r, formula=X * X / (1 + X * X)))
    for v in (30.0, 100.0):                                          # a melt that itself runs slower than the wave
        for n in (4, 32):
            low = 0.3 * mu / 100
            r = sandwich_one(mu, 100.0, np.full(n, 100 * low), 100 * np.concatenate([[math.sqrt(low)], np.full(n - 1, low), [math.sqrt(low)]]))
            rows.append(dict(what="alike, slower than the wave", yb=100.0, n=n, over_wave=0.3, back=r))
    return rows


# ---------------------------------------------------------------- Q1752: bonds alone, evenly over the halvings

def endless(p, mu):
    """Bonds that fall as y^(1+2p) below a place while voxels keep y: what comes back, with no end to the fade."""
    if abs(p) < 1e-12:
        return 0.0
    z = -1j * hankel1(0, mu / p) / hankel1(1, mu / p)                # the fade's own ohms over 377, by its two Hankel functions
    return abs((1 - z) / (1 + z)) ** 2


def endless_check(p, mu):
    """The same from the equation itself: Z' = i mu (e^(-2 p x) - Z^2) in x = ln(depth), from far in."""
    # with T = b dF/dy and V = -i mu F, u = T/V obeys a first-order equation in x = ln y; far in the wave runs inward only
    X = min(12.0 / p, 60.0)

    def f(x, u):                                                     # x runs from -X to 0, b/y = e^(2 p x)
        z = u[0] + 1j * u[1]
        d = 1j * mu * (z * z * math.exp(-2 * p * x) - 1)
        return [d.real, d.imag]
    with np.errstate(over="ignore", invalid="ignore"):                # trial steps far in may run over; they are thrown away
        s = solve_ivp(f, (-X, 0), [math.exp(-p * X), 0.0], rtol=1e-10, atol=1e-13, method="DOP853")
    z = s.y[0, -1] + 1j * s.y[1, -1]
    return abs((1 - z) / (1 + z)) ** 2


def alone():
    rows = [dict(p=p, loss_per_halving=1 - 2 ** (-2 * p), hankel=endless(p, RING), check=endless_check(p, RING)) for p in (0.05, 0.1, 0.15, 0.2, 0.3)]
    p = brentq(lambda q: endless(q, RING) - LIMIT, 0.01, 1.0)
    rows.append(dict(p=p, loss_per_halving=1 - 2 ** (-2 * p), at_the_limit=True, by_head=4 * RING * math.sqrt(LIMIT)))
    e = ((1 - math.sqrt(LIMIT)) / (1 + math.sqrt(LIMIT))) ** 2
    rows.append(dict(sudden_loss=1 - e))
    return rows


# ---------------------------------------------------------------- Q1765 to Q1767: melts that swap, at rest

def keeping():
    """Lines handed on: a loss that goes with the wave's own shortness, b (1 - i eta g mu / y), down to the last voxel, at g swaps
    a voxel and beat. eta is what the nets gave, in good order and after one swap for every second voxel."""
    nets = [r for r in load("swaps_4_6_8.json") if r["m"] == 8]
    rows = []
    for net in nets:
        for swaps in (1.0, 0.1, 0.01):
            for first in (0.5, 1.0):
                y, m = places(first, RING)
                e = net["eta"] * swaps
                r = back(y.astype(complex), m * (1 - 1j * e * RING / m), y[-1], RING)
                rows.append(dict(rough=net["swaps_before"] > 0, eta=net["eta"], swaps_a_beat=swaps, first=first, back=r, long_waves=math.exp(-2 * e * RING**2 / first)))
    return rows


def ramped(w, yc, mu=RING):
    """Lines dropped: b / (1 + i g y / mu), where the swap rate over the wave's own, g y / mu, is (yc / y)^(1/w). The row is
    marched out to 3 yc or 3,000 voxels, and from there on, where a voxel is far shorter than the wave, the same equation is
    solved in ln y until the swaps no longer count."""
    first = max(1.0, round(yc * 1e8 ** -w))                            # deeper in there are no bonds left
    y, m = places(first, mu, far=max(3000, 3 * yc))
    f0, f1 = march(y.astype(complex), m / (1 + 1j * (yc / m) ** (1 / w)), 1.0, 1.0 - mu * mu * (1 + 1j * (yc / m[0]) ** (1 / w)) / (y[0] * m[0]), mu)
    at = y[-1] - 0.5
    T = at / (1 + 1j * (yc / at) ** (1 / w)) * (f1 - f0)              # the flow through the last bond
    z = -mu * mu * (f0 + f1) / 2 / T                                  # T'/T in ln y
    g = lambda x: 1j * (yc * math.exp(-x)) ** (1 / w)

    def f(x, u):
        c = u[0] + 1j * u[1]
        d = -c * c - mu * mu * (1 + g(x))
        return [d.real, d.imag]
    end = math.log(yc) + w * math.log(1e9)
    if end > math.log(at):
        s = solve_ivp(f, (math.log(at), end), [z.real, z.imag], rtol=1e-10, atol=1e-12, method="DOP853")
        z = s.y[0, -1] + 1j * s.y[1, -1]
    return abs((-1j * mu - z) / (z - 1j * mu)) ** 2


def dropping():
    rows = [dict(w=w, yc=yc, back=ramped(w, yc), formula=math.exp(-2 * math.pi * RING * w)) for w in (0.1, 0.25, 0.5, 1.0, 1.42, 2.0) for yc in (100, 1000)]
    rows.append(dict(needed=-math.log(LIMIT) / (2 * math.pi * RING)))
    return rows


def hot(y1, mu=RING):
    """A skin whose heat per voxel is t/y beats, with a hump of 1: swaps exp(-y/t) a beat. t is set so that swaps are as fast
    as the wave at y1. The equation in x = ln y, T'' + mu^2 (1 + i g y/mu) T = 0, from deep in the melt outward."""
    t = brentq(lambda s: math.exp(-y1 / s) * y1 / mu - 1, y1 / 200, y1 / 1.5 if y1 > 6 else y1)
    n2 = lambda x: 1 + 1j * math.exp(x - math.exp(x) / t) / mu
    x1 = math.log(y1)
    lo, hi = math.log(t), x1 + 2.5                                    # from the place where swaps are most ahead of the wave

    def f(x, u):
        z = u[0] + 1j * u[1]                                          # z = T'/T
        d = -z * z - mu * mu * n2(x)
        return [d.real, d.imag]
    z0 = -1j * mu * cmath.sqrt(n2(lo))                                # running inward and dying
    s = solve_ivp(f, (lo, hi), [z0.real, z0.imag], rtol=1e-9, atol=1e-9, method="LSODA")
    z = s.y[0, -1] + 1j * s.y[1, -1]
    r = (-1j * mu - z) / (z - 1j * mu)
    w = 1 / (math.log(y1 / mu) - 1)
    return dict(y1=y1, heat_times_y=t, back=abs(r) ** 2, w=w, formula=math.exp(-2 * math.pi * mu * w))


def heat():
    return [hot(y1) for y1 in (1e2, 1e3, 1e4, 1e6, 1e9, 1e13)]


# ---------------------------------------------------------------- Q1768 and Q1769 on the row

def pace():
    """A layer of voxels, 1,000 to 2,000 voxels out, each at a pace of its own, a factor e up or down."""
    rng = np.random.default_rng(1)
    rows = []
    for how in ("walls and seams together", "bonds alone"):
        got = []
        for _ in range(200):
            y, m = places(0.5, RING)
            layer = (y > 1000) & (y < 2000)
            p = np.where(layer, np.exp(rng.standard_normal(len(y))), 1.0)
            q = np.append(2 / (1 / p[1:] + 1 / p[:-1]), 1.0)          # a bond lies half in each of two voxels, one after the other
            a, b = y * (p if how[0] == "w" else 1.0), m * q
            # behind the layer waves are taken up, so that only the layer's own return is seen
            mark = int(np.argmax(y > 990))
            k = 2 * math.asin(RING / (2 * y[mark]))
            f1 = cmath.exp(-1j * k) * (1 + 0j)
            got.append(back(a[mark:], b[mark:], y[-1], RING, (1.0, f1)))
        rows.append(dict(how=how, mean=float(np.mean(got)), worst=float(np.max(got))))
    return rows


def slab():
    """The same layer as one even stuff with the speed and the ohms that the net gave, between whole vacuum on both sides."""
    net = load("line.json")["paces"]["mean"]
    v, z = net["speed_over_middle_pace"], net["ohms"] / 376.730313668
    rows = []
    for last in (1100, 2000, 1000 * math.e, 5500):
        y, m = places(0.5, RING)
        mark = int(np.argmax(y > 990))
        a = np.where((y > 1000) & (y < last), v / z, 1.0) * y
        b = np.where((m > 1000) & (m < last), v * z, 1.0) * m
        k = 2 * math.asin(RING / (2 * y[mark]))
        rows.append(dict(first=1000, last=last, back=back(a[mark:], b[mark:], y[-1], RING, (1.0, cmath.exp(-1j * k)))))
    rows.append(dict(sudden_edge=((1 - z) / (1 + z)) ** 2))
    return rows


def dead_layer(rest, n, yb, mu=RING):
    """n voxels in which light has a rest rate of `rest` beats, whole vacuum outside, an endless even row behind."""
    k = 2 * math.asin(mu / (2 * yb))
    y, m = places(yb, mu)
    a = np.concatenate([[yb, yb], np.full(n, yb), y]).tolist()
    b = np.concatenate([[yb], np.full(n + 1, yb), m]).tolist()
    tied = np.concatenate([[0, 0], np.full(n, rest**2 * yb), np.zeros(len(y))]).tolist()   # each voxel is held back by a spring of its own
    f0, f1 = 1.0 + 0j, cmath.exp(-1j * k)
    for j in range(1, len(a) - 1):
        f0, f1 = f1, f1 + (b[j - 1] * (f1 - f0) - (mu * mu / a[j] - tied[j]) * f1) / b[j]
    inn, out = split(f0, f1, y[-1] - 1, mu)
    return abs(out / inn) ** 2


def dead():
    """Rest rates that the test note named, and those that light's line has where it goes dead."""
    at = load("line.json")["at"]
    found = [round(at[k]["ring_beats"], 3) for k in ("0.699", "0.674")]
    return [dict(rest=rest, n=n, yb=yb, back=dead_layer(rest, n, yb)) for yb in (10.0, 100.0) for rest in found + [0.3, 0.5, 1.0, 1.5] for n in (1, 2, 3, 6)]


SETS = dict(mirror=mirror, sandwich=sandwich, alone=alone, keeping=keeping, dropping=dropping, heat=heat, pace=pace, slab=slab, dead=dead)

if __name__ == "__main__":
    for name in sys.argv[1:] or SETS:
        rows = SETS[name]()
        save(f"rest_{name}.json", rows)
        print("==", name)
        for r in rows:
            print("  ", {a: (float("%.4g" % b) if isinstance(b, float) else b) for a, b in r.items()}, flush=True)
