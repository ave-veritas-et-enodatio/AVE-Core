"""Grant's flip rule beside the braid rules and the rules for crossing lines that are in print, and where a (2,3) sits in it (question 157n). By hand, checked here.

Usage: co_braid.py            all of it, a few seconds
A half unit's turn is a quaternion of length one, or a matrix of two rows. A click: an end crosses a corner's port, and the half unit there turns by a third of a turn
about that seam. Unit: a turn of 360 degrees counts minus for half a unit.
"""
import itertools

import numpy as np

from co_common import save
from co_flip import Row
from co_settle import FOUR, SIGMA, Net

ONE = np.array([1., 0, 0, 0])


def times(*many):
    out = ONE
    for p in many:
        a, b, u, v = out[0], p[0], out[1:], p[1:]
        out = np.r_[a * b - u @ v, a * v + b * u + np.cross(u, v)]
    return out


def back(p):
    return p * np.array([1, -1, -1, -1])


def click(axis, angle=120.):
    a = np.radians(angle) / 2
    return np.r_[np.cos(a), np.sin(a) * np.asarray(axis) / np.linalg.norm(axis)]


def off(p, q):
    return float(np.abs(p - q).max())


def ports_angle(angle):
    """The angle between two ports at which clicks by this angle obey the braid rule: cos = (cot^2(half the click) - 1)/2. None if there is none."""
    c = (1 / np.tan(np.radians(angle) / 2) ** 2 - 1) / 2
    return float(np.degrees(np.arccos(c))) if abs(c) <= 1 else None


def known(r):
    """The braid rule in print with a loop worth d = 2 cos(180/r degrees), three strands (Jones; Temperley and Lieb): s = A + e/A, ee = de, -A^2 - 1/A^2 = d. Returns d, by
    how much a crossing turns, the angle between the axes of two neighbors, and how far sts is from tst."""
    d = 2 * np.cos(np.pi / r)
    A = np.exp(.5j * np.arccos(-d / 2))
    w = np.array([1 / d, np.sqrt(1 - 1 / d ** 2)])      # e = d times what lies along this one
    s, t = [A * np.eye(2) + d / A * np.outer(x, x) for x in (np.array([1., 0]), w)]
    e = np.linalg.eigvals(s)
    return d, abs(np.degrees(np.angle(e[0] / e[1]))), float(np.degrees(np.arccos(2 / d ** 2 - 1))), np.abs(s @ t @ s - t @ s @ t).max()


# ---------------------------------------------------------------- two electrons: Levin and Wen's rule for ends that hop

def swap(rule):
    """A corner with three of its seams, two electrons at the far ends 1 and 3. Three hops, 1 in, on to 2, 3 in; and the same three the other way round.
    What the one order counts beside the other, for the four ways the two spins can stand: a minus times trading the spins if ends exclude."""
    net = Net(4, [(0, 1), (0, 2), (0, 3)], FOUR[:3], [])
    row = Row(net, np.ones(3), np.zeros(3), np.ones(4), more=2, rule=rule)
    lit = lambda corners: sum(1 << 4 * 4 + c - 1 for c in corners if c)
    place = lambda x, s, y, r: int(np.searchsorted(row.states, 1 << 4 * x + s | 1 << 4 * y + r | lit((x, y))))
    start = [place(1, s, 3, r) for s, r in itertools.product((0, 1), repeat=2)]
    end = [place(0, s, 2, r) for s, r in itertools.product((0, 1), repeat=2)]
    hop = row.over
    one, two = [(hop[c] @ hop[1] @ hop[a]).toarray()[np.ix_(end, start)] for a, c in ((0, 2), (2, 0))]
    return np.linalg.inv(two) @ one


# ---------------------------------------------------------------- lines that carry half units: Penrose's rule

