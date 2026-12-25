"""Q2046, Q2047. The electron on all parts, with a beat as one more step: does it lose nothing, and at which
rates do its levels run?

Usage: ap_mirror.py table part of     24 grips: the mirror table for one share of the 16 x 16 x 16 waves
       ap_mirror.py levels part of    24 grips: all levels for the same share, are they real
       ap_mirror.py rates             24 grips: how far from one speed, along three directions
       ap_mirror.py cubic             the same tables on the cubic net, for two kinds of mirror
       ap_mirror.py rest              an electron at rest: how many levels count with which sign, both nets
       ap_mirror.py turns             is there another turn that every hop leaves alone, both nets
(shares 0 1 2 3 of 4 side by side: about a minute)
"""
import itertools
import sys

import numpy as np
from scipy.linalg import eig

import ap_nets as nets

STRAIGHT = np.array([0.5, 0.5, -0.5])        # 24 grips: these room steps make the fourth step go straight up


def parity(order):
    order, s = list(order), 1
    for i in range(len(order)):
        while order[i] != i:
            j = order[i]
            order[i], order[j] = order[j], order[i]
            s = -s
    return s


def images_24(net):
    """The simple mirror: each part above a layer onto its own mirror image below. For each part of the two
    nearest gaps: its place in the table, its height, its image, the image's home, and the sign: minus for each
    order of the part, and minus once more if the mirror turns its direction round."""
    inv = np.linalg.inv(net.basis)

    def turn(c):
        x = np.array(c) @ net.basis
        x[3] = -x[3]
        return tuple(int(round(a)) for a in x @ inv)

    sub = lambda c, o: tuple(a - b for a, b in zip(c, o))
    where = [{} for _ in range(net.n + 1)]
    for p in range(net.n + 1):
        for i, (s, _) in enumerate(net.cells[p]):
            low = min(s)
            where[p][frozenset(sub(c, low) for c in s)] = (i, low)
    out = []
    for p in range(net.n + 1):
        for i, (s, _) in enumerate(net.cells[p]):
            t = [c[-1] for c in s]
            for h in (-min(t), 1 - min(t)):
                if max(t) + h < 1:
                    continue                                                 # it lies in the layer itself
                m = [turn(c[:-1] + (c[-1] + h,)) for c in s]
                low = min(m)
                j, at = where[p][frozenset(sub(c, low) for c in m)]
                sign = -1 if p == net.n else parity(sorted(range(len(m)), key=lambda q: m[q]))
                out.append((net.start[p] + i, h, net.start[p] + j, sub(low, at), sign * (-1) ** p))
    return out


def images_cubic(net, half):
    """The same for the cubic net, or, with `half`, the mirror a quarter of a step up, which swaps a part with
    the one half a beat longer or shorter."""
    where = {I: net.start[p] + i for p in range(5) for i, (_, I) in enumerate(net.cells[p])}
    out = []
    for I in where:
        up = 3 in I
        room = len(I) - up
        for h in ((0, 1) if up else (1, 2)):
            if half:
                J = tuple(sorted(set(I) ^ {3}))
                out.append((where[I], h, where[J], (0, 0, 0, -h), (-1) ** room))
            else:
                out.append((where[I], h, where[I], (0, 0, 0, -h - up), (-1) ** room))
    return out


def table(net, k, im, shift, m, T=24):
    """The electron's noise between the parts above and the images below, one table for each wave in room."""
    heights = sorted({h - low[-1] for _, h, *_ in im for *_, low, _ in im})
    tot = {t: 0 for t in heights}
    for w in 2 * np.pi * (np.arange(T) + 0.5) / T:
        q = np.concatenate([k, (k @ shift + w)[:, None]], 1)
        G = np.linalg.inv(net.bloch(q) + m * np.eye(net.size))
        for t in heights:
            tot[t] = tot[t] + np.exp(1j * q[:, -1] * t)[:, None, None] * G / T
    M = np.zeros((len(k), len(im), len(im)), complex)
    for b, (_, _, j, low, sg) in enumerate(im):
        ph = sg * np.exp(-1j * (k @ np.array(low[:-1])))
        for a, (c, h, *_) in enumerate(im):
            M[:, a, b] = ph * tot[h - low[-1]][:, c, j]
    H = 0.5 * (M + np.conj(np.swapaxes(M, 1, 2)))
    return np.linalg.eigvalsh(H), np.abs(M - H).max()


