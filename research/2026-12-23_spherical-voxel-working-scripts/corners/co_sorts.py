"""Which unit of turning can a light line's end carry at all? (question 157t, Q2800 to Q2807)

Usage: co_sorts.py ties                      a tied pair of two units read from its other end, and an end that goes the same way twice (Q2800)
       co_sorts.py speeds                    how fast long waves of ends that exclude run, unit by unit, with a directed pull (Q2801)
       co_sorts.py least                     the least weight at rest of ends that share and have a directed pull only, if the vacuum is to hold (Q2802)
       co_sorts.py kelvin                    the same on Kelvin's foam without end, and how long the wave is that gives way first (Q2803, Q2806)
       co_sorts.py even                      what the even wave of ends that exclude costs at the least with a plain pull (Q2804)
       co_sorts.py price                     a price a thousandth of a pair too low: whole ends that share, half ones that exclude (Q2805)
       co_sorts.py wire                      do the steps push a slow wave to one side? By the triangle, and by the triangle over the length (Q2807)
       co_sorts.py check                     this script's matrices against the older ones, and the least weight against the levels themselves
       co_sorts.py steps                     the least weight on Kelvin's foam with weaker and stronger steps (after the lines)
       co_sorts.py hand                      a foam with a hand: plain and directed pulls at once, a quarter of a cycle apart (after the lines)
       co_sorts.py energy                    what the pulls give and the price takes in each case, a corner of Kelvin's foam, one kind (after the lines)
       co_sorts.py table                     all lines, put together from the outputs
Foams, pull, step, room, price: as in co_uneven.py. A pair on an even foam of Kelvin's kind is one. Free ends.
An end has 2 S + 1 states. Plain pull: the pair is tied to nought. Directed pull: S.n / S on the tied pair, n along the seam.
A = price less steps, D = pulls. Ends that exclude: levels of [[A, D], [D+, -A]]. Ends that share: the vacuum holds if [[A, D], [D+, A]] has nothing below nought.
"""
import itertools
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import scipy.sparse as sp
from scipy.optimize import minimize
from scipy.sparse.linalg import eigsh

from co_uneven import LONG, STEP, foam, matrix, skewed
from co_common import load, save

UNITS = (.5, 1., 1.5)
KINDS = [(kind, voxels, seed) for voxels in (24, 96) for kind in ("evened", "fell") for seed in (1, 2)]
PAIR_J, ELECTRON_J, W_J = 1769., 8.187e-14, 80.3692e9 * 1.602176634e-19       # a pair at a voxel distance of 3.5e-29 m (section 9CW), an electron and a W at rest


def spin(S):
    """The three parts of a unit S, in units of one, and the matrix of the tied pair."""
    m = np.arange(S, -S - 1, -1)
    up = np.diag(np.sqrt(S * (S + 1) - m[1:] * (m[1:] + 1)), 1)
    tied = np.fliplr(np.diag((-1.) ** np.round(S - m))) / np.sqrt(len(m))
    return np.array([(up + up.T) / 2, (up - up.T) / 2j, np.diag(m)]), tied


def ways(net, length):
    n = np.array(net.way, float)
    return n / np.linalg.norm(n, axis=1)[:, None] * np.asarray(length)[:, None]


def link(net, value, back, phase, block):
    """A matrix with value * block on each seam from b to a, and back * block from a to b."""
    a, b = np.array(net.seams).T
    up = sp.csr_matrix((value * phase, (a, b)), shape=(net.n, net.n))
    down = sp.csr_matrix((back * np.conj(phase), (b, a)), shape=(net.n, net.n))
    return sp.kron(up + down, block, format="csr")


def parts(net, strong, length, S, k=(0, 0, 0)):
    """Price less steps, and the directed pulls."""
    step, pair, price = strong
    d, one = ways(net, length), np.eye(round(2 * S) + 1)
    phase, n = np.exp(1j * d @ np.asarray(k, float)), d / np.linalg.norm(d, axis=1)[:, None]
    A = sp.kron(sp.diags(price), one, format="csr") - link(net, step, step, phase, one)
    D = sum(link(net, pair * n[:, x], -pair * n[:, x], phase, s) for x, s in enumerate(spin(S)[0] / S))
    return A, D


def rooms(net, strong):
    """The even wave, from the step's own prices: A times it is nought."""
    A = parts(net, strong, np.ones(len(net.seams)), .5)[0].toarray()[::2, ::2].real
    w, v = np.linalg.eigh(A)
    assert abs(w[0]) < 1e-9 < 1e-3 < w[1] or net.n > 900, w[:2]
    return np.abs(v[:, 0])