def lines():
    """A line's bend is i times the tied pair, a crossing trades the two and counts a minus. Then a crossing is minus (side by side) minus (bend over bend)."""
    e = 1j * np.array([[0, 1], [-1, 0]])
    bends = np.einsum("ab,cd->abcd", e, e).reshape(4, 4)
    side, trade = np.eye(4), np.eye(4).reshape(2, 2, 2, 2).transpose(0, 1, 3, 2).reshape(4, 4)
    X, loop = -trade, complex((e * e).sum()).real
    closed = lambda m: float(np.trace(m).real)          # two strands closed to rings: each ring counts minus the plain sum over up and down, so two of them count plus
    three = lambda k: np.kron(X, np.eye(2)) if k == 0 else np.kron(np.eye(2), X)
    return dict(loop=loop, rule=off(X, -side - bends), twice=off(X @ X, side), braid=off(three(0) @ three(1) @ three(0), three(1) @ three(0) @ three(1)),
                ring_with_a_curl=closed(X), linked_rings=closed(X @ X), trefoil=closed(X @ X @ X), figure_of_ten=closed(np.linalg.matrix_power(X, 10)))


# ---------------------------------------------------------------- what clicks leave alone, and the trefoil

def proof(u, v):
    """Klein's three forms of a half unit's state (u up, v down) that no click changes. Nought where it points along: one of the three axes at 90 degrees;
    a seam, to or fro; a way halfway between two of the three axes."""
    return u * v * (u ** 4 - v ** 4), u ** 8 + 14 * u ** 4 * v ** 4 + v ** 8, u ** 12 - 33 * u ** 8 * v ** 4 - 33 * u ** 4 * v ** 8 + v ** 12


def matrix(p):
    return p[0] * np.eye(2) + 1j * np.tensordot(p[1:], SIGMA, 1)


def rounds(z):
    """How often a closed run of a number that is never nought goes round."""
    return float(np.angle(np.roll(z, -1) / z).sum() / (2 * np.pi))


def nought():
    """Where the three numbers are nought: which way a half unit points there, in the frame of the three axes at 90 degrees."""
    out = []
    for c in ([1, 0, 0, 0, -1, 0], [1, 0, 0, 0, 14, 0, 0, 0, 1], [1, 0, 0, 0, -33, 0, 0, 0, -33, 0, 0, 0, 1]):
        z = np.roots(c)                                 # u over v
        way = np.c_[2 * z.real, -2 * z.imag, np.abs(z) ** 2 - 1] / (1 + np.abs(z) ** 2)[:, None]
        out.append(np.r_[way, [[0, 0, 1.]]] if len(c) == 6 else way)
    return out


def through(tilt, turn=.3, many=4000):
    """An end goes in by one port and out by another: the half unit at the corner turns by half a turn about one of the three axes. It points tilt degrees off that axis.
    How often do the two click-proof numbers go round meanwhile?"""
    a = np.arange(many) / many * np.pi / 2
    u, v = np.cos(np.radians(tilt) / 2) * np.exp(1j * a), np.sin(np.radians(tilt) / 2) * np.exp(-1j * a + 1j * turn)
    _, w, x = proof(u, v)
    return rounds(w), rounds(x)


def clicked(seam, way, axis, end, many=2000):
    """One click alone, turned steadily, by a half unit that points along one of the three axes, to or fro: rounds of the two dials, and how small the two numbers get."""
    state = np.linalg.eigh(SIGMA[axis])[1][:, end]
    _, w, x = np.array([proof(*(matrix(click(seam, 120 * way * s)) @ state)) for s in np.arange(many) / many]).T
    return rounds(w), rounds(x), np.abs(w).min(), np.abs(x).min()