def waves(n):
    x = 2 * np.pi * np.arange(n) / n
    return np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3)


def say(name, e, skew):
    r = e[:, 0] / e[:, -1]
    print(f"{name}: {len(e)} waves, tables of {e.shape[1]} parts, alike when turned round to {skew:.0e}; least chance over greatest {r.min():.1e} at worst, {r.max():.1e} at best;"
          f" {np.sum(r < -1e-9)} waves with a chance under nought", flush=True)


def slices(net, k):
    """The hop sorted by how many beats it goes: K = sum over s of A[s] times the beat's phase to the s."""
    A = {}
    for c, f, off, v in net.hops:
        ph = v * np.exp(1j * (k @ np.array(off[:3])))
        for s, a, b, x in ((off[3], c, f, ph), (-off[3], f, c, -np.conj(ph))):
            A.setdefault(s, np.zeros((net.size, net.size), complex))[a, b] += x
    return A


def levels(net, k, m, shift):
    """All E with a wave that goes as exp(-E t) for one beat, straight up."""
    A = slices(net, k)
    n, S = net.size, max(A)
    assert S == 1, S
    A[0] = A[0] + m * np.eye(n)
    # x^2 A1 + x A0 + A-1 = 0
    L = np.block([[np.zeros((n, n)), np.eye(n)], [-A[-1], -A[0]]])
    R = np.block([[np.eye(n), np.zeros((n, n))], [np.zeros((n, n)), A[1]]])
    a, b = eig(L, R, right=False, homogeneous_eigvals=True)
    big = np.maximum(np.abs(a), np.abs(b))
    ok = (np.abs(a) > 1e-9 * big) & (np.abs(b) > 1e-9 * big)
    return -np.log(a[ok] / b[ok] * np.exp(-1j * (k @ shift)))


