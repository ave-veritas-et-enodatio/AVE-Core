"""Voxel and gap as the left-wound and the right-wound form of one stuff. Lines Q901 to Q907, and what was only to be reported.

A strand is a stack of sheets in the voxel and another in the gap. They meet at the boundary. Each voxel has on each sheet a store M and hops of
size one through its four ports, -(TZ - i TX s.e) for a port along e. From sheet to sheet, counted from the middle outward, the wave makes 0.1
times the same hops, a wound step w TZ TX and, where it is said, a plain step t. TZ and TX act on two inside states, s is the spin. The gap's
stack is built in the same way round its own middle, on the gaps' net, with the wound step of the other hand. The contact where the outermost
sheets meet is a plain step j. A place of the boundary in the direction f from a voxel's middle lies in the direction -f from the gap's, so a
plain step reads TZ + i TX s.f between the two middles' waves.

layer    Q901 and Q902: what has to be wound.
cut      Q903: each side by itself, and what a contact does to the two light waves at the cut.
contact  Q904: the weight by the contact's strength.
zone     Q905: other light waves, with a plain contact.
plain    Q906 and Q907: plain steps from sheet to sheet.
again    a second way for the weight: a step rule with 80 digits, no matrix.
spread   reported: the change from left to right spread over a few sheets.
one      reported: a medium with one number for how it is wound, and no layer of its own.
plainest reported: the same medium in motion.
trim     reported: whether one more setting could rescue a stuff that makes plain steps.
dials    reported: how strongly the weight answers each setting.
rules    reported: the mirror between the two sides, and the rule that plain steps break.
fades    reported: the one sentence of section 9DK that rested on a contact with a direction of time.
Levels in hops. Writes <task>.json into out/."""
import itertools, json, math, os, sys, time
from decimal import Decimal, getcontext
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "coat"), os.path.join(HERE, "..", "partner")]
from coat_tests import E4, SG                                # noqa: E402

I2, X, Y, Z = np.eye(2), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)
C, W = .1, .5                                                # steps that also go through a port, and the wound step
OUTER = 2 * math.pi / (4 / 3 ** .5)                          # the zone's edge along a cube's edge, for ports of length one


def stores(L):
    """The stores of one side from the middle outward: three sheets of voxel, an edge of seven, L sheets of layer."""
    return np.r_[[5.4] * 3, 4 + .2 * np.arange(7, 0, -1), [4.] * L]


def hands(M, how):
    """The wound step of each sheet. "all": everywhere. "layer": in the layer and up to one sheet beyond its face. "outside": fading from the
    face, where the store is 4.8, to nought where the layer begins."""
    return {"all": np.full(len(M), W), "layer": np.where(M < 5.01, W, 0), "outside": W * np.clip((M - 4) / .8, 0, 1)}[how]


def side(k, M, w, ports, t=0., tied=None):
    """One side's stack, all 8 numbers a sheet: two voxels, two inside states, two spins. Minus signs in w give the other hand. `tied`, one
    number a sheet, scales the part of a hop that ties the spin to the way it goes."""
    n = len(M)
    tied = np.ones(n) if tied is None else tied

    def net(x):
        A = sum(np.exp(1j * k @ e) * -(np.kron(Z, I2) - 1j * x * np.kron(X, np.tensordot(e, SG, 1))) for e in ports)
        return np.block([[np.zeros((4, 4)), A], [A.conj().T, np.zeros((4, 4))]])
    H = np.zeros((8 * n, 8 * n), complex)
    for l in range(n):
        H[8 * l:8 * l + 8, 8 * l:8 * l + 8] = M[l] * np.kron(I2, np.kron(Z, I2)) + net(tied[l])
    for l in range(n - 1):
        T = C * net((tied[l] + tied[l + 1]) / 2) + (w[l] + w[l + 1]) / 2 * np.kron(I2, np.kron(Z @ X, I2)) + t * np.eye(8)
        H[8 * l:8 * l + 8, 8 * l + 8:8 * l + 16] = T
        H[8 * l + 8:8 * l + 16, 8 * l:8 * l + 8] = T.conj().T
    return H