def knot(w, x, seed=1):
    """|Alexander's polynomial at minus one| of the closed run (w, x), drawn on a sphere in four dimensions and seen from a side: 1 for a plain ring, 3 for a trefoil."""
    p = np.c_[w.real, w.imag, x.real, x.imag]
    p /= np.linalg.norm(p, axis=1)[:, None]
    p = p @ np.linalg.qr(np.random.default_rng(seed).normal(size=(4, 4)))[0]
    r = p[:, :3] / (1 - p[:, 3:])                       # from the four-dimensional sphere to space
    n, d = len(r), np.roll(r, -1, 0) - r
    cross = []
    for i in range(n):
        j = np.arange(i + 2, n if i else n - 1)
        den = d[i, 0] * d[j, 1] - d[i, 1] * d[j, 0]
        q = r[j] - r[i]
        s, t = (q[:, 0] * d[j, 1] - q[:, 1] * d[j, 0]) / den, (q[:, 0] * d[i, 1] - q[:, 1] * d[i, 0]) / den
        for k in np.flatnonzero((s > 0) & (s < 1) & (t > 0) & (t < 1)):
            over = r[i, 2] + s[k] * d[i, 2] > r[j[k], 2] + t[k] * d[j[k], 2]
            a, b = i + s[k], j[k] + t[k]
            cross.append((a, b) if over else (b, a))    # (where the run goes over, where it goes under)
    under = sorted(b for _, b in cross)
    arc = lambda at: int(np.searchsorted(under, at)) % len(under)
    m = np.zeros((len(cross),) * 2)
    for row, (a, b) in enumerate(cross):
        k = under.index(b)
        m[row, arc(a)] += 2
        m[row, k] -= 1
        m[row, (k + 1) % len(under)] -= 1
    return len(cross), abs(np.linalg.det(m[:-1, :-1])) if len(cross) > 1 else 1.