def rates():
    net = nets.twentyfour()
    B, s = net.basis, net.start
    many = {0: 1, 1: 4, 2: 6, 3: 4, 4: 1}

    def block(p, E, u):
        q = B @ (np.array([*u, 0]) + 1j * E * np.array([0, 0, 0, 1]))
        K = np.zeros((net.size, net.size), complex)
        for c, f, off, v in net.hops:
            ph = np.exp(1j * (q @ np.array(off)))
            K[c, f] += v * ph
            K[f, c] -= v / ph
        return -(K @ K)[s[p]:s[p + 1], s[p]:s[p + 1]]

    def roots(p, u):
        x = np.linalg.norm(u)

        def low(E):
            e = np.linalg.eigvals(block(p, E, u))
            e = e[np.argsort(np.abs(e))][:many[p]]
            assert np.abs(e.imag).max() < 1e-7
            return np.sort(e.real)

        out = []
        for j in range(many[p]):
            a, b = x * (1 - 1e-3), x * (1 + 1e-3)
            fa, fb = low(a)[j], low(b)[j]
            for _ in range(8):
                if abs(fb - fa) < 1e-300 or abs(b - a) < 1e-13:
                    break
                c = b - fb * (b - a) / (fb - fa)
                a, fa, b, fb = b, fb, c, low(c)[j]
            out.append(b)
        return np.array(out)

    ks = np.array([0.35, 0.45, 0.55, 0.65])
    print("24 grips: (E/k - 1)/k^4 as k goes to nought, for one layer's spacing; two levels of the squared hop are one of the electron's")
    for name, u in (("edge", (1, 0, 0)), ("face", (1, 1, 0)), ("body", (1, 1, 1))):
        u = np.array(u) / np.linalg.norm(u)
        got = []
        line = f"   {name}: by head for voxels {(1 - (u**6).sum()) / 180:+.6f};"
        for p in range(5):
            r = np.array([(roots(p, x * u) / x - 1) / x**4 for x in ks])
            fit = [np.polynomial.polynomial.polyfit(ks**2, r[:, j], 2)[0] for j in range(r.shape[1])]
            got += fit
            line += f" order {p}: " + " ".join(f"{a:+.6f}" for a in fit) + ";"
        got = np.round(got, 6) + 0.0
        val, cnt = np.unique(got, return_counts=True)
        print(line + "\n      so of the electron's 8 levels: " + ", ".join(f"{c // 2} at {v:+.6f} (one in {1 / v:.1f})" if v else f"{c // 2} at 0" for v, c in zip(val, cnt)))


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "table":
        part, of = int(sys.argv[2]), int(sys.argv[3])
        net = nets.twentyfour()
        im = images_24(net)
        k = waves(16)[part::of]
        res = [table(net, c, im, STRAIGHT, 0.1) for c in np.array_split(k, 32)]
        say(f"24 grips, weight 0.1, share {part} of {of}, simple mirror", np.concatenate([a for a, _ in res]), max(b for _, b in res))
    elif what == "levels":
        part, of = int(sys.argv[2]), int(sys.argv[3])
        net = nets.twentyfour()
        for m in (0.0, 0.1):
            worst, counts, light = 0, set(), 0
            for k in waves(16)[part::of]:
                E = levels(net, k, m, STRAIGHT)
                # a level is real if it goes on without turning; levels far off are lost in rounding
                E = E[np.abs(E.real) < 14]
                turn = np.minimum(np.abs(E.imag), np.abs(np.abs(E.imag) - np.pi))
                worst = max(worst, turn.max())
                light = max(light, np.sum(np.abs(np.abs(E.imag) - np.pi) < 0.5))
                counts.add(int(np.sum(E.real > 1e-6)))
            print(f"24 grips, weight {m}, share {part} of {of}: {min(counts)} to {max(counts)} levels die going up; each dies by a real factor a beat, to {worst:.0e}; for short waves up to {light // 2} of those factors are negative", flush=True)
    elif what == "rates":
        rates()
    elif what == "cubic":
        net = nets.cubic(4)
        k = waves(16)
        for half in (False, True):
            im = images_cubic(net, half)
            for m in (0.01, 0.1, 0.5):
                e, skew = table(net, k, im, np.zeros(3), m)
                say(f"cubic, weight {m}, {'mirror with a half step' if half else 'simple mirror'}", e, skew)
    elif what == "rest":
        for name, net, im, shift in (("cubic", nets.cubic(4), None, np.zeros(3)), ("24 grips", nets.twentyfour(), None, STRAIGHT)):
            im = images_cubic(net, False) if name == "cubic" else images_24(net)
            deg = np.array([net.degree[c] for c, *_ in im])
            for m in (0.1,):
                k = np.array([[0.0, 0, 0]])
                T, tot = 96, {}
                e, _ = table(net, k, im, shift, m, T)
                e = e[0] / np.abs(e).max()
                top = e[np.abs(e) > 0.1]
                print(f"{name}, at rest with weight {m}: {np.sum(top > 0)} levels count plus and {np.sum(top < 0)} minus; the table's largest numbers {np.round(np.sort(top), 3)}")
                k = np.array([[0.3, 0.2, -0.1]])
                e, _ = table(net, k, im, shift, m, T)
                e = e[0] / np.abs(e).max()
                print(f"   and on the move: {np.sum(e > 1e-3)} plus and {np.sum(e < -1e-3)} minus above a thousandth of the largest")
    elif what == "turns":
        rng = np.random.default_rng(7)
        for name, net in (("cubic", nets.cubic(4)), ("24 grips", nets.twentyfour())):
            k = rng.uniform(-np.pi, np.pi, 4)
            lev = np.linalg.eigvalsh(1j * net.bloch(k))
            gap = np.diff(lev)
            print(f"{name}, at one wave taken by chance: {len(lev)} levels of the hop, {1 + np.sum(gap > 1e-9)} of them different; nearest two apart by {gap.min():.1e} of a hop")
