"""One contact of a foam, exactly, and foams as nets of coils and capacitors.

Used by the other ho_ scripts. Units: the mean spacing d of the bubbles, and one beat, hbar c / d.

one(ec, k)          levels and states of  ec n^2 + k (1 - cos theta), n whole
foam(pts, side)     the foam round the points: contacts, rings, corners, with gaps, areas, seams
changes(...)        every change of neighbors while the points move on straight lines
modes(net, ...)     light's waves on the foam, one number for each contact
"""
import itertools
import json
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import eigh_tridiagonal

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "flowing_net"))
import fn_common as fn          # noqa: E402  (nets with no order, from section 9EE)

G = 4 * np.pi / 137.036         # light's strength: e^2 / (eps0 hbar c)
TRI = np.sqrt(3) / 4            # area of a triangle with equal sides of 1


def plain(x):
    return x.tolist() if isinstance(x, (np.ndarray, np.generic)) else float(x)


def save(name, data):
    (HERE / name).write_text(json.dumps(data, indent=1, default=plain) + "\n")


# ---------------------------------------------------------------- one contact with all else still

def one(ec, k, extra=10, levels=None):
    """All (or the lowest) levels and states over n = -N..N of ec n^2 + k (1 - cos theta)."""
    n2 = 0.5 * np.sqrt(max(k, 1e-300) / (2 * ec))
    N = int(7 * np.sqrt(n2)) + extra
    n = np.arange(-N, N + 1)
    sel = dict(select="i", select_range=(0, levels - 1)) if levels else {}
    e, v = eigh_tridiagonal(ec * n * n + k, np.full(2 * N, -k / 2), **sel)
    v = v * np.where(v[N] < 0, -1, 1)            # the state's part without a line counts plus
    return n, e, v


def lowest(ec, k):
    n, e, v = one(ec, k, levels=1)
    return e[0]


# ---------------------------------------------------------------- foams

