"""After the independent check of question 157t (its points H2, H4, H5, H6, H8 and H10), tried again with sums of my own.

Usage: co_sorts_check.py moving               ends that share and make their pairs along the seam, Kelvin's foam without end: what the cheapest one costs, at rest or moving, for each weight at rest (H5)
       co_sorts_check.py one                  one price for all corners of a foam without order: how light an electron's sort of end can get, and what a spread end of the sharing sort weighs (H6)
       co_sorts_check.py three                one and a half units that exclude, on Kelvin's foam: a pull with a cubic part and a price by which all four states run at one speed, every way (H4 d)
       co_sorts_check.py nought               a plain pull and no price at all: the cheapest wave of ends that exclude (H8)
       co_sorts_check.py squares              ends without a unit that exclude, Kelvin's foam, no price, a minus round each square and a plus round each hexagon: where are they light, and how fast (H4 e)
       co_sorts_check.py ledger               the electron's sort at no weight: what the price alone takes, what the steps and the pulls give (H10)
       co_sorts_check.py table                all of it in words, with the digits (H2)
Unit, foams, pulls and steps as in co_sorts.py: a pair, 1,769 J at a voxel distance of 3.5e-29 m.
"""
import itertools
import sys

import numpy as np
import scipy.sparse as sp
from scipy.optimize import minimize, minimize_scalar
from scipy.sparse.linalg import eigsh

from co_common import OUT, load, save
from co_sorts import ELECTRON_J, KINDS, PAIR_J, UNITS, W_J, cell, deepest, each, foam, link, parts, spin, text, ways
from co_uneven import LONG, STEP, skewed

WAYS = np.array([(1, 0, 0), (0, .6, .8), (1 / np.sqrt(3),) * 3, (.36, .48, .8), (np.sqrt(.5), np.sqrt(.5), 0)], float)


def share_level(A, D, x):
    """The cheapest end that shares, with its price raised by x: the levels of a crowd whose pulls work against the price."""
    n, P = len(A), A + x * np.eye(len(A))
    L = np.linalg.cholesky(np.block([[P, D], [D.conj().T, P]]))
    return np.abs(np.linalg.eigvalsh(L.conj().T @ np.diag(np.r_[np.ones(n), -np.ones(n)]) @ L)).min()


def cheapest(job):
    S, over = job
    net, strong, length = skewed(0, "area")
    turned, x = cell(length), deepest(net, strong, length, S)[0] + over

    def level(k):
        A, D = (m.toarray() for m in parts(net, strong, length, S, k))
        try:
            return share_level(A, D, x)
        except np.linalg.LinAlgError:                                 # the vacuum has given way
            return 9.
    waves = [np.array(u) @ turned / 10 for u in itertools.product(range(10), repeat=3)]
    best = min((minimize(level, k, method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-9, maxiter=800)) for k in sorted(waves, key=level)[:2]), key=lambda r: r.fun)
    near = min((np.linalg.norm(best.x + np.array(g) @ turned) for g in itertools.product(range(-3, 4), repeat=3)))
    top = max(np.sqrt(max(level(1e-2 * u) ** 2 - x ** 2, 0)) / 1e-2 for u in WAYS)                                   # speed by the electron's law, E^2 = x^2 + (v k)^2, of the cheapest state
    return dict(S=S, rest=x, cheapest=float(best.fun), wave_in_seams=float(2 * np.pi / near / LONG) if near > 1e-3 else None, speed=float(top / (4 / 3 * LONG)))


def moving():
    save("sorts_check_moving.json", each(cheapest, [(S, o) for S in UNITS for o in (.001, .1, .3, .6, .9, 1.2, 1.8, 2.7, 3.5)]))


def spread(v):
    """On how many corners a state sits."""
    p = (abs(v.reshape(2, -1, 2)) ** 2).sum((0, 2))
    return float(1 / (p ** 2).sum())


