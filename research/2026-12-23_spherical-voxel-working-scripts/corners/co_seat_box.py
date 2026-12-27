"""One seat a corner: is the light electron a wave of light speed once the box is twice as large? (question 157w, Q2825, Q2826)

Usage: co_seat_box.py check                               against co_seat.py on the boxes of 6 and 8 corners
       co_seat_box.py price net low high                  the light price of a box, all signs plus: where one more electron costs nothing (found by the secant)
       co_seat_box.py wave net price wave way ...         level over wave number of a slow electron; way as 100 or 111
       co_seat_box.py rest net price ...                  what one more electron at rest costs at these prices, to see how that hangs on the size of the box
nets: kelvin (one voxel closed on itself, 6 corners), two (two voxels, 12 corners), ports (8 corners), ports4, ports6, ports10.
Ends exclude, one kind, one seat a corner, step 0.75. All states are kept: 31 million with twelve corners. The corners are cut in two halves. A state is a pair
of half states, listed by the charge of the lower half, so that its place is known without a search.
Unit: a pair. Wave number: the phase that an electron takes up over the length of one seam.
"""
import ctypes
import itertools
import os
import pathlib
import subprocess
import sys
import tempfile
import time

import numpy as np
import scipy.sparse as sp

from co_angle import NETS
from co_common import save
from co_settle import STEPS, corner, turned

SOURCE = """
#include <complex.h>
typedef float complex num;
void apply(int rows, const long *start, const int *sort, const int *first, const float *still_high, const float *still_low,
           const int *lp, const int *li, const num *lv, const int *hp, const int *hi, const num *hv,
           int ways, const int *from, const signed char *sign, const int **ap, const int **ai, const num **av, const num *psi, num *out) {
#pragma omp parallel for schedule(dynamic, 16)
    for (int r = 0; r < rows; r++) {
        int s = first[sort[r]], n = first[sort[r] + 1] - s;
        num *o = out + start[r];
        const num *p = psi + start[r];
        for (int i = 0; i < n; i++) {
            num sum = (still_high[r] + still_low[s + i]) * p[i];
            for (int k = lp[s + i]; k < lp[s + i + 1]; k++) sum += lv[k] * p[li[k] - s];
            o[i] = sum;
        }
        for (int k = hp[r]; k < hp[r + 1]; k++) {
            const num *q = psi + start[hi[k]], v = hv[k];
            for (int i = 0; i < n; i++) o[i] += v * q[i];
        }
        for (int w = 0; w < ways; w++) {
            int f = from[(long) w * rows + r];
            if (f < 0) continue;
            const int *P = ap[w] + s, *C = ai[w];
            const num *V = av[w], *q = psi + start[f] - first[sort[f]];
            float g = sign[(long) w * rows + r];
            for (int i = 0; i < n; i++) {
                num sum = 0;
                for (int k = P[i]; k < P[i + 1]; k++) sum += V[k] * q[C[k]];
                o[i] += g * sum;
            }
        }
    }
}
"""


def library():
    at = pathlib.Path(tempfile.gettempdir()) / f"co_seat_box_{os.getuid()}"
    at.mkdir(exist_ok=True)
    (at / "apply.c").write_text(SOURCE)
    subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-fopenmp", "-shared", "-fPIC", "-o", str(at / "apply.so"), str(at / "apply.c")], check=True)
    return ctypes.CDLL(str(at / "apply.so")).apply