def foam(pts, side):
    """The foam round the points, with a name for each contact, ring and corner that does not
    change while the points move: the bubbles that meet there and how their images lie."""
    net = fn.blocks(pts, side)
    t, s = net["t"], np.rint((net["x"] - pts[net["t"]]) / side).astype(int)
    net["shift"] = s
    net["corners"] = [name(t[i], s[i]) for i in range(len(t))]
    first = np.unique(net["e_of_t"].ravel(), return_index=True)[1]
    net["contacts"] = [name(t[i // 6][list(net["epairs"][i % 6])], s[i // 6][list(net["epairs"][i % 6])])
                       for i in first]
    first = np.unique(net["f_of_t"].ravel(), return_index=True)[1]
    net["rings"] = [name(t[i // 4][list(net["ftrip"][i % 4])], s[i // 4][list(net["ftrip"][i % 4])])
                    for i in first]
    return net


def name(tags, shifts):
    order = np.lexsort((shifts[:, 2], shifts[:, 1], shifts[:, 0], tags))
    tags, shifts = tags[order], shifts[order]
    return tuple((int(a), *map(int, b - shifts[0])) for a, b in zip(tags, shifts))


def place(nm, pts, side):
    """Where the bubbles of a name are."""
    return np.array([pts[i] + side * np.array(s) for i, *s in nm])


def center(p):
    """The point as far from each of four places."""
    a = p[1:] - p[0]
    return p[0] + np.linalg.solve(a, 0.5 * (a * a).sum(1))


def tri_area(p):
    return 0.5 * np.linalg.norm(np.cross(p[1] - p[0], p[2] - p[0]))


def join(names):
    """The bubbles of several corners as one list, all in the images of the first corner."""
    out = [dict()]
    base = {b[0]: np.array(b[1:]) for b in names[0]}
    todo = list(names[1:])
    while todo:
        for nm in todo:
            common = [b for b in nm if b[0] in base]
            if common:
                off = base[common[0][0]] - np.array(common[0][1:])
                for b in nm:
                    base.setdefault(b[0], np.array(b[1:]) + off)
                todo.remove(nm)
                break
        else:
            return None
    return tuple((i, *map(int, s)) for i, s in sorted(base.items()))


def sort_changes(gone, come):
    """Sort corners that went and that came into single changes. Returns a list of
    (five bubbles, the two at the ends, the three round, +1 opened or -1 shut), or None if some
    of them can not be told apart (then the step has to be cut in two)."""
    items = [(c, -1) for c in gone] + [(c, 1) for c in come]
    groups = []
    for c, w in items:
        tags = {b[0] for b in c}
        hit = [g for g in groups if len(g[0] & tags) >= 3]
        new = [set(tags), [(c, w)]]
        for g in hit:
            new[0] |= g[0]
            new[1] += g[1]
            groups.remove(g)
        groups.append(new)
    out = []
    for tags, lst in groups:
        if len(tags) != 5 or len(lst) != 5:
            return None
        plus = [c for c, w in lst if w == 1]
        minus = [c for c, w in lst if w == -1]
        if (len(minus), len(plus)) == (2, 3):
            two, w = minus, 1
        elif (len(minus), len(plus)) == (3, 2):
            two, w = plus, -1
        else:
            return None
        round3 = {b[0] for b in two[0]} & {b[0] for b in two[1]}
        ends = tags - round3
        five = join(two)
        if five is None or len(round3) != 3 or len(ends) != 2:
            return None
        out.append((five, tuple(sorted(ends)), tuple(sorted(round3)), w))
    return out


def changes(pts, to, side, steps, deepest=2 ** -12):
    """Every change of neighbors while the points go from pts to `to` on straight lines."""
    found = []

    def corners(x):
        return set(foam(pts + x * (to - pts), side)["corners"])

    def look(x0, c0, x1, c1):
        gone, come = c0 - c1, c1 - c0
        if not gone and not come:
            return
        got = sort_changes(gone, come)
        if got is not None:
            found.extend((x0, x1, *g) for g in got)
            return
        if x1 - x0 < deepest / steps:
            found.append((x0, x1, None, None, None, 0))
            return
        m = 0.5 * (x0 + x1)
        cm = corners(m)
        look(x0, c0, m, cm)
        look(m, cm, x1, c1)

    xs = np.linspace(0, 1, steps + 1)
    last = corners(xs[0])
    for x0, x1 in zip(xs[:-1], xs[1:]):
        now = corners(x1)
        look(x0, last, x1, now)
        last = now
    return found


# ---------------------------------------------------------------- light on a foam

def contact_ring(net, g=G):
    """What a line on each contact and a phase in each ring costs, in beats."""
    ec = 0.5 * g * net["len"] / net["dual_area"]
    k = net["dual_len"] / net["area"] / g
    return ec, k


def modes(net, ec=None, k=None, g=G):
    """Light's waves: rates w and their shapes u over the contacts, those at nought left out."""
    if ec is None:
        ec, k = contact_ring(net, g)
    a = np.sqrt(2 * ec)
    C = net["ring"].toarray()                      # contacts x rings
    D = (a[:, None] * C) * np.sqrt(np.maximum(k, 0))[None, :]
    w2, u = np.linalg.eigh(D @ D.T)
    still = net["n"] - 1                           # one for each bubble but one: no charge
    return np.sqrt(np.maximum(w2[still:], 0)), u[:, still:], ec, k


def moments(pts, to, side, steps, want, seed=0):
    """Some single changes of the way from pts to `to`: (all places at that moment, with images,
    the two ends and the three round), each at its exact moment."""
    from scipy.optimize import brentq
    out = []
    for x0, x1, five, ends, rnd, w in changes(pts, to, side, steps):
        if w == 0:
            continue
        p0, p1 = place(five, pts, side), place(five, to, side)
        idx = {b[0]: i for i, b in enumerate(five)}
        e, r = [idx[b] for b in ends], [idx[b] for b in rnd]

        def off(x):
            q = p0 + x * (p1 - p0)
            c = center(q[[e[0]] + r])
            return np.sum((q[e[1]] - c) ** 2) - np.sum((q[e[0]] - c) ** 2)

        x = brentq(off, x0, x1, xtol=1e-14)
        shift = {b[0]: np.array(b[1:]) for b in five}
        out.append(dict(pts=pts + x * (to - pts), ends=ends, round=rnd, shift=shift))
    pick = np.random.default_rng(seed).permutation(len(out))[:want]
    return [out[i] for i in pick]


def nearer(ev, side, tau):
    """The places with the two end bubbles moved nearer to each other by tau in all; tau > 0 opens
    the wall between them, tau < 0 is the shut side."""
    p = ev["pts"].copy()
    a, b = ev["ends"]
    d = (p[b] + side * ev["shift"][b]) - (p[a] + side * ev["shift"][a])
    d = d / np.linalg.norm(d)
    p[a] += 0.5 * tau * d
    p[b] -= 0.5 * tau * d
    return p