def one_price(job):
    kind, tie = job
    net, (step, pair, own), length = foam(*kind, tie)
    T, P = (link(net, x, x, np.ones(len(x)), np.eye(1)) for x in (step, pair))
    D = parts(net, (step, pair, own), length, .5)[1]

    def near(x, want=6):
        """The levels next to nought at this one price for all corners, and their states."""
        A = sp.kron(x * sp.identity(net.n) - T, np.eye(2))
        H = sp.bmat([[A, D], [D.conj().T, -A]], format="csc")
        w, v = eigsh(H, want, sigma=1e-9, which="LM", v0=np.random.default_rng(157).normal(size=H.shape[0]), tol=1e-10)
        order = np.argsort(abs(w))
        return abs(w[order]), v[:, order]
    grid = np.linspace(.8, 1.1, 31) * own.mean()
    low = [near(x)[0][0] for x in grid]
    x = grid[int(np.argmin(low))]
    got = minimize_scalar(lambda y: near(y)[0][0], bounds=(x - .02 * x, x + .02 * x), method="bounded", options=dict(xatol=1e-6))
    w, v = near(got.x)
    # the other sort: the lowest price at which the vacuum holds, and there the cheapest end and one that is spread evenly
    T, P = T.toarray().real, P.toarray().real
    e, u = np.linalg.eigh(T + P)
    top = float(e[-1])
    even = np.full(net.n, net.n ** -.5)
    t, p = even @ T @ even, even @ P @ even
    return dict(foam=text(kind), tie=tie, corners=net.n, mean_price=float(own.mean()), price=float(got.x), lowest=float(got.fun), next=float(w[4]), corners_of_lowest=spread(v[:, 0]),
                lowest_anywhere=[float(min(low)), float(max(low))], share_price=top, share_corners=float(1 / (u[:, -1] ** 4).sum()), share_spread=float(np.sqrt((top - t) ** 2 - p ** 2)))


def one():
    save("sorts_check_one.json", each(one_price, list(itertools.product(KINDS, ("area", "length")))))


def three():
    """The pull is S.n + b (S.n)^3 along each seam. b and the price are looked for until the four slowest and fastest long waves run alike."""
    net, (step, pair, price), length = skewed(0, "area")
    s = spin(1.5)[0]
    d = ways(net, length)
    n = d / np.linalg.norm(d, axis=1)[:, None]
    pulls = [np.tensordot(x, s, 1) for x in n]

    def level(b, off, k):
        phase = np.exp(1j * d @ k)
        A = (sp.kron(sp.diags(price + off), np.eye(4)) - link(net, step, step, phase, np.eye(4))).toarray()
        D = np.zeros((4 * net.n,) * 2, complex)
        for (i, j), g, m, p in zip(net.seams, phase, pulls, pair):
            m = p * (m + b * m @ m @ m)
            D[4 * i:4 * i + 4, 4 * j:4 * j + 4] += g * m
            D[4 * j:4 * j + 4, 4 * i:4 * i + 4] -= np.conj(g) * m
        return np.sort(abs(np.linalg.eigvalsh(np.block([[A, D], [D.conj().T, -A]]))))[:8]

    def rest(b):                                                                   # the price at which it is light at rest
        got = min((minimize_scalar(lambda o: level(b, o, np.zeros(3))[0], bounds=(lo, lo + .1), method="bounded", options=dict(xatol=1e-10)) for lo in np.arange(-.8, .4, .1)), key=lambda r: r.fun)
        return float(got.x), float(got.fun)

    def apart(b):
        off = rest(b)[0]
        v = np.array([level(b, off, 1e-3 * u) for u in WAYS]) / 1e-3
        return float(v.max() / v.min() - 1), off, v
    best = min((minimize_scalar(lambda b: apart(b)[0], bounds=(lo, lo + .05), method="bounded", options=dict(xatol=1e-6)) for lo in np.arange(-.6, -.3, .05)), key=lambda r: r.fun)
    off, v = apart(best.x)[1:]
    plain = apart(0.)
    out = dict(cubic=float(best.x), price_off=off, speeds=[float(v.min()), float(v.max())], apart=float(best.fun), at_rest=rest(best.x)[1], without=dict(price_off=plain[1], speeds=[float(plain[2].min()), float(plain[2].max())]))
    print(out)
    save("sorts_check_three.json", out)