def lowest(h, want=1):
    if h.shape[0] < 700:
        return np.linalg.eigvalsh(h.toarray())[:want]
    return np.sort(eigsh(h, want, which="SA", v0=np.ones(h.shape[0]) + .1 * np.sin(np.arange(h.shape[0])), tol=1e-10, maxiter=20000)[0])


def least(net, strong, length, S, k=(0, 0, 0)):
    """How far the price has to lie above the steps so that nothing lies below nought."""
    A, D = parts(net, strong, length, S, k)
    return -min(lowest(A + 1j * sign * D)[0] for sign in (1, -1))


def text(kind):
    return "_".join(map(str, kind))


# ---------------------------------------------------------------- the lines

def ties():
    out = []
    for S in (.5, 1., 1.5, 2.):
        s, tied = spin(S)
        d = len(tied)
        total = [np.kron(x, np.eye(d)) + np.kron(np.eye(d), x) for x in s]
        assert max(abs(t @ tied.ravel()).max() for t in total) < 1e-12        # it has no turning of its own
        other = float(np.real(np.sum(tied.conj() * tied.T)))
        # an end goes from v to w over a dark seam and leaves [v, w]; over a lit one it does what undoes the step from w to v, which leaves [w, v]
        light = np.kron(tied.reshape(-1, 1), np.eye(d))                       # seam's state (v's end, w's end) and the end's own
        back = np.kron(tied.T.reshape(-1, 1), np.eye(d))
        twice = back.conj().T @ light
        assert abs(twice - twice[0, 0] * np.eye(d)).max() < 1e-12
        out.append(dict(S=S, other_end=round(other, 12), twice=round(float(twice[0, 0].real), 12)))
        print(out[-1])
    save("sorts_ties.json", out)


def each(work, jobs):
    with ProcessPoolExecutor(4) as pool:
        out = list(pool.map(work, jobs))
    for x in out:
        print(x)
    return out


def speed(job):
    kind, S = job
    net, strong, length = foam(*kind, "length")
    many, k, off, fastest = 2 * (round(2 * S) + 1), 1e-3 / kind[1] ** (1 / 3), 0, []
    want = np.sort(np.repeat(np.abs(np.arange(-S, S + 1)) / S, 2))
    for u in ((1, 0, 0), (1 / np.sqrt(3),) * 3, (.36, .48, .8)):
        A, D = parts(net, strong, length, S, k * np.array(u))
        H = sp.bmat([[A, D], [D.conj().T, -A]], format="csc")
        w = np.sort(np.abs(eigsh(H, many, sigma=1e-9, which="LM", v0=np.ones(H.shape[0]), tol=1e-12)[0]))
        off = max(off, float(abs(w / w[-1] - want).max()))
        fastest.append(float(w[-1] / k))
    return dict(foam=text(kind), S=S, off=off, fastest=fastest)


def speeds():
    save("sorts_speeds.json", each(speed, list(itertools.product(KINDS, UNITS))))


def lightest(job):
    kind, tie = job
    net, strong, length = foam(*kind, tie)
    return dict(foam=text(kind), tie=tie, least={str(S): least(net, strong, length, S) for S in UNITS})


def least_all():
    save("sorts_least.json", each(lightest, list(itertools.product(KINDS, ("area", "length")))))


def cell(length):
    """Kelvin's foam without end: the steps between two equal waves."""
    size = 2 ** (1 / 3)
    return 2 * np.pi * np.linalg.inv(size / 2 * np.array([(-1, 1, 1), (1, -1, 1), (1, 1, -1)])).T


def deepest(net, strong, length, S, many=12):
    """How far the price has to lie above the steps on Kelvin's foam without end, and the wave that gives way first."""
    def level(k):
        A, D = (x.toarray() for x in parts(net, strong, length, S, k))
        return min(np.linalg.eigvalsh(A + 1j * x * D)[0] for x in (1, -1))
    turned = cell(length)
    start = sorted((np.array(u) @ turned / many for u in itertools.product(range(many), repeat=3)), key=level)[:4]
    best = min((minimize(level, k, method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-12, maxiter=4000)) for k in start), key=lambda r: r.fun)
    near = min((best.x + np.array(g) @ turned for g in itertools.product(range(-3, 4), repeat=3)), key=np.linalg.norm)
    return float(-best.fun), near.tolist()