def strand(k, M, w, j=1., t=0., tied=None, old=False):
    """Voxel's stack and gap's stack, mirror images of each other, joined by the contact j. `old` puts in the contact of ../three/th_strand.py."""
    n = 8 * len(M)
    H = np.zeros((2 * n, 2 * n), complex)
    H[:n, :n], H[n:, n:] = side(k, M, w, E4, t, tied), side(k, M, -w, -E4, t, tied)
    J = np.zeros((8, 8), complex)
    for i, s in ((0, -1), (1, 1)):                           # the first voxel meets gaps on the sides where it has no port, the second likewise
        J[4 * i:4 * i + 4, 4 * i:4 * i + 4] = j / 4 * sum(np.exp(-1j * k @ f) * (np.kron(Z, I2) + 1j * np.kron(Y if old else X, np.tensordot(f, SG, 1))) for f in s * E4)
    H[2 * n - 8:, n - 8:n] = J
    H[n - 8:n, 2 * n - 8:] = J.conj().T
    return H


def rest(M, w, j=1., t=0., c=C):
    """The same at rest, for waves that are in step at all voxels: two numbers a sheet, voxel's middle first and gap's middle last."""
    n = len(M)
    H = np.zeros((4 * n, 4 * n))
    z, zx = Z.real, (Z @ X).real
    for a, h, turn in ((0, 1, lambda l: l), (1, -1, lambda l: 2 * n - 1 - l)):
        for l in range(n):
            p = 2 * turn(l)
            H[p:p + 2, p:p + 2] = (M[l] - 4) * z
            if l < n - 1:
                q, T = 2 * turn(l + 1), -4 * c * z + h * (w[l] + w[l + 1]) / 2 * zx + t * I2
                H[p:p + 2, q:q + 2], H[q:q + 2, p:p + 2] = T, T.T
    p, q = 2 * n - 2, 2 * n
    H[q:q + 2, p:p + 2] = H[p:p + 2, q:q + 2] = j * z
    return H


def low(H, count=6):
    return np.sort(abs(np.linalg.eigvalsh(H)))[:count]


def weight(L, how="all", j=1.):
    M = stores(L)
    return float(low(rest(M, hands(M, how), j), 1)[0])


def solve(d, u, v, b):
    """x from A x = b, for a matrix A with d on the diagonal, u just above it and v just below it. Rows change places where that is safer."""
    m, nil = len(b), Decimal(0)
    rows, b, x = [[d[0], u[0], nil]], list(b), [nil] * (m + 2)
    for i in range(m - 1):
        here, below = rows[i], [v[i], d[i + 1], u[i + 1] if i + 2 < m else nil]
        if abs(below[0]) > abs(here[0]):
            here, below = below, here
            rows[i], b[i], b[i + 1] = here, b[i + 1], b[i]
        f = below[0] / here[0]
        rows.append([below[1] - f * here[1], below[2] - f * here[2], nil])
        b[i + 1] -= f * b[i]
    for i in range(m - 1, -1, -1):
        x[i] = (b[i] - rows[i][1] * x[i + 1] - rows[i][2] * x[i + 2]) / rows[i][0]
    return x[:m]


def exact(L, how="all", j=1.):
    """The weight of `weight`, by the step rule."""
    return ruled(stores(L), hands(stores(L), how), j)