def nought():
    net, (step, pair, price), length = skewed(0, "area")
    turned, out = cell(length), []

    def level(k):
        phase = np.exp(1j * ways(net, length) @ np.asarray(k))
        a = link(net, np.ones(len(step)), np.ones(len(step)), phase, np.eye(1)).toarray()
        return float(np.sqrt(STEP ** 2 + 1) * abs(np.linalg.eigvalsh(a)).min())    # price nought: A = -steps, D = pulls, both the same net's matrix times a number
    waves = [np.array(u) @ turned / 24 for u in itertools.product(range(24), repeat=3)]
    low = np.array([level(k) for k in waves])
    out = dict(waves=len(waves), at_nought=int((low < 1e-9).sum()), share=float((low < 1e-9).mean()), even_wave=level(np.zeros(3)))
    print(out)
    save("sorts_check_nought.json", out)


def squares():
    """Steps and pulls both run along the same signed seams, so a level is the root of step^2 + pull^2 times one of the signed net's own."""
    net, _, length = skewed(0, "area")
    s = next(np.array(x, float) for x in net.choices() if net.wall_signs(np.array(x), 1) == "---++++")
    turned = cell(length)

    def levels(k, signs=s):
        phase = np.exp(1j * ways(net, length) @ np.asarray(k))
        return np.sqrt(STEP ** 2 + 1) * np.sort(abs(np.linalg.eigvalsh(link(net, signs, signs, phase, np.eye(1)).toarray())))
    waves = [np.array(u) @ turned / 12 for u in itertools.product(range(12), repeat=3)]
    light = []
    for k in sorted(waves, key=lambda k: levels(k)[0])[:80]:
        got = minimize(lambda q: levels(q)[0], k, method="Nelder-Mead", options=dict(xatol=1e-11, fatol=1e-13, maxiter=5000))
        share = np.linalg.solve(turned.T, got.x) % 1
        if got.fun < 1e-7 and all(abs((share - np.array(x["wave"]) + .5) % 1 - .5).max() > 1e-4 for x in light):
            many = int((levels(got.x) < 1e-6).sum())
            v = np.array([levels(got.x + 1e-4 * u)[:many] for u in WAYS]) / 1e-4
            light.append(dict(wave=share.tolist(), levels=many, next=float(levels(got.x)[many]), speeds=[float(v.min() / (4 / 3 * LONG)), float(v.max() / (4 / 3 * LONG))]))
    plain = np.ones(len(s))
    out = dict(light=light, copies=2 * sum(x["levels"] for x in light) / 4, without_signs=float(np.mean([levels(k, plain)[0] < 1e-9 for k in waves])))
    print(out)
    save("sorts_check_squares.json", out)


def ledger(many=12):
    """How many ends there are, and what they do, in the lowest state at the price that makes them light."""
    net, (step, pair, price), length = skewed(0, "area")
    turned, took = cell(length), np.zeros(3)
    for u in itertools.product(range(many), repeat=3):
        k = (np.array(u) + .5) @ turned / many
        T = link(net, step, step, np.exp(1j * ways(net, length) @ k), np.eye(2)).toarray()
        A, D = (m.toarray() for m in parts(net, (step, pair, price), length, .5, k))
        w, v = np.linalg.eigh(np.block([[A, D], [D.conj().T, -A]]))
        up, down = np.split(v[:, w < 0], 2)                                       # electrons, and positrons read as holes
        there, holes = up @ up.conj().T, np.eye(len(A)) - down @ down.conj().T
        P = A + T
        took += [np.trace(P @ (there + holes)).real, np.trace(T @ (there + holes)).real, -2 * np.trace(D @ down @ up.conj().T).real]
    took = took / many ** 3 / net.n
    out = dict(price=float(took[0]), steps=float(took[1]), pulls=float(took[2]), net=float(took[1] + took[2] - took[0]))
    print(out)
    save("sorts_check_ledger.json", out)