class Net:
    """Corners, seams and their ways, the corners in such an order that the two halves share as few seams as can be."""

    def __init__(self, name):
        if name == "two":
            at = [p for p in itertools.product(range(4), repeat=3) if corner(p)]
            seams = [(i, at.index(tuple(int(x) % 4 for x in np.add(p, d))), d) for i, p in enumerate(at) for d in STEPS if corner(np.add(p, d))]
            seams = [(i, j, d) for i, j, d in seams if i < j]
        else:
            net = NETS[name]()
            seams = [(a, b, np.array(w)) for (a, b), w in zip(net.seams, net.way)]
        n = max(max(i, j) for i, j, _ in seams) + 1
        assert len(seams) == 2 * n
        low = max(itertools.combinations(range(n), n // 2), key=lambda c: sum((i in c) == (j in c) for i, j, _ in seams))
        order = list(low) + [c for c in range(n) if c not in low]
        self.n, self.seams, self.way = n, [(order.index(i), order.index(j)) for i, j, _ in seams], [d for _, _, d in seams]
        self.turn, self.length = turned(self.way), np.linalg.norm(self.way[0])


class Half:
    """States of m corners, each empty or with one end: 1, 2 an electron up, down, 3, 4 a positron. Sorted by charge."""

    def __init__(self, m):
        st = np.array(list(itertools.product(range(5), repeat=m)), np.int8).reshape(-1, m)
        charge = ((st == 1) | (st == 2)).sum(1).astype(int) - (st > 2).sum(1)
        o = np.lexsort((np.arange(len(st)), charge))
        self.m, self.state, self.charge = m, st[o], charge[o]
        self.many = (self.state > 0).sum(1)
        self.where = np.empty(len(st), int)
        self.where[(self.state @ 5 ** np.arange(m)[::-1]).astype(int)] = np.arange(len(st))
        self.first = np.searchsorted(self.charge, np.arange(-m, m + 2))         # where each charge begins

    def comes(self, c, what):
        """An end of this sort comes to corner c: from which states, to which, and its sign, a minus for every end at an earlier corner."""
        who = np.flatnonzero(self.state[:, c] == 0)
        new = self.state[who].astype(int)
        new[:, c] = what
        return who, self.where[new @ 5 ** np.arange(self.m)[::-1]], 1 - 2 * ((self.state[who, :c] > 0).sum(1) % 2)

    def comer(self, c, what):
        who, to, sign = self.comes(c, what)
        return sp.csr_matrix((sign.astype(complex), (to, who)), shape=(len(self.state),) * 2)


class Box:
    def __init__(self, net, step=.75):
        self.net, self.step, self.apply, m = net, step, library(), net.n // 2
        self.half = h = Half(m)
        self.come = {(c, w): h.comer(c, w) for c in range(m) for w in (1, 2, 3, 4)}
        rows = len(h.state)
        self.come_from, self.sign = np.full((8 * m, rows), -1, np.int32), np.zeros((8 * m, rows), np.int8)
        for c, w in itertools.product(range(m), (1, 2, 3, 4)):  # how the upper half changes if an end comes to its corner c, and back
            who, to, sign = h.comes(c, w)
            k = 8 * c + 2 * (w - 1)
            self.come_from[k, to], self.sign[k, to], self.come_from[k + 1, who], self.sign[k + 1, who] = who, sign, to, sign

    def ready(self, more, run=None):
        """run: the phase that an electron takes up along each seam."""
        net, h, t, m = self.net, self.half, self.step, self.net.n // 2
        run = np.zeros(len(net.seams)) if run is None else run
        inner, cross, odd = [sp.csr_matrix((len(h.state),) * 2, dtype=complex) for _ in range(2)], {}, sp.diags(1. - 2 * (h.many % 2))
        for (a, b), x, f in zip(net.seams, net.turn, run):
            r = np.exp(1j * f)
            terms = [(b, 1 + k, a, 1 + k, False, -t * r) for k in (0, 1)] + [(b, 3 + k, a, 3 + k, False, -t / r) for k in (0, 1)]      # (comes to, sort, acts first at, sort, comes?, strength)
            terms += [(a, 1 + k, b, 3 + l, True, x[k, l] / r) for k, l in itertools.product((0, 1), repeat=2)] + [(b, 1 + k, a, 3 + l, True, -x[k, l] * r) for k, l in itertools.product((0, 1), repeat=2)]
            for c, w, d, v, new, g in terms:
                if abs(g) < 1e-12:
                    continue
                if (c < m) == (d < m):
                    C, D = self.come[c % m, w], self.come[d % m, v]
                    y = g * (C @ (D if new else D.getH().tocsr()))
                    inner[c >= m] = inner[c >= m] + y + y.getH()
                    continue
                if c < m:                                       # the one that comes to the upper half has to stand on the left
                    if new:
                        c, w, d, v, g = d, v, c, w, -g
                    else:
                        c, w, d, v, g = d, v, c, w, np.conj(g)
                D = self.come[d, v] if new else self.come[d, v].getH().tocsr()
                cross[c - m, w] = cross.get((c - m, w), 0) + g * (odd @ D)
        ways = [x for c, w in itertools.product(range(m), (1, 2, 3, 4)) for y in [sp.csr_matrix(cross.get((c, w), sp.csr_matrix((len(h.state),) * 2, dtype=complex)))] for x in (y, y.getH().tocsr())]

        def raw(x):
            x = x.tocsr()
            x.eliminate_zeros(), x.sort_indices()
            return x.indptr.astype(np.int32), x.indices.astype(np.int32), x.data.astype(np.complex64)
        self.low, self.high, self.ways = raw(inner[0]), raw(inner[1]), [raw(x) for x in ways]
        need = more - h.charge                                  # the lower half's charge for each state of the upper one
        ok = np.abs(need) <= m
        self.sort = np.where(ok, need + m, 2 * m + 1).astype(np.int32)
        self.first = np.r_[h.first, h.first[-1]].astype(np.int32)
        size = self.first[self.sort + 1] - self.first[self.sort]
        self.start = np.r_[0, np.cumsum(size)].astype(np.int64)
        self.size = int(self.start[-1])

    def lowest(self, price, close=2e-3, most=200):
        P, F = ctypes.POINTER, lambda x: x.ctypes.data_as(ctypes.c_void_p)
        still = (price * self.half.many).astype(np.float32)
        col = [(ctypes.c_void_p * len(self.ways))(*[w[k].ctypes.data for w in self.ways]) for k in range(3)]
        rng = np.random.default_rng(5)
        v = (rng.normal(size=self.size).astype(np.float32) + 1j * rng.normal(size=self.size).astype(np.float32)).astype(np.complex64)
        v /= np.sqrt(np.vdot(v, v).real)
        old, u, a, b = np.zeros_like(v), np.zeros_like(v), [], []
        for k in range(most):
            self.apply(len(still), F(self.start), F(self.sort), F(self.first), F(still), F(still), *map(F, self.low), *map(F, self.high), len(self.ways), F(self.come_from), F(self.sign), *col, F(v), F(u))
            a.append(float(np.vdot(v, u).real))
            u -= np.complex64(a[-1]) * v
            if b:
                u -= np.complex64(b[-1]) * old
            b.append(float(np.sqrt(np.vdot(u, u).real)))
            if k > 15 and k % 4 == 0:
                e, x = np.linalg.eigh(np.diag(a) + np.diag(b[:-1], 1) + np.diag(b[:-1], -1))
                if b[-1] * abs(x[-1, 0]) < close:
                    return float(e[0])
            u /= np.complex64(b[-1])
            old, v, u = v, u, old
        raise RuntimeError("no level found")


def cost(box, price, run=None):
    E = []
    for more in (0, 1):
        box.ready(more, run)
        E.append(box.lowest(price))
    return E[1] - E[0], E[0] / box.net.n


def phases(net, wave, way):
    d = np.array([int(x) for x in way], float)
    return np.array([wave * d @ np.array(v) / np.linalg.norm(d) / net.length for v in net.way])


if __name__ == "__main__":
    what, arg, rows = sys.argv[1], sys.argv[2:], []
    if what == "check":
        for name, price in (("kelvin", 1.377), ("ports", .553)):
            net = Net(name)
            box = Box(net)
            for wave, way in ((0., "100"), (.2, "111"), (.4, "100")):
                got = cost(box, price, phases(net, wave, way))
                rows.append(dict(net=name, price=price, wave=wave, way=way, electron=got[0], vacuum=got[1]))
                print({k: round(v, 5) if isinstance(v, float) else v for k, v in rows[-1].items()}, flush=True)
    elif what == "price":
        net, (lo, hi) = Net(arg[0]), map(float, arg[1:3])
        box, now = Box(net), time.time()
        f = [cost(box, x)[0] for x in (lo, hi)]
        rows += [dict(net=arg[0], price=x, electron=y) for x, y in zip((lo, hi), f)]
        while abs(f[-1]) > 2e-4 and len(f) < 8:
            lo, hi = hi, hi - f[-1] * (hi - lo) / (f[-1] - f[-2])
            f.append(cost(box, hi)[0])
            rows.append(dict(net=arg[0], price=hi, electron=f[-1]))
            print(rows[-1], f"{time.time() - now:.0f} s", flush=True)
        print(f"{arg[0]}: {box.size} states; light price {hi:.5f}", flush=True)
    elif what == "rest":
        net = Net(arg[0])
        box = Box(net)
        for price in map(float, arg[1:]):
            got = cost(box, price)
            rows.append(dict(net=arg[0], corners=net.n, price=price, electron=got[0], vacuum=got[1]))
            print({k: round(v, 5) if isinstance(v, float) else v for k, v in rows[-1].items()}, flush=True)
    else:
        net, price = Net(arg[0]), float(arg[1])
        box = Box(net)
        for wave, way in zip(map(float, arg[2::2]), arg[3::2]):
            got = cost(box, price, phases(net, wave, way))
            rows.append(dict(net=arg[0], price=price, wave=wave, way=way, electron=got[0], over=got[0] / wave if wave else None, vacuum=got[1]))
            print({k: round(v, 5) if isinstance(v, float) else v for k, v in rows[-1].items()}, flush=True)
    save(f"seat_box_{'_'.join(sys.argv[1:])}.json", rows)