def kelvin():
    net, strong, length = skewed(0, "area")
    out = dict(seam=LONG, least={}, wave_in_seams={}, k={})
    for S in UNITS:
        out["least"][str(S)], out["k"][str(S)] = deepest(net, strong, length, S)
        out["wave_in_seams"][str(S)] = float(2 * np.pi / np.linalg.norm(out["k"][str(S)]) / LONG)
        print(S, out["least"][str(S)], out["wave_in_seams"][str(S)], out["k"][str(S)], flush=True)
    save("sorts_kelvin.json", out)


def stronger(job):
    times, S = job
    net, (step, pair, price), length = skewed(0, "area")
    least_, k = deepest(net, (times * step, pair, times * price), length, S, 8)
    return dict(step=times * STEP, S=S, least=least_, least_times_step=least_ * times * STEP, wave_in_seams=float(2 * np.pi / np.linalg.norm(k) / LONG))


def steps():
    save("sorts_steps.json", each(stronger, list(itertools.product((1 / 3, 1, 3, 9, 27), UNITS))))


def hand(plain=(.1, .3)):
    """Ends that exclude, half a unit: the plain part leads or lags the directed one by a quarter of a cycle."""
    net, (step, pair, price), length = skewed(0, "area")
    out = []
    for p in plain:
        def level(x, k):
            A, D = parts(net, (step, pair, price), length, .5, k)
            phase = np.exp(1j * ways(net, length) @ k)
            A, D = A.toarray() + x * np.eye(12), 1j * D.toarray() + p * link(net, pair, pair, phase, np.eye(2)).toarray()
            return abs(np.linalg.eigvalsh(np.block([[A, D], [D.conj().T, -A]]))).min()
        def lowest_along(u, x, near):
            best = minimize(lambda y: level(x, y[0] * u), [near], method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-13))
            return float(best.fun), float(best.x[0])
        us = np.array([(1, 0, 0), (1 / np.sqrt(3),) * 3, (.36, .48, .8)], float)
        # price and wave at which the first way's lowest level is nought, then the other two ways at this price
        x, near = min(itertools.product(np.linspace(-1, 0, 41), np.linspace(0, 2.4, 49)), key=lambda y: level(y[0], y[1] * us[0]))
        x, near = (float(y) for y in minimize(lambda y: level(y[0], y[1] * us[0]), [x, near], method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-13)).x)
        found = [lowest_along(u, x, near) for u in us]
        out.append(dict(plain=p, price_off=x, at_rest=float(level(x, np.zeros(3))), lowest=[f[0] for f in found], wave_in_seams=[float(2 * np.pi / f[1] / LONG) for f in found]))
        print(out[-1], flush=True)
    save("sorts_hand.json", out)


def energy(many=10):
    """Flicker of one corner and kind of Kelvin's foam without end, in pairs: what the price takes, what the pulls give, and the rest."""
    net, (step, pair, price), length = skewed(0, "area")
    out, turned = [], cell(length)
    waves = [(np.array(u) + .5) @ turned / many for u in itertools.product(range(many), repeat=3)]
    sum_pull = 2 * pair.sum() / net.n
    cases = [("half, excludes, directed", .5, True, True, 0.)] + [("no unit, shares, plain", 0, False, False, sum_pull)]
    cases += [(f"{S:g}, shares, directed", S, False, True, deepest(net, (step, pair, price), length, S)[0]) for S in UNITS]
    cases += [("half, excludes, plain", .5, True, False, 0.)]
    for name, S, excludes, directed, more in cases:
        d = round(2 * S) + 1

        def rest(times):
            total = 0
            for k in waves:
                phase = np.exp(1j * ways(net, length) @ k)
                A = (sp.kron(sp.diags(price + more), np.eye(d)) - link(net, step, step, phase, np.eye(d))).toarray() * times
                D = (parts(net, (step, pair, price), length, S, k)[1] if directed else link(net, pair, pair, phase, np.eye(d))).toarray()
                if excludes:
                    total += np.trace(A).real - abs(np.linalg.eigvalsh(np.block([[A, D], [D.conj().T, -A]]))).sum() / 2
                else:
                    w = np.linalg.eigvals(np.block([[A, D], [-D.conj().T, -A]]))
                    assert abs(w.imag).max() < 1e-5, abs(w.imag).max()
                    total += abs(w.real).sum() / 2 - np.trace(A).real
            return total / len(waves) / net.n
        now, h = rest(1.), 1e-3
        cost = (rest(1 + h) - now) / h
        out.append(dict(case=name, price=float(price[0] + more), net=float(now), price_takes=float(cost), pulls_give=float(cost - now)))
        print(out[-1], flush=True)
    save("sorts_energy.json", out)


