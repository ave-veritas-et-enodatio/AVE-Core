"""Open pairs on a whole small net with six corners, which is too large for a stored table (question 157p; beside co_pair.py).

Usage: co_pair_box.py check                                            against co_pair.py on four corners
       co_pair_box.py net most way mirror more signs price:closed:open ...   the level at one corner; signs: like ++- one for each seam, or a number: that place in the list of
                                                                       net.choices(); more: so many electrons more than positrons; a fourth number, price:closed:open:weight, is the
                                                                       strength, squared, with which open pairs are reached (else 1)
The states are listed as pairs of a left and a right half of the corners, so that the place of a state is two looks into short tables. The crossings are worked out on the way.
Meaning of all words: co_pair.py. Unit: a pair.
"""
import ctypes
import itertools
import pathlib
import subprocess
import sys
import tempfile

import numpy as np
import scipy.sparse as sp

from co_angle import NETS
from co_common import save
from co_pair import MANY, Corners, crossing

CHARGE = MANY[np.arange(49) // 7] - MANY[np.arange(49) % 7]
KERNEL = """
#include <stdint.h>
typedef double real;
// out = H psi without what the ends cost. Row by row: state (l, r); seams between corners a and b, with a table for what a crossing can have come from.
void go(int64_t nl, const int64_t *start, const int32_t *many, const int8_t *room, const int32_t *const *list, const int32_t *const *rank,
        int half, int right, const uint8_t *digit_l, const uint8_t *digit_r, const uint8_t *odd_l, const uint8_t *odd_r, const int32_t *power,
        int seams, const int32_t *ends, const int32_t *const *ptr, const int32_t *const *col, const real *const *amp, const uint8_t *mask_l, const uint8_t *mask_r,
        const real *psi, real *out) {
#pragma omp parallel for schedule(dynamic, 64)
    for (int64_t l = 0; l < nl; l++) {
        if (room[l] < 0) continue;
        const int32_t *R = list[room[l]];
        for (int32_t k = 0; k < many[l]; k++) {
            const int32_t r = R[k];
            real x = 0, y = 0;
            for (int e = 0; e < seams; e++) {
                const int a = ends[2 * e], b = ends[2 * e + 1];
                const int da = a < half ? digit_l[l * half + a] : digit_r[(int64_t) r * right + a - half], db = b < half ? digit_l[l * half + b] : digit_r[(int64_t) r * right + b - half];
                const int row = 49 * da + db, minus = __builtin_popcount((odd_l[l] & mask_l[e]) << 8 | (odd_r[r] & mask_r[e])) & 1;
                real u = 0, v = 0;
                for (int32_t q = ptr[e][row]; q < ptr[e][row + 1]; q++) {
                    const int ca = col[e][q] / 49, cb = col[e][q] % 49;
                    int64_t l2 = l, r2 = r;
                    if (a < half) l2 += (ca - da) * (int64_t) power[a]; else r2 += (ca - da) * (int64_t) power[a];
                    if (b < half) l2 += (cb - db) * (int64_t) power[b]; else r2 += (cb - db) * (int64_t) power[b];
                    if (room[l2] < 0) continue;
                    const int32_t p = rank[room[l2]][r2];
                    if (p < 0) continue;
                    const real *z = psi + 2 * (start[l2] + p);
                    const real wr = amp[e][2 * q], wi = amp[e][2 * q + 1];
                    u += wr * z[0] - wi * z[1]; v += wr * z[1] + wi * z[0];
                }
                if (minus) { x -= u; y -= v; } else { x += u; y += v; }
            }
            out[2 * (start[l] + k)] += x; out[2 * (start[l] + k) + 1] += y;
        }
    }
}
"""


def compiled():
    where = pathlib.Path(tempfile.mkdtemp())
    (where / "box.c").write_text(KERNEL)
    subprocess.run(["cc", "-O3", "-march=native", "-ffast-math", "-fopenmp", "-shared", "-fPIC", "-o", where / "box.so", where / "box.c"], check=True, capture_output=True)
    return ctypes.CDLL(str(where / "box.so")).go


class Box:
    def __init__(self, net, way, most, more=0, weight=1., mirror=1):
        self.net, self.way, self.mirror, self.weight, n = net, way, mirror, weight, net.n
        self.half, self.right = n // 2, n - n // 2
        d = np.arange(49)
        e, p, opened = MANY[d // 7], MANY[d % 7], (d // 7 > 3) * 1 + (d % 7 > 3)
        shut = (d // 7 == 3) * 1 + (d % 7 == 3)

        def side(m):
            digit = np.array(np.unravel_index(np.arange(49 ** m), (49,) * m)).T
            return digit.astype(np.uint8), (e - p)[digit].sum(1), opened[digit].sum(1), (e + p)[digit], shut[digit].sum(1)
        (dl, ql, ol, el, sl), (dr, qr, or_, er, sr) = side(self.half), side(self.right)
        rooms = {}                                      # what a left half leaves for the right one: charge and open pairs
        self.room = np.full(len(dl), -1, np.int8)
        self.list, self.rank = [], []
        for q in np.unique(ql):
            for o in range(min(most, ol.max()) + 1):
                rooms[q, o] = len(self.list)
                these = np.flatnonzero((qr == more - q) & (or_ <= most - o)).astype(np.int32)
                rank = np.full(len(dr), -1, np.int32)
                rank[these] = np.arange(len(these), dtype=np.int32)
                self.list.append(these), self.rank.append(rank)
                self.room[(ql == q) & (ol == o)] = rooms[q, o]
        self.many = np.array([len(x) for x in self.list] + [0], np.int32)[self.room]               # -1 looks at the last one, nought
        self.start = np.r_[0, np.cumsum(self.many.astype(np.int64))][:-1]
        self.N = int(self.many.astype(np.int64).sum())
        self.ends, self.open, self.shut = (np.empty(self.N, np.float32) for _ in range(3))
        for l in np.flatnonzero(self.many):
            s, r = slice(self.start[l], self.start[l] + self.many[l]), self.list[self.room[l]]
            self.ends[s], self.open[s], self.shut[s] = el[l].sum() + er[r].sum(1), ol[l] + or_[r], sl[l] + sr[r]
        self.digit_l, self.digit_r = np.ascontiguousarray(dl), np.ascontiguousarray(dr)
        self.odd_l = (el % 2 * (1 << np.arange(self.half))).sum(1).astype(np.uint8)
        self.odd_r = (er % 2 * (1 << np.arange(self.right))).sum(1).astype(np.uint8)
        self.power = np.array([49 ** (self.half - 1 - c) for c in range(self.half)] + [49 ** (self.right - 1 - c) for c in range(self.right)], np.int32)
        self.tables = [sp.csr_matrix(crossing(net, e, way, .75, 1., mirror, weight)) for e in range(len(net.seams))]
        self.go = compiled()

    def acting(self, s, price, closed, open_):
        """H as a thing to be done to a state, and what the ends cost in each state."""
        net, tables, m = self.net, [], len(self.net.seams)
        between = [[c for c in range(min(x) + 1, max(x))] if self.way[0] == "-" else [] for x in net.seams]
        mask_l = np.array([sum(1 << c for c in b if c < self.half) for b in between], np.uint8)
        mask_r = np.array([sum(1 << c - self.half for c in b if c >= self.half) for b in between], np.uint8)
        for W, sign in zip(self.tables, s):
            come = CHARGE[np.repeat(np.arange(2401), np.diff(W.indptr)) % 49] - CHARGE[W.indices % 49]                    # charge that goes from the seam's first corner to its second: +1 or -1
            tables.append((W.indptr.astype(np.int32), W.indices.astype(np.int32), W.data * np.where(come > 0, complex(sign), np.conj(complex(sign)))))

        def many(arrays):
            return (ctypes.c_void_p * len(arrays))(*[x.ctypes.data for x in arrays])
        still = price * self.ends.astype(float) + closed * self.shut + open_ * self.open
        fixed = [many(self.list), many(self.rank)], [many([t[k] for t in tables]) for k in range(3)]
        ends, ptr = np.array(net.seams, np.int32).ravel(), lambda x: x.ctypes.data_as(ctypes.c_void_p)

        def times(v):
            out = still * v
            self.go(ctypes.c_int64(len(self.many)), ptr(self.start), ptr(self.many), ptr(self.room), *fixed[0], self.half, self.right, ptr(self.digit_l), ptr(self.digit_r),
                    ptr(self.odd_l), ptr(self.odd_r), ptr(self.power), m, ptr(ends), *fixed[1], ptr(mask_l), ptr(mask_r), ptr(v), ptr(out))
            return out
        times.tables = tables                           # the kernel reads them as long as this lives
        return times, still

    def level(self, s, price, closed, open_, close=1e-4, most=400, start=None, state=False):
        """The lowest level by Lanczos' way with three vectors. start: a state to begin with, else few ends drawn by lot. state: hand back the state as well."""
        times, still = self.acting(s, price, closed, open_)
        if start is None:
            rng = np.random.default_rng(5)
            start = np.exp(-still / 6) * (1 + .3 * rng.normal(size=self.N) + .3j * rng.normal(size=self.N))
        v = start / np.linalg.norm(start)
        old, a, b, all_ = None, [], [], []
        for k in range(most):
            if state:
                all_.append(v.astype(np.complex64))
            u = times(v)
            a.append(float(np.vdot(v, u).real))
            u -= a[-1] * v
            if old is not None:
                u -= b[-1] * old
            b.append(float(np.linalg.norm(u)))
            if k > 12 and k % 3 == 0 or close > 1e-3 and k > 2:
                w, x = np.linalg.eigh(np.diag(a) + np.diag(b[:-1], 1) + np.diag(b[:-1], -1))
                if b[-1] * abs(x[-1, 0]) < close:                                               # so far H psi is from E psi; the level is off by about the square of that
                    return (float(w[0]), sum(c * y for c, y in zip(x[:, 0], all_))) if state else float(w[0])
            u /= b[-1]
            old, v = v, u
        raise RuntimeError("no level found")

    def taken_over(self, small, v):
        """A state of the same net with fewer open pairs let in, as one of this box."""
        out = np.zeros(self.N, complex)
        for l in np.flatnonzero(small.many):
            out[self.start[l] + self.rank[self.room[l]][small.list[small.room[l]]]] = v[small.start[l]:small.start[l] + small.many[l]]
        return out


if __name__ == "__main__":
    if sys.argv[1] == "check":
        net = NETS["ports4"]()
        s = list(net.choices())[11]
        for way, most, more in (("--", 1, 0), ("++", 1, 0), ("+-", 1, 1), ("--", 2, 1)):
            a, b = Corners(net, way, most, more, mirror=-1 if way == "++" else 1), Box(net, way, most, more, mirror=-1 if way == "++" else 1)
            assert a.N == b.N
            print(f"net of four ports, four corners, {way}, at most {most} open, {more} electrons more, {b.N} states: {a.level(s, np.full(4, 3.), .5, 12.):.7f} and {b.level(s, 3., .5, 12.):.7f}", flush=True)
    else:
        name, most, way, mirror, more, signs = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
        net, rows = NETS[name](), []
        s = next(itertools.islice(net.choices(), int(signs), None)) if signs.isdigit() else tuple(1 if x == "+" else -1 for x in signs)
        boxes = {}
        for case in sys.argv[7:]:
            price, closed, open_, weight = map(float, (case + ":1").split(":")[:4])
            box = boxes[weight] = boxes.get(weight) or Box(net, way, most, more, weight, mirror)
            rows.append(dict(price=price, closed=closed, open=open_, weight=weight, level=box.level(s, price, closed, open_) / net.n))
            print(f"{name}, {way} {mirror:+d}, ring signs {''.join('+' if x > 0 else '-' for x in s)}, {more} electrons more, at most {most} open, {box.N} states: price {price:g}, "
                  f"closed {closed:g}, open {open_:g}, weight {weight:g}: {rows[-1]['level']:.6f} a corner", flush=True)
        save("pairbox_" + "_".join(sys.argv[1:]).replace(":", "-").replace("+", "p").replace("_--_", "_mm_").replace("_-p_", "_mp_").replace("_p-_", "_pm_") + ".json", rows)