if __name__ == "__main__":
    out = {}
    for rule in ("---", "+++", "+-+"):
        r = swap(rule)
        out["swap " + rule] = np.round(sorted(np.linalg.eigvals(r).real), 9).tolist()
        print(f"two electrons trade places at a corner, rule ({rule}): one order over the other has the eigenvalues {out['swap ' + rule]}, imaginary parts under {np.abs(np.linalg.eigvals(r).imag).max():.0e}")
    print("   -1, -1, -1, 1 is a minus times trading the two spins, Levin and Wen's rule for ends that exclude; -1, 1, 1, 1 is trading them and no minus")
    a = [click(n) for n in FOUR]
    seams = [float(np.degrees(np.arccos(x @ y))) for x, y in itertools.combinations(FOUR, 2)]
    print(f"four ports, {min(seams):.4f} to {max(seams):.4f} degrees apart, a third of a turn each")
    three = max(off(times(x, back(y), z), -times(z, back(y), x)) for x, y, z in itertools.permutations(a, 3))
    print(f"   in by i, out by j, in by k is minus the same the other way round, for all 24 orders: off by {three:.0e}")
    print(f"   aba = bab for all 12 pairs: off by {max(off(times(x, y, x), times(y, x, y)) for x, y in itertools.permutations(a, 2)):.0e}")
    print(f"   aaa = -1: off by {max(off(times(x, x, x), -ONE) for x in a):.0e}; (aba)(aba) = -1 = (ab)(ab)(ab): off by {max(max(off(times(x, y, x, x, y, x), -ONE), off(times(x, y, x, y, x, y), -ONE)) for x, y in itertools.permutations(a, 2)):.0e}")
    table = [[next(m for m in range(4) if off(times(x, y, back(x)), a[m]) < 1e-9) for y in a] for x in a]
    print("   port y seen past port x is a port again:", table)
    group, todo = {tuple(np.round(ONE, 6) + 0)}, [ONE]
    while todo:
        p = todo.pop()
        for q in a:
            n = times(p, q)
            if tuple(np.round(n, 6) + 0) not in group:
                group.add(tuple(np.round(n, 6) + 0)), todo.append(n)
    print("   the four clicks make", len(group), "turns in all, a full turn counted as one of them")
    out.update(table=table, group=len(group))
    rng, worst = np.random.default_rng(3), 0.
    for t in rng.uniform(75, 285, 200):
        g = ports_angle(t)
        if g:
            x, y = click((1, 0, 0), t), click((np.cos(np.radians(g)), np.sin(np.radians(g)), 0), t)
            worst = max(worst, off(times(x, y, x), times(y, x, y)))
    print(f"   clicks by any angle obey it if the ports stand arccos((cot^2(half the click) - 1)/2) apart: off by {worst:.0e};", {f"{t:g} degrees": round(ports_angle(t), 2) for t in (72, 90, 120, 144, 180)})
    out["angle"] = {t: ports_angle(t) for t in (72, 90, 120, 144, 180)}
    out["off"] = {t: off(times(click(FOUR[0], t), click(FOUR[1], t), click(FOUR[0], t)), times(click(FOUR[1], t), click(FOUR[0], t), click(FOUR[1], t))) for t in (60, 90, 120, 144, 180, 240)}
    print("   at a foam's corner a click by so many degrees is off the braid rule by", {t: round(v, 3) for t, v in out["off"].items()})
    print("   the rules in print, by what a loop is worth: a crossing turns by, and two axes stand apart by")
    for r, name in ((4, "square root of two"), (5, "the golden ratio"), (6, "square root of three"), (1e9, "two")):
        d, by, apart, wrong = known(r)
        out[f"known {d:.4f}"] = by, apart
        print(f"      {d:.4f} ({name}): {by:.2f} and {apart:.2f} degrees; the braid rule is off by {wrong:.0e}, and at {apart:.2f} degrees my formula has {by:.2f} for the click: {abs(ports_angle(by) - apart) < 1e-3}")
    out["lines"] = lines()
    print("lines that carry half units:", {k: round(v, 12) for k, v in out["lines"].items()})
    # the corner's phase space
    frame = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)      # the four seams, with the three axes at 90 degrees along x, y and z
    s = rng.normal(size=(50, 4))
    s = (s[:, :2] + 1j * s[:, 2:]) / np.linalg.norm(s, axis=1)[:, None]
    here = np.array([proof(*p) for p in s])
    moved = max(np.abs(np.array([proof(*(matrix(click(n)) @ p)) for p in s]) - here).max() for n in frame)
    print(f"three numbers of a corner's half unit that no click changes: off by {moved:.0e}; the third squared is the second cubed less 108 times the first to the fourth: off by {np.abs(here[:, 2] ** 2 - here[:, 1] ** 3 + 108 * here[:, 0] ** 4).max():.0e}")
    kinds = [sorted({tuple(np.round(np.sort(np.abs(w)), 3)) for w in ways}) for ways in nought()]
    print("   each is nought where the half unit points one of so many ways:", [len(w) for w in nought()], "sizes of the three parts of these ways:", kinds)
    out["rounds"] = {t: through(t) for t in (0, 10, 30, 44, 46, 54, 56, 90)}
    print("   in by one port and out by another, the second and the third number go round so often, by how far off the axis the half unit points:", {k: tuple(round(x, 2) + 0 for x in v) for k, v in out["rounds"].items()})
    each = [clicked(n, way, axis, end) for n in frame for way in (1, -1) for axis in range(3) for end in range(2)]
    out["one click"] = sorted({(round(abs(p)), round(abs(q)), p * q > 0) for p, q, _, _ in each})
    print("   that is for a passage in one go. Click by click, with a stop at the corner, each click is a closed run of its own: rounds of the two numbers, the same way round:", out["one click"],
          f"for all {len(each)} clicks; neither number gets smaller than {min(min(p[2:]) for p in each):.2f}. So 2 and 2 for in and out, two plain rings and no trefoil")
    a = np.arange(400) / 400 * np.pi / 2 + .001
    _, w, x = proof(np.exp(1j * a), 0 * a)
    out["knot"] = [knot(w, x, k) for k in range(6)]
    t = np.arange(400) / 400 * 2 * np.pi + .001
    plain = [knot(np.exp(1j * t), np.exp(3j * t), k) for k in range(3)]
    print("   drawn against each other: crossings and Alexander's number, from six sides", [(c, round(d, 6)) for c, d in out["knot"]], "; for a ring that goes round once and three times", [(c, round(d, 6)) for c, d in plain])
    save("braid.json", out)