def ruled(M, w, j=1.):
    """The weight by a step rule with 80 digits. At rest and without plain steps the levels are the sizes that a chain with one number a sheet
    gives to a wave: its diagonal is the store less 4, a step toward the gap is -(0.4 + w) and one back -(0.4 - w), on both sides, since the
    gap's sheets are counted from the other end and its hand is the other one. The smallest size is found by running along the chain and back,
    fifteen times over."""
    n, dec = len(M), lambda x: Decimal(repr(round(float(x), 12)))
    d = [dec(x - 4) for x in np.r_[M, M[::-1]]]
    half = [dec((w[a] + w[a + 1]) / 2) for a in range(n - 1)]
    up = [-(Decimal("0.4") + x) for x in half] + [Decimal(repr(float(j)))] + [-(Decimal("0.4") + x) for x in half[::-1]]
    down = [-(Decimal("0.4") - x) for x in half] + [Decimal(repr(float(j)))] + [-(Decimal("0.4") - x) for x in half[::-1]]
    b = [1 + Decimal(i) / 7 for i in range(2 * n)]
    for _ in range(15):
        for a, c in ((up, down), (down, up)):
            b = solve(d, a, c, b)
            size = sum(y * y for y in b).sqrt()
            b = [y / size for y in b]
    return 1 / size


def layer():
    out = {"Q901: weight by sheets of layer a side": {}, "Q902: weight by sheets of layer a side": {}}
    for L in (4, 6, 8, 10):
        a, b = weight(L), weight(L, "layer")
        out["Q901: weight by sheets of layer a side"][str(L)] = {"wound everywhere": a, "only the layer wound": b, "ratio": b / a}
    rows = {L: weight(L, "outside") for L in range(1, 41)}
    out["Q902: weight by sheets of layer a side"] = {"layer not wound": rows, "largest of four neighbors, least of all": min(max(rows[l] for l in range(L, L + 4)) for L in range(1, 38)),
                                                    "largest of the last four": max(rows[l] for l in range(37, 41)), "layer wound up to the meeting": {L: weight(L) for L in range(1, 41)}}
    out["next level, layer not wound"] = {L: float(low(rest(stores(L), hands(stores(L), "outside")), 4)[2]) for L in (4, 8, 16, 24, 32, 40)}
    k0 = np.zeros(3)
    M = stores(5)
    out["check: the full strand at rest against the short one"] = max(float(np.max(np.min(abs(np.linalg.eigvalsh(rest(M, hands(M, how), .7, .13))[:, None] - np.linalg.eigvalsh(strand(k0, M, hands(M, how), .7, .13))[None]), 1))) for how in ("all", "layer", "outside"))
    return out