def table():
    few = lambda x: " to ".join(f"{y:.3f}" for y in (min(x), max(x)))
    e, lines = ELECTRON_J / PAIR_J, []
    fine = 3.5e-29 / 1e-31                                                            # a pair is so many times as much at a voxel distance of 1e-31 m
    digits = lambda x: -np.log10(x)
    lines.append(f"H2  steps 1 in 100 stronger at the same price: {4 * STEP / 100:.3f} pairs, {4 * STEP / 100 * PAIR_J:.0f} J, {4 * STEP / 100 / e:.1e} electrons. Digits that have to fit at 3.5e-29 and 1e-31 m: the electron's price "
                 f"{digits(e):.1f} and {digits(e / fine):.1f}, the W's {digits((W_J / PAIR_J) ** 2 / 8):.1f} and {digits((W_J / PAIR_J / fine) ** 2 / 8):.1f}, a sharing end as light as the electron {digits(e ** 2 / 8):.1f} and {digits((e / fine) ** 2 / 8):.1f}")
    for S in UNITS:
        lines.append(f"H5  {S:g} units: " + "; ".join(f"at rest {r['rest']:.3f}, cheapest {r['cheapest']:.3f}" + (f" at a wave of {r['wave_in_seams']:.1f} seams" if r["wave_in_seams"] and r["cheapest"] < r["rest"] - 1e-6 else " at rest")
                     for r in load("sorts_check_moving.json") if r["S"] == S))
    for r in load("sorts_check_one.json"):
        lines.append(f"H6  {r['foam']}, step by {r['tie']}: lowest {r['lowest']:.4f} on {r['corners_of_lowest']:.0f} of {r['corners']} corners, next {r['next']:.3f}, price {r['price']:.3f} (mean of the fitted ones {r['mean_price']:.3f}); "
                     f"over all prices tried {r['lowest_anywhere'][0]:.3f} to {r['lowest_anywhere'][1]:.3f}; sharing: price {r['share_price']:.2f}, cheapest on {r['share_corners']:.1f} corners, a spread one weighs {r['share_spread']:.1f}")
    x = load("sorts_check_three.json")
    lines.append(f"H4d one and a half units on Kelvin's foam, pull S.n {x['cubic']:+.4f} (S.n)^3, price {x['price_off']:+.4f}: speeds {x['speeds'][0]:.4f} to {x['speeds'][1]:.4f}; without the cubic part {x['without']['speeds'][0]:.4f} to {x['without']['speeds'][1]:.4f}")
    x = load("sorts_check_nought.json")
    lines.append(f"H8  no price, plain pull, Kelvin's foam: {x['at_nought']} of {x['waves']} waves cost nothing, the even one {x['even_wave']:.2f} pairs")
    x = load("sorts_check_squares.json")
    lines.append(f"H4e no unit, excludes, no price, Kelvin's foam, a minus round each square and a plus round each hexagon: light at {len(x['light'])} waves with {', '.join(str(y['levels']) for y in x['light'])} levels, {x['copies']:g} electrons' worth, "
                 f"speeds {min(y['speeds'][0] for y in x['light']):.4f} to {max(y['speeds'][1] for y in x['light']):.4f} of a directed pull's; without the signs {100 * x['without_signs']:.0f} in 100 waves cost nothing")
    x = load("sorts_check_ledger.json")
    lines.append(f"H10 the electron's sort at no weight, a corner of Kelvin's foam: the price takes {x['price']:.3f} pairs, {PAIR_J * x['price']:.0f} J, the steps give {x['steps']:.3f}, {PAIR_J * x['steps']:.0f} J, "
                 f"the pulls {x['pulls']:.3f}, {PAIR_J * x['pulls']:.0f} J, net {x['net']:.3f}, {PAIR_J * x['net']:.0f} J")
    print("\n".join(lines))
    (OUT / "table_sorts_check.txt").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    dict(moving=moving, one=one, three=three, nought=nought, squares=squares, ledger=ledger, table=table)[sys.argv[1]]()