def even():
    net, (step, pair, price), length = skewed(0, "area")
    out = {"kelvin": float(2 * pair.sum() / net.n)}
    for kind in KINDS:
        net, strong, length = foam(*kind, "area")
        a, b = np.array(net.seams).T
        v = rooms(net, strong)
        out[text(kind)] = float(2 * (strong[1] * v[a] * v[b]).sum() / (v ** 2).sum())
    print(out)
    save("sorts_even.json", out)


def price(off=1e-3):
    out = []
    for kind in KINDS:
        for tie in ("area", "length"):
            net, (step, pair, own), length = foam(*kind, tie)
            a, b = np.array(net.seams).T
            v, one, unit = rooms(net, (step, pair, own)), np.ones(len(step)), np.eye(1)
            give = own.copy()                                                 # what the pulls give back on top of the steps
            np.add.at(give, a, pair * v[b] / v[a])
            np.add.at(give, b, pair * v[a] / v[b])
            A, D = sp.diags(give) - link(net, step, step, one, unit), link(net, pair, pair, one, unit)
            low, high = lowest(A - D, 2), lowest(A + D)[0]
            H = [sp.bmat([[P, Q], [Q.conj().T, -P]], format="csc") for P, Q in [parts(net, (step, pair, own - off), length, .5)]][0]
            w = np.sort(np.abs(eigsh(H, 6, sigma=1e-9, which="LM", v0=np.ones(H.shape[0]), tol=1e-12)[0]))
            out.append(dict(foam=text(kind), tie=tie, whole=float(low[0]), whole_next=float(low[1]), whole_other=float(high), whole_too_low=float(low[0] - off),
                            half_too_low=[float(x) for x in w]))
            print(out[-1], flush=True)
    save("sorts_price.json", out)


def wire():
    out = []
    for kind in KINDS:
        net, _, length = foam(*kind, "area")
        d = ways(net, length)
        a, b = np.array(net.seams).T
        pair = foam(*kind, "area")[1][1]
        v = rooms(net, foam(*kind, "area")[1])
        area = pair * v[a] * v[b]                                             # up to one factor for all
        row = dict(foam=text(kind))
        for tie, w in (("area", area), ("length", area / length)):
            sum_, all_ = np.zeros((net.n, 3)), np.zeros(net.n)
            for i, sign in ((a, 1), (b, -1)):
                np.add.at(sum_, i, sign * w[:, None] * d)
                np.add.at(all_, i, w * length)
            row[tie] = np.quantile(np.linalg.norm(sum_, axis=1) / all_, (.1, .5, 1)).tolist()
        out.append(row)
        print(row, flush=True)
    save("sorts_wire.json", out)


def check():
    net, strong, length = foam("fell", 24, 1, "area")
    A, D = parts(net, strong, length, .5)
    H = sp.bmat([[A, D], [D.conj().T, -A]]).toarray()
    old = matrix(net, np.ones(len(strong[0])), *strong)
    same = float(abs(np.sort(abs(np.linalg.eigvalsh(H))) - np.sort(abs(np.linalg.eigvalsh(old)))).max())
    print("levels of ends that exclude, here and in co_uneven.py, off by", same)
    out = dict(older=same, holds=[])
    for S in UNITS:
        A, D = (x.toarray() for x in parts(net, strong, length, S))
        x, one = least(net, strong, length, S), np.eye(len(A))
        for off in (-.01, .01):                                              # the levels of ends that share, from their own equation of motion
            P = A + (x + off) * one
            w = np.linalg.eigvals(np.block([[P, D], [-D.conj().T, -P]]))
            out["holds"].append(dict(S=S, off=off, not_real=float(abs(w.imag).max()), lowest=float(abs(w).min())))
            print(out["holds"][-1])
    save("sorts_check.json", out)