def light_waves(H, n, count):
    """The `count` lowest waves at rest, sorted by where they sit, with the hand of each pair. H(k) is a function of the wave number."""
    e, V = np.linalg.eigh(H(np.zeros(3)))
    o = np.argsort(abs(e))[:count]
    P = V[:, o]
    place = np.repeat(np.arange(len(P) // 8), 8) + .5
    x, R = np.linalg.eigh(P.conj().T @ (place[:, None] * P))
    P = P @ R
    rows = []
    for a in range(0, count, 2):
        Q = P[:, a:a + 2]
        hand, speed = [], []
        for d in ([1, 0, 0], [1, 1, 1], [1, 2, 3]):
            d = np.array(d) / np.linalg.norm(d)
            h = Q.conj().T @ (H(.01 * d) - H(-.01 * d)) @ Q / .02
            spin = Q.conj().T @ np.kron(np.eye(len(P) // 2), np.tensordot(d, SG, 1)) @ Q
            v = np.linalg.eigvalsh(h)
            speed.append(float((v[1] - v[0]) / 2))
            hand.append(int(np.sign(np.trace(h @ spin).real)))
        rows.append({"sheets from the voxel's or gap's middle": float(x[a:a + 2].mean()), "hand, three directions": hand, "speed": speed})
    return rows


def cut():
    M = stores(8)
    w = hands(M, "all")
    out = {}
    for name, f in (("voxel's side", lambda k: side(k, M, w, E4)), ("gap's side", lambda k: side(k, M, -w, -E4))):
        out[name + ", cut off: lowest levels at rest"] = low(f(np.zeros(3)), 8).tolist()
        out[name + ": light waves"] = light_waves(f, len(M), 4)
    out["cut off: light level by sheets of layer"] = {L: float(low(side(np.zeros(3), stores(L), hands(stores(L), "all"), E4), 1)[0]) for L in (4, 6, 8, 10, 12)}
    out["level of the pair at the meeting by contact"] = {str(j): float(low(rest(M, w, j), 4)[2]) for j in (.001, .003, .01, .03, .1, .2, .3, .5, 1., 2.)}
    out["largest level of the pair, and the contact that gives it"] = max((float(low(rest(M, w, j), 4)[2]), round(float(j), 2)) for j in np.arange(.4, 1.6, .05))
    out["the same with 16 sheets of layer"] = {str(j): float(low(rest(stores(16), hands(stores(16), "all"), j), 4)[2]) for j in (.001, .01, .1, .3, 1.)}
    return out


def contact():
    js = (.05, .1, .2, .5, 1., 2., 5.)
    rule = lambda j: abs(1 / j - j / .09)
    out = {}
    for L in (4, 5, 6, 8, 9):
        e = {j: float(exact(L, "all", j)) for j in js}
        c = e[1.] / rule(1.)
        grid = np.round(np.arange(.15, .6, .005), 4)
        v = [float(exact(L, "all", float(j))) for j in grid]
        dips = [float(grid[i]) for i in range(1, len(v) - 1) if v[i] < v[i - 1] and v[i] < v[i + 1]]
        # the place of the dip, closer
        a, b = dips[0] - .005, dips[0] + .005
        for _ in range(24):
            p, q = a + (b - a) / 3, b - (b - a) / 3
            a, b = (a, q) if exact(L, "all", p) < exact(L, "all", q) else (p, b)
        out["%d sheets a side" % L] = {"weight by contact": e, "over the rule, set at 1 hop": {str(j): e[j] / c / rule(j) for j in js}, "nought at": (a + b) / 2, "times it dips between 0.15 and 0.6": len(dips)}
        s = 1e-3                                             # how touchy: per cent of weight for one per cent of contact
        out["%d sheets a side" % L]["per cent of weight for one per cent of contact"] = {str(j): float((exact(L, "all", j * (1 + s)) / exact(L, "all", j * (1 - s))).ln()) / (2 * s) for j in (.1, .2, .25, .35, .5, 1., 2.)}
    return out


def mesh(m=8, half=False):
    """All wave numbers of an m x m x m net over the zone but the one at rest. With `half`, one of every two opposite ones."""
    B = 2 * math.pi * np.linalg.inv(np.array([E4[0] - E4[i] for i in (1, 2, 3)])).T
    return [np.array(v) / m @ B for v in itertools.product(range(-(m // 2), m - m // 2), repeat=3)
            if any(v) and (not half or tuple(x % m for x in v) <= tuple(-x % m for x in v))]


def _low(a):
    return float(low(strand(*a), 1)[0])


def zone():
    M = stores(4)
    w = hands(M, "all")
    ks = mesh()
    with Pool(4) as p:
        e = p.map(_low, [(k, M, w, 1.) for k in ks], chunksize=16)
    i = int(np.argmin(e))
    e0 = low(rest(M, w, 1.), 6)
    out = {"at rest: lowest levels": e0.tolist(), "wave numbers tried": len(ks), "smallest level away from rest": e[i], "at a wave number of": float(np.linalg.norm(ks[i]))}
    M8 = stores(8)
    out["the same with 8 sheets of layer, along two directions"] = {name: [[q, float(low(strand(q * np.array(d) / np.linalg.norm(d), M8, hands(M8, "all"), 1.), 1)[0])] for q in (.05, .1, .2, .4, .8, 1.2, 1.6, 2., 2.35)] for name, d in (("edge", [1, 0, 0]), ("diagonal", [1, 1, 1]))}
    return out


def own_level(M, w, j, t):
    """The level at which the electron's two halves sit at rest, found by likeness to the halves without plain steps."""
    e, V = np.linalg.eigh(rest(M, w, j, 0.))
    P = V[:, np.argsort(abs(e))[:2]]
    share = np.zeros(1)
    for x in np.linspace(0, t, max(2, int(round(t / .01)) + 1))[1:]:
        e, V = np.linalg.eigh(rest(M, w, j, x))
        share = ((P.T @ V) ** 2).sum(0)
        o = np.argsort(-share)[:2]
        P = V[:, o]
    if t == 0:
        return 0., 1.
    return float(e[o].mean()), float(share[o].sum() / 2)


def _count(a):
    k, M, w, j, t, level = a
    return int((np.linalg.eigvalsh(strand(k, M, w, j, t)) < level).sum())


def lines():
    q = np.r_[np.arange(.0025, .1, .0025), np.arange(.1, 1, .02), np.arange(1, 2.36, .04)]
    return [("edge" if d[1] == 0 else "diagonal", float(x), x * np.array(d) / np.linalg.norm(d)) for d in ([1, 0, 0], [1, 1, 1]) for x in q]


def lone(M, w, j, t, pool, everywhere=True):
    """Whether there is another wave at the electron's own level: how the count of lower levels changes with the wave number."""
    level, sure = own_level(M, w, j, t)
    L = lines()
    n = pool.map(_count, [(k, M, w, j, t, level) for _, _, k in L], chunksize=8)
    change = [(L[i][0], L[i][1], n[i] - n[i - 1]) for i in range(1, len(L)) if L[i][0] == L[i - 1][0] and n[i] != n[i - 1]]
    row = {"electron's own level": level, "likeness on the way there": sure, "counts along two directions": sorted(set(n)), "half of all": 8 * len(M), "changes at": change}
    if everywhere:
        m = pool.map(_count, [(k, M, w, j, t, level) for k in mesh()], chunksize=16)
        row["counts over the zone"] = {str(v): m.count(v) for v in sorted(set(m))}
    row["alone"] = len(set(n)) == 1 and (not everywhere or set(m) == set(n))
    return row


def plain():
    M = stores(8)
    w = hands(M, "all")
    out = {}
    with Pool(4) as pool:
        out["no plain steps, contact 1"] = lone(M, w, 1., 0., pool)
        for t in (.02, .05, .1, .2, .3):
            out["plain steps of %g inside and across" % t] = lone(M, w, t, t, pool, everywhere=False) | {"pair at the meeting, level at rest without plain steps inside": float(low(rest(M, w, t), 4)[2])}
        rows = {}
        for t in np.round(np.arange(.05, .41, .05), 3):
            r = lone(M, w, 1., float(t), pool, everywhere=False)
            rows["%g" % t] = {k: r[k] for k in ("electron's own level", "alone", "changes at")}
        out["contact 1 hop, plain steps inside only"] = rows
        good = max([float(t) for t in rows if rows[t]["alone"]], default=0.)
        a, b = good, good + .05
        while b - a > .002:
            m = (a + b) / 2
            a, b = (m, b) if lone(M, w, 1., m, pool, everywhere=False)["alone"] else (a, m)
        out["contact 1 hop: the most plain step it bears"] = (a + b) / 2
        out["just below that, over the whole zone"] = lone(M, w, 1., a, pool)
        out["just above that"] = lone(M, w, 1., b, pool)
    return out


def again():
    out = {"wound up to the meeting": {}, "only the layer wound": {}, "layer not wound": {}}
    for name, how in (("wound up to the meeting", "all"), ("only the layer wound", "layer"), ("layer not wound", "outside")):
        for L in (4, 6, 8, 10, 15, 20, 30, 37, 38, 39, 40, 80, 120):
            e = exact(L, how)
            out[name][str(L)] = {"step rule": "%.11e" % e, "levels of the matrix": weight(L, how) if L <= 40 else None}
    return out


def spread():
    """Reported. The hand goes over from left to right within the layer as a tanh of the depth over `width` sheets, 20 sheets of layer a side."""
    out = {}
    depth = lambda L: np.arange(len(stores(L)), 0, -1) - .5
    sharp = {L: ruled(stores(L), hands(stores(L), "all")) for L in range(8, 24)}
    for width in (.5, 1, 2, 3, 4, 6, 8, 12):
        w = {L: W * np.tanh(depth(L) / width) for L in (18, 19, 20, 21)}
        e = {L: ruled(stores(L), w[L]) for L in w}
        worst = max(e[20], e[21])
        out[str(width)] = {"weight with 20 sheets": float(e[20]), "with 18, 19 and 21": [float(e[L]) for L in (18, 19, 21)], "next level": float(low(rest(stores(20), w[20]), 4)[2]),
                           "as with a sharp change and this many sheets fewer": float((worst / max(sharp[20], sharp[21])).ln() / Decimal(9).ln())}
    out["layer not wound: largest weight of 37 to 40 sheets, by contact"] = {str(j): max(float(exact(L, "outside", j)) for L in range(37, 41)) for j in (.1, .2, .4, 1., 2., 5.)}
    return out


def one():
    """Reported. The plainest medium in which voxel and gap are the two wound forms and nothing else: one number runs from -1 in the voxel to 1
    in the gap as a tanh of the depth. The wound step is 0.5 hop times it, and the store 4 plus 1.4 times its square. No layer of its own."""
    def wall(width, j):
        d = np.arange(int(4 * width) + 12, 0, -1) - .5
        f = np.tanh(d / width)
        return 4 + 1.4 * f ** 2, W * f
    out = {}
    for j in (.4, 1.):
        rows = {}
        for width in (4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30):
            M, w = wall(width, j)
            e, a, b = ruled(M, w, j), ruled(*wall(width * 1.001, j), j), ruled(*wall(width * .999, j), j)
            rows[str(width)] = {"weight": float(e), "per cent of weight for one per cent of width": float((a / b).ln()) / .002, "next level": float(low(rest(M, w, j), 4)[2]), "sheets from face to face": float(2 * width * math.atanh((.8 / 1.4) ** .5))}
        out["contact %g hop" % j] = rows
        fine = np.arange(14, 30, .1)
        v = [float(ruled(*wall(x, j), j).ln()) for x in fine]
        out["contact %g hop: widths where the weight dips toward nought" % j] = [round(float(fine[i]), 1) for i in range(1, len(v) - 1) if v[i] < v[i - 1] and v[i] < v[i + 1]]
        top = [(fine[i], v[i]) for i in range(1, len(v) - 1) if v[i] > v[i - 1] and v[i] > v[i + 1]]
        out["contact %g hop: tops between the dips" % j] = [[round(float(x), 1), math.exp(y)] for x, y in top]
    return out


def plainest():
    """Reported. The medium of `one` with the wall 14 sheets wide, looked at in motion: the halves, and other waves over the whole zone."""
    n, width = 36, 14
    f = np.tanh((np.arange(n, 0, -1) - .5) / width)
    M, w = 4 + 1.4 * f ** 2, W * f
    out = {}
    for j in (.4, 1.):
        e = low(rest(M, w, j), 6)
        ks = mesh()
        with Pool(4) as p:
            v = p.map(_low, [(k, M, w, j) for k in ks], chunksize=16)
        i = int(np.argmin(v))
        near = []
        for q in (.02, .05, .1, .2, .4):
            x = low(strand(q * np.array([1, 2, 3]) / 14 ** .5, M, w, j), 5)
            near.append([q, float(x[0]), float(x[4])])
        # places are counted from the voxel's middle to the meeting and then from the gap's middle to the meeting
        out["contact %g hop" % j] = {"lowest levels at rest": e.tolist(), "smallest level at 511 other wave numbers": v[i], "at a wave number of": float(np.linalg.norm(ks[i])), "slow motion: wave number, lowest and next level": near,
                                     "voxel's side: light waves": light_waves(lambda k: strand(k, M, w, j), 2 * n, 4), "sheets a side": n}
    return out


def _shifts(t):
    """For plain steps t, as strong across as inside: the shifts u of the stuff's own level, on sheets with a store below 4.7, that leave the
    electron alone at its level, looked at along the body's diagonal."""
    M = stores(8)
    w = hands(M, "all")
    n = len(M)
    moved = np.repeat(np.tile(np.where(M < 4.7, 1., 0.), 2), 8)
    q = np.r_[np.arange(.0025, .1, .0075), np.arange(.1, 1, .05), np.arange(1, 2.36, .15)]
    H = [strand(x * np.ones(3) / 3 ** .5, M, w, t, t) for x in q]
    still = [strand(np.zeros(3), M, w, 1. + x * (t - 1.), x * t) for x in np.linspace(0, 1, 9)]
    e, V = np.linalg.eigh(still[0])
    P0, good = V[:, np.argsort(abs(e))[:4]], []
    for u in np.arange(0, 1.2, .03):
        P = P0
        for x, h in zip(np.linspace(0, 1, 9)[1:], still[1:]):    # follow the halves as steps and shift are turned up together
            e, V = np.linalg.eigh(h + np.diag(x * u * moved))
            o = np.argsort(-(abs(P.conj().T @ V) ** 2).sum(0))[:4]
            P, level = V[:, o], float(e[o].mean())
        if all((np.linalg.eigvalsh(h + np.diag(u * moved)) < level).sum() == 8 * n for h in H):
            good.append(float(u))
    if not good:
        return None
    u, P = good[len(good) // 2], P0
    for x, h in zip(np.linspace(0, 1, 9)[1:], still[1:]):
        e, V = np.linalg.eigh(h + np.diag(x * u * moved))
        o = np.argsort(-(abs(P.conj().T @ V) ** 2).sum(0))[:4]
        P, level = V[:, o], float(e[o].mean())
    ks = mesh(half=True)                                     # a wave number and its opposite have the same levels
    other = sum(int((np.linalg.eigvalsh(strand(k, M, w, t, t) + np.diag(u * moved)) < level).sum() != 8 * n) for k in ks)
    return [min(good), max(good), len(good), {"shift tried over the zone": u, "wave numbers tried": len(ks), "of them with another wave at the electron's level": other, "electron's own level": level}]


def trim():
    """Reported. Could one more setting rescue a stuff that makes plain steps as strong across as inside? The stuff's own level is moved on the
    sheets where the store is below that of a face, 4.8."""
    ts = (.05, .1, .2, .3)
    with Pool(4) as p:
        rows = p.map(_shifts, ts, chunksize=1)
    out = {"plain steps of %g: least and largest shift that leave the electron alone, and how many of 40 do" % t: r for t, r in zip(ts, rows)}
    p, gap = np.linspace(0, math.pi, 721), {}
    for t in (0., .1, .2, .3, .35, .4, .45, .5):
        s = np.sqrt((.8 * np.cos(p)) ** 2 + (2 * W * np.sin(p)) ** 2)
        gap[str(t)] = float((2 * t * np.cos(p) + s).min() - (2 * t * np.cos(p) - s).max())
    out["stop band of an endless layer at rest, by plain step"] = gap
    return out


def dials():
    """Reported. Per cent of weight for one per cent of each setting, with 4 and 5 sheets of layer a side, which lie on either side of what the
    electron asks for, 2.9e-6 of the contact."""
    out, s = {}, 1e-3
    for L in (4, 5):
        M = stores(L)
        w = hands(M, "all")
        f = {"wound step": lambda x: rest(M, w * x), "step through a port with a change of sheet": lambda x: rest(M, w, c=C * x), "contact": lambda x: rest(M, w, x),
             "what the store has above 4": lambda x: rest(4 + (M - 4) * x, w)}
        out["%d sheets a side" % L] = {"weight": weight(L)} | {k: float(np.log(low(g(1 + s), 1)[0] / low(g(1 - s), 1)[0]) / (2 * s)) for k, g in f.items()}
    out["loss from sheet to sheet in the layer, both sides together, nepers"] = math.log((W + 4 * C) / (W - 4 * C))
    out["the same: per cent for one per cent of wound step"] = W * (1 / (W + 4 * C) - 1 / (W - 4 * C)) / math.log((W + 4 * C) / (W - 4 * C))
    return out


def rules():
    """Reported. How far three rules are broken, as the largest number left over: that the gap's side is the voxel's side in a mirror, that time
    run backward gives the same, and that a positron finds in one form what an electron finds in the other. The last one trades the two inside
    states, the two voxels of a cell and the way time runs, and turns the sign of every level."""
    M, k, out = stores(8), np.array([.3, -.7, 1.1]), {}
    w = hands(M, "all")
    n = 2 * len(M)
    mirror = np.kron(X, np.kron(np.eye(n), np.kron(Z, I2)))
    back = np.kron(np.eye(4 * n), 1j * Y)
    trade = np.kron(np.eye(n), np.kron(X, np.kron(X, 1j * Y)))
    for t in (0., .1):
        H, G = strand(k, M, w, 1., t), strand(-k, M, w, 1., t)
        out["plain steps of %g inside" % t] = {"mirror": float(abs(mirror @ H @ mirror.conj().T - G).max()), "time run backward": float(abs(back @ H.conj() @ back.conj().T - G).max()),
                                               "positron for electron": float(abs(trade @ H.conj() @ trade.conj().T + H).max())}
    return out


def fades():
    """The look ahead of section 9DK with hand and direction both fading, 20 sheets a side, in motion: with its own contact, and with a plain one."""
    n = 20
    phi = (np.arange(n, 0, -1) - .5) / n
    M, w, tied = 4 + 1.4 * phi, W * phi * 1.4 / .8, np.minimum(phi * 1.4 / .8, 1)
    out = {}
    back = np.kron(np.eye(8 * n), 1j * Y)
    k = np.array([.3, -.7, 1.1])
    for name, old in (("contact of section 9DK", True), ("plain contact", False)):
        out[name + ": how far time run backward gives something else"] = float(abs(back @ strand(k, M, w, 1., 0., tied, old).conj() @ back.conj().T - strand(-k, M, w, 1., 0., tied, old)).max())
        for way in ((1, 0, 0), (1, 1, 1)):
            d = np.array(way) / np.linalg.norm(way)
            out["%s, along %d%d%d: wave number, lowest and next level" % (name, *way)] = [[q, *low(strand(q * d, M, w, 1., 0., tied, old), 5)[[0, 4]].tolist()] for q in (.05, .1, .2, .3, .4, .6, .8, 1.)]
        both = strand(k, M, w, 1., 0., tied, old)
        U = np.kron(X, np.kron(np.eye(2 * n), np.kron(Z, I2)))
        out[name + ": the whole against its mirror image"] = float(abs(U @ both @ U.conj().T - strand(-k, M, w, 1., 0., tied, old)).max())
    return out


getcontext().prec = 80

if __name__ == "__main__":
    t0 = time.time()
    r = globals()[sys.argv[1]]()
    r["seconds"] = round(time.time() - t0, 1)
    json.dump(r, open(os.path.join(HERE, "out", sys.argv[1] + ".json"), "w"), indent=1)
    print(json.dumps(r, indent=1))