def table():
    few = lambda x: " to ".join(f"{y:.3f}" for y in (min(x), max(x)))
    lines = ["Q2800  " + "; ".join(f"S={x['S']:g}: {x['other_end']:+.0f}, twice {x['twice']:+.0f}" for x in load("sorts_ties.json")),
             f"Q2801  speeds off by {max(x['off'] for x in load('sorts_speeds.json')):.1e} at the most; the fastest at {few([y for x in load('sorts_speeds.json') for y in x['fastest']])} pairs a seam's length"]
    rows, k = load("sorts_least.json"), load("sorts_kelvin.json")
    for tie in ("area", "length"):
        lines.append(f"Q2802  least weight, tie by {tie}: " + "; ".join(f"S={S:g}: {few([r['least'][str(S)] for r in rows if r['tie'] == tie])} pairs" for S in UNITS))
    lines.append("Q2803  Kelvin: " + "; ".join(f"S={S:g}: {k['least'][str(S)]:.3f} pairs, {k['least'][str(S)] * PAIR_J:.0f} J, {k['least'][str(S)] * PAIR_J / ELECTRON_J:.1e} electrons" for S in UNITS))
    e = load("sorts_even.json")
    lines.append(f"Q2804  even wave, plain pull, ends that exclude: Kelvin {e['kelvin']:.6f}, without order {few([v for n, v in e.items() if n != 'kelvin'])} pairs")
    p = load("sorts_price.json")
    lines.append(f"Q2805  whole ends that share: even wave at {max(abs(x['whole']) for x in p):.1e} at the most, next {few([x['whole_next'] for x in p])}, a thousandth too low: {few([x['whole_too_low'] for x in p])}; "
                 f"half ones that exclude, a thousandth too low: {few([x for r in p for x in r['half_too_low'][:4]])}, next {few([x for r in p for x in r['half_too_low'][4:]])}")
    lines.append("Q2806  the wave that gives way first, in seams: " + "; ".join(f"S={S:g}: {k['wave_in_seams'][str(S)]:.2f}" for S in UNITS))
    w = load("sorts_wire.json")
    lines.append(f"Q2807  steps' push over their sum: by the triangle, nine corners of ten above {min(x['area'][0] for x in w):.3f}, middle {few([x['area'][1] for x in w])}; over the length at the most {max(x['length'][2] for x in w):.1e}")
    c = load("sorts_check.json")
    lines.append(f"check  older script off by {c['older']:.1e}; a hundredth of a pair too low: levels not real by " + few([x['not_real'] for x in c['holds'] if x['off'] < 0])
                 + ", a hundredth above: " + f"{max(x['not_real'] for x in c['holds'] if x['off'] > 0):.1e}")
    lines.append(f"by head  an electron's weight in pairs {ELECTRON_J / PAIR_J:.2e}; the price of an end as light that shares has to fit to {(ELECTRON_J / PAIR_J) ** 2 / 2 / e['kelvin']:.1e} pairs; "
                 f"the W's {W_J:.3e} J are {W_J / PAIR_J:.1e} pairs, its price {(W_J / PAIR_J) ** 2 / 2 / e['kelvin']:.1e}; "
                 f"an error of one electron's weight in it gives {(2 * e['kelvin'] * ELECTRON_J / PAIR_J) ** .5:.1e} pairs")
    s = load("sorts_steps.json")
    lines.append("after  least weight times step over pull squared: " + "; ".join(f"step {t:g}: {few([x['least_times_step'] for x in s if x['step'] == t])}" for t in sorted({x["step"] for x in s}))
                 + f"; as light as an electron with a step of {2 / 3 / (ELECTRON_J / PAIR_J):.1e} pulls")
    for x in load("sorts_hand.json"):
        lines.append(f"after  a law with a hand, plain part {x['plain']:g}: at rest {x['at_rest']:.3f} pairs; lowest along three ways {', '.join(f'{y:.4f}' for y in x['lowest'])} pairs, "
                     f"at waves of {few(x['wave_in_seams'])} seams")
    for x in load("sorts_energy.json"):
        lines.append(f"after  {x['case']}, price {x['price']:.3f}: the price takes {x['price_takes']:.3f}, the pulls give {x['pulls_give']:.3f}, net {x['net']:+.3f} pairs a corner and kind"
                     f" = {x['price_takes'] * PAIR_J:.0f}, {x['pulls_give'] * PAIR_J:.0f}, {x['net'] * PAIR_J:.0f} J")
    print("\n".join(lines))
    from co_common import OUT
    (OUT / "table_sorts.txt").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    dict(ties=ties, speeds=speeds, least=least_all, kelvin=kelvin, even=even, price=price, wire=wire, check=check, table=table, steps=steps, hand=hand, energy=energy)[sys.argv[1]]()
