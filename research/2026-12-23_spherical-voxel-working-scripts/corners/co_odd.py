"""One corner of a sort of its own in a finished vacuum, with all pairs, and as a mean over all ways to close the voxel (question 157y, added after its test note)

Usage: co_odd.py check                                   against co_both.py, where every half unit is worked in full, and against free ends that exclude
       co_odd.py path net rule pairs closings asks workers [p3] way:degrees ...   the odd corner's level for its best axes, angle by angle. way: + or -, what two unlike ends count at that corner;
                                                         degrees: how far its ports are turned; rule: the plain rule of its four seams (co_both.RULES); pairs: at most so many at once, 0 for
                                                         all; closings: how many along each of the three directions, 0 for the one that suits the finished vacuum best;
                                                         p3: from the best axes that were found with at most three pairs
       co_odd.py deep net rule pairs closings workers p4 way:degrees ...   the same with more pairs, mounts left as they were found with at most four
       co_odd.py finished net pairs closings ...         the finished vacuum itself, closing by closing, all pairs (0) by hand; free: with the four seams of one corner free to change their signs two by
                                                         two, as they are in path
       co_odd.py some rule mixed sort pairs closings asks who start ...   Kelvin's voxel the other way round: the corners named in who are finished (0, 01 or - for none), all others plain, axes and signs
                                                         at their best for the mean. rule, mixed: the plain rule between plain corners and next to finished ones; sort: what a port may
                                                         add (co_both.py even); start: a number, by lot; p2: from the best that was found with at most two pairs, p2a, p2b: from the next ones; m0, m1 ...: from
                                                         co_both_hand.py product
       co_odd.py again file which closings ...           the mounts that a run of some left in file (0: the lowest, 1: the next), as they are, at other numbers of closings

Where every corner is finished its ends are free ends that exclude, and the half units only leave a sign on each seam. One odd corner spoils that at its own four seams and nowhere else. What
the half units at its four neighbors do can then be written as one half unit at the odd corner, turned by a third of a turn by every end that passes: two states instead of 32. So all pairs fit.
A closed voxel can be closed in many ways: each lattice step may count any phase. In a foam without end all of them are there at once, each as a wave of its own length, so the mean over them
stands for the wide foam, and the lowest one only for the small closed voxel.
Unit: a pair, 619 kJ at a voxel distance of 1e-31 m, 1,769 J at 3.5e-29 m. One kind of particle and its opposite, two spins, step 0.75, price 3.
"""
import ctypes
import itertools
import multiprocessing
import pathlib
import subprocess
import sys
import tempfile

import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh

from co_both import PRICE, STEP, Mixed, Mounts, best_signs, from_product, settle
from co_common import OUT, load, save
from co_five import free
from co_settle import SIGMA
from co_switch import closed, flip_rule, tables
from co_wind import places

CELL = np.array([(2, 2, 2), (4, 0, 0), (0, 4, 0)], float)          # steps from one of Kelvin's voxels to the next, lengths as in co_settle.kelvin

# a state: which places electrons have, which ones positrons have, as many of one as of the other; and what the half units at the odd corner do. One call for one seam and one sort of move, forward
# and back. flat: a seam that doesn't touch the odd corner only counts a number. G: how much of each forward move there is.
KERNEL = """
typedef float real;
typedef struct { real r, i; } cx;
#define MOVE(D) { \\
    const real *w = W + (odd ? 2 * D * D : 0); const cx *vo = v + (long)D * o, *vn = v + (long)D * m; \\
    if (!G && flat) { cx *to = out + (long)D * m, *fro = out + (long)D * o; real x = c * W[0], y = c * W[1]; \\
        for (int a = 0; a < D; a++) { \\
            to[a].r += x * vo[a].r - y * vo[a].i; to[a].i += x * vo[a].i + y * vo[a].r; fro[a].r += x * vn[a].r + y * vn[a].i; fro[a].i += x * vn[a].i - y * vn[a].r; } } \\
    else if (!G) { cx *to = out + (long)D * m, *fro = out + (long)D * o; \\
        for (int a = 0; a < D; a++) for (int b = 0; b < D; b++) { real x = c * w[2 * (a * D + b)], y = c * w[2 * (a * D + b) + 1]; \\
            to[a].r += x * vo[b].r - y * vo[b].i; to[a].i += x * vo[b].i + y * vo[b].r; fro[b].r += x * vn[a].r + y * vn[a].i; fro[b].i += x * vn[a].i - y * vn[a].r; } } \\
    else for (int a = 0; a < D; a++) for (int b = 0; b < D; b++) { double x = c * w[2 * (a * D + b)], y = c * w[2 * (a * D + b) + 1], p = x * vo[b].r - y * vo[b].i, q = x * vo[b].i + y * vo[b].r; \\
            G[0] += vn[a].r * p + vn[a].i * q; G[1] += vn[a].r * q - vn[a].i * p; } }
#define ANY(D) \\
static void any##D(int what, int moves, const int *old, const int *new, const signed char *sign, int more, const int *old2, const int *new2, const signed char *sign2, const int *many, const int *first, \\
         const int *size, const long *off, int most, int all, const signed char *lead, const unsigned char *odd1, const unsigned char *odd2, const real *W, int flat, const cx *v, cx *out, double *G) { \\
    if (what == 0) for (int j = 0; j < moves; j++) {           /* an electron moves, positrons stay */ \\
        int k = many[old[j]]; if (k > most) continue; \\
        long p = off[k] + (long)(old[j] - first[k]) * size[k], q = off[k] + (long)(new[j] - first[k]) * size[k]; real c = sign[j]; \\
        for (int x = 0; x < size[k]; x++) { long o = p + x, m = q + x; int odd = odd1[old[j]] ^ odd2[first[k] + x]; MOVE(D) } } \\
    if (what == 1) for (int e = 0; e < all; e++) {             /* a positron moves, electrons stay */ \\
        int k = many[e]; if (k > most) continue; \\
        long p = off[k] + (long)(e - first[k]) * size[k] - first[k]; \\
        for (int j = 0; j < moves; j++) if (many[old[j]] == k) { long o = p + old[j], m = p + new[j]; real c = sign[j] * lead[e]; int odd = odd1[e] ^ odd2[old[j]]; MOVE(D) } } \\
    if (what == 2) for (int i = 0; i < moves; i++) {           /* a pair comes: an electron by the first list, a positron by the second */ \\
        int k = many[old[i]]; if (k >= most) continue; \\
        long p = off[k] + (long)(old[i] - first[k]) * size[k] - first[k], q = off[k + 1] + (long)(new[i] - first[k + 1]) * size[k + 1] - first[k + 1]; \\
        for (int j = 0; j < more; j++) if (many[old2[j]] == k) { long o = p + old2[j], m = q + new2[j]; real c = sign[i] * sign2[j] * lead[old[i]]; int odd = odd1[old[i]] ^ odd2[old2[j]]; MOVE(D) } } }
ANY(1) ANY(2) ANY(4)
void seam(int D, int what, int moves, const int *old, const int *new, const signed char *sign, int more, const int *old2, const int *new2, const signed char *sign2, const int *many, const int *first,
          const int *size, const long *off, int most, int all, const signed char *lead, const unsigned char *odd1, const unsigned char *odd2, const real *W, int flat, const cx *v, cx *out, double *G) {
    (D == 1 ? any1 : D == 2 ? any2 : any4)(what, moves, old, new, sign, more, old2, new2, sign2, many, first, size, off, most, all, lead, odd1, odd2, W, flat, v, out, G);
}
"""


def built():
    where = pathlib.Path(tempfile.mkdtemp())
    (where / "odd.c").write_text(KERNEL)
    subprocess.run(["cc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", "-o", where / "odd.so", where / "odd.c"], check=True)
    return ctypes.CDLL(str(where / "odd.so"))


def turn(tip, x):
    return np.cos(x / 2) * np.eye(2) - 1j * np.sin(x / 2) * np.tensordot(tip, SIGMA, 1)


class Odd:
    """Corner 0 is odd and all others are finished. way: what two unlike ends count at corner 0. body: whether a half unit of its own sits there, to be turned. odd=False: corner 0 is finished, too.
    closings: a list of phases for each lattice step; the level is their mean."""
    lib = None

    def __init__(self, name, way=1, body=False, pairs=0, closings=None, odd=True):
        Odd.lib = Odd.lib or built()
        net, straight = closed(name)
        self.net, self.n, self.name, self.at, self.odd, self.body = net, net.n, name, places(net)[0], odd, body and odd
        self.X1, self.X2, self.T = tables(net.way, straight)
        self.waves = phases(net, closings)
        N, one = 2 * net.n, np.arange(1 << 2 * net.n)
        self.most, count = pairs or N, np.bitwise_count(one).astype(np.int32)
        self.order = one[np.lexsort((one, count))]       # places taken by one sort of end, sorted by how many
        self.place = np.argsort(self.order).astype(np.int32)
        self.many, self.size = count[self.order], np.bincount(count).astype(np.int32)
        self.first = np.r_[0, np.cumsum(self.size)].astype(np.int32)
        self.off = np.r_[0, np.cumsum(self.size.astype(np.int64)[:self.most + 1] ** 2)].astype(np.int64)
        self.rows, self.parts = int(self.off[-1]), (1 if not odd else 4 if self.body else 2)
        self.still = np.concatenate([np.full(int(s) ** 2, 2. * k * PRICE, np.float32) for k, s in enumerate(self.size[:self.most + 1])])[:, None]
        here = 3 if odd else 0                           # the bits of corner 0
        parity = lambda x: (np.bitwise_count(x) & 1).astype(np.int8)
        self.odd_at_0 = parity(self.order & here).astype(np.uint8)
        others, own = parity(self.order & ~here), parity(self.order & here)

        def sign(x, bit):
            """What an end of this sort counts for the ends of the same sort before it: at the odd corner only if two unlike ends count a minus there, elsewhere all but those at the odd corner."""
            return parity(x & ((1 << bit) - 1) & ~here) if not odd or bit > 1 else parity(x & ((1 << bit) - 1)) * np.int8(way < 0)

        def moves(gone, new):
            ok = np.ones(len(one), bool)
            for b in gone:
                ok &= one >> b & 1 == 1
            for b in new:
                ok &= one >> b & 1 == 0
            old = one[ok]
            now, minus = old, np.zeros(len(old), np.int8)
            for b in (*gone, *new):
                minus = minus ^ sign(now, b)
                now = now ^ (1 << b)
            return self.place[old], self.place[now], (1 - 2 * minus).astype(np.int8)
        self.jobs = []
        for e, (a, b) in enumerate(net.seams):
            mine = odd and 0 in (a, b)
            for l, k in itertools.product((0, 1), repeat=2):
                step, no = moves((2 * a + k,), (2 * b + l,)), tuple(np.zeros(0, t) for t in (np.int32, np.int32, np.int8))
                lead = (others if mine else 0 * others) ^ (own if mine and way < 0 else 0 * own)      # what a positron's move counts for the electrons, which stand before all positrons
                self.jobs.append((e, 0, l, k, 0, step, no, np.ones(len(one), np.int8)))
                self.jobs.append((e, 1, l, k, 1, step, no, (1 - 2 * lead).astype(np.int8)))
                for what, (c, d) in ((2, (a, b)), (3, (b, a))):                                       # the positron comes first, then the electron
                    lead = (others if not odd or d else own) if not odd or d or way < 0 else 0 * own
                    self.jobs.append((e, what, l, k, 2, moves((), (2 * c + l,)), moves((), (2 * d + k,)), (1 - 2 * lead).astype(np.int8)))

    def amps(self, s, U, V):
        return Mixed.amps(self, s, U, V)

    def turns(self, degrees):
        """What each sort of move does at the odd corner, by seam and by whether that corner was even or odd before."""
        x, out = np.radians(np.broadcast_to(degrees, self.n)[0]), []
        for (a, b), tip in zip(self.net.seams, self.net.tips):
            if not self.odd or 0 not in (a, b):
                W = [np.eye(self.parts) + 0j] * 2
            else:
                far = tip[0] if a == 0 else -tip[1]      # from the odd corner outward
                W = [(-1) ** p * np.kron(turn(far * w, 2 * np.pi / 3), turn(far * w, x)) if self.body else (-1) ** p * turn(far * w, 2 * np.pi / 3) for p, w in ((0, 1), (1, -1))]
            out.append(np.array([[W[0], W[1]]] * 4) * (1j * np.array([1, 1, -1 if not self.odd or 0 not in (a, b) else 1, 1]))[:, None, None, None])
        return out

    def run(self, amp, turns, v, out, G):
        ptr = lambda x: x.ctypes.data_as(ctypes.c_void_p)
        for e, kind, l, k, what, one, two, lead in self.jobs:
            c = 1. if amp is None else amp[e, kind, l, k]
            if c == 0:
                continue
            W = np.ascontiguousarray((turns[e][kind] * c).astype(np.complex64)).view(np.float32)
            self.lib.seam(self.parts, what, len(one[0]), *map(ptr, one), len(two[0]), *map(ptr, two), ptr(self.many), ptr(self.first), ptr(self.size), ptr(self.off), self.most, len(self.order),
                          ptr(lead), ptr(self.odd_at_0), ptr(self.odd_at_0), ptr(W), int(not self.odd or 0 not in self.net.seams[e]), ptr(v), ptr(out) if out is not None else None, ptr(G[e, kind, l, k]) if G is not None else None)

    def ground(self, amp, turns, first=None, close=1e-5):
        size, levels, states = self.rows * self.parts, [], []
        for i, z in enumerate(self.waves):
            def times(v):
                v = np.ascontiguousarray(v.reshape(self.rows, self.parts), np.complex64)
                out = np.ascontiguousarray(self.still * v, np.complex64)
                self.run(amp * z[:, :, None, None], turns, v, out, None)
                return out.ravel()
            if first is None:
                rng = np.random.default_rng(157)
                start = ((rng.normal(size=(self.rows, self.parts)) + 1j * rng.normal(size=(self.rows, self.parts))) / (1 + self.still) ** 2).ravel()
            else:
                start = first[i]
            E, x = eigsh(LinearOperator((size, size), times, dtype=np.complex64), k=1, which="SA", v0=start.astype(np.complex64), tol=close, ncv=12, maxiter=3000)
            levels.append(float(E[0])), states.append(x[:, 0])
        self.levels = levels
        return float(np.mean(levels)), states

    def seen(self, x, turns):
        out = np.zeros((len(self.net.seams), 4, 2, 2), complex)
        for v, z in zip(x, self.waves):
            G = np.zeros(out.shape + (2,))
            self.run(None, turns, np.ascontiguousarray(v.reshape(self.rows, self.parts), np.complex64), None, G)
            out += (G[..., 0] + 1j * G[..., 1]) * z[:, :, None, None]
        return out / len(self.waves)


class Waves(Mixed):
    """co_both.Mixed as a mean over ways to close Kelvin's voxel. For corners that are finished in ones and twos: in larger groups they could change how the voxel closes by themselves."""

    def __init__(self, way, part, pairs, closings):
        super().__init__("kelvin", way, part, pairs)
        self.waves = phases(self.net, closings)

    def ground(self, amp, turns, first=None, close=1e-5):
        got = [Mixed.ground(self, amp * z[:, :, None, None], turns, None if first is None else first[i], close) for i, z in enumerate(self.waves)]
        self.levels = [E for E, _ in got]
        return float(np.mean(self.levels)), [x for _, x in got]

    def seen(self, x, turns):
        return np.mean([Mixed.seen(self, v, turns) * z[:, :, None, None] for v, z in zip(x, self.waves)], 0)


def phases(net, closings):
    """What a crossing of each seam counts, by sort of move, if each lattice step counts one of these phases: an electron forward, a positron the other way."""
    if closings is None:
        return [np.ones((len(net.seams), 4), complex)]
    return [np.stack([z, z.conj(), z.conj(), z], 1) for z in np.exp(1j * np.asarray(closings) @ np.linalg.inv(CELL).T @ np.array(net.way, float).T)]


def grid(many, half=True):
    """Phases for the three lattice steps, evenly spread. One closing and its opposite are mirror images in time, so half of them do as long as no port adds a phase of its own."""
    if not many:
        return None
    all_, keep = np.array(list(itertools.product((np.arange(many) + .5) / many * 2 * np.pi, repeat=3))), []
    for k in all_:
        if not half or not any(np.allclose(np.exp(1j * (k + q)), 1) for q in keep):
            keep.append(k)
    return keep


def vacuum(name):
    """The seams' signs on which the finished vacuum lies lowest, as this program counts them."""
    return -np.array(flip_rule(*closed(name), PRICE)[1], float)


def exact(name):
    """All corners finished, all pairs, from free ends that exclude: the level, if one closing counts z at each seam and the seams in turned have the other sign."""
    (net, straight), g = closed(name), vacuum(name)
    straight = [np.eye(2)] * len(net.seams) if straight is None else straight

    def level(z, turned=()):
        signs = np.where(np.isin(np.arange(len(net.seams)), turned), g, -g)
        return net.n * free(net.n, [(a, b, v, U, s * x) for (a, b), v, U, s, x in zip(net.seams, net.way, straight, signs, z)], STEP, PRICE)
    return level


def finished(name, pairs, closings, loose=False):
    if pairs:
        t = Odd(name, -1, loose, pairs, grid(closings), loose)
        t.ground(Mounts(t, [], vacuum(name), 0).amps(), t.turns(120.))
        levels = t.levels
    else:
        net, level = closed(name)[0], exact(name)
        mine = [i for i, e in enumerate(net.seams) if 0 in e][:3 * loose]         # turning over all seams of a corner changes nothing, so three of the four do
        levels = [min(level(z[:, 0], [i for i, x in zip(mine, on) if x]) for on in itertools.product((0, 1), repeat=len(mine))) for z in phases(net, grid(closings))]
    E = float(np.mean(levels))
    print(f"{name}, all finished{', one corner free to change signs' * loose}, at most {pairs or 'all'} pairs, {closings or 'best'} closings: {E:.4f} in all, closing by closing {np.round(levels, 4).tolist()}", flush=True)
    return dict(net=name, pairs=pairs, closings=closings, free=loose, level=E, levels=levels)


def before(name, rule, pairs, closings, way, degrees):
    """The best mounts that were found with so many pairs, for the same closings if there are any."""
    old = min((x for f in OUT.glob(f"odd_path_{name}_{rule}_{pairs}_*.json") for x in load(f.name) if (x["way"], x["degrees"]) == (way, degrees)), key=lambda x: (x["closings"] != closings, x["level"]))
    frame = np.tile(np.stack([np.eye(2), 0 * np.eye(2)])[:, None, None], (1, closed(name)[0].n, 2, 1, 1))
    frame[:, 0] = old["frame"]
    return dict(signs=old["signs"], frame=frame, phase=np.zeros((frame.shape[1], 2, 4)))


def one_closing(job):
    """One closing, angle after angle, each from the last one's state, the mounts left as they were found with fewer pairs."""
    name, rule, pairs, closings, i, start, asked = job
    all_, x, out = grid(closings), None, []
    for way, degrees in asked:
        t, first = Odd(name, way, degrees > 0, pairs), before(name, rule, start[1:], closings, way, degrees)
        t.waves = phases(t.net, all_[i:i + 1] if all_ else None)
        x = x if x and len(x[0]) == t.rows * t.parts else None
        E, x = t.ground(Mounts(t, [0], first["signs"], first, "none", [rule if 0 in e else "q+" for e in t.net.seams]).amps(), t.turns(degrees), x, 1e-4)
        out.append(E)
    return out


def deep(name, rule, pairs, closings, crew, start, what):
    many, asked = len(grid(closings) or [0]), [(int(x.partition(":")[0] + "1"), float(x.partition(":")[2])) for x in what]
    with multiprocessing.get_context("fork").Pool(crew) as pool:
        E = np.array(pool.map(one_closing, [(name, rule, pairs, closings, i, start, asked) for i in range(many)], chunksize=1))
    for (way, degrees), e in zip(asked, E.T):
        print(f"{name}, {way:+d}, {degrees:g} degrees, rule {rule}, at most {pairs or 'all'} pairs, {closings or 'best'} closings, mounts from {start}: {e.mean():.4f} in all, closing by closing {np.round(e, 4).tolist()}", flush=True)
    return [dict(net=name, rule=rule, pairs=pairs, closings=closings, way=way, degrees=degrees, level=float(e.mean()), levels=e.tolist(), start=start) for (way, degrees), e in zip(asked, E.T)]


def odd_corner(job):
    """The odd corner's level for its best axes. The signs of the seams between finished corners stay as they are."""
    name, rule, pairs, closings, asks, way, degrees, starts = job
    t, s, best = Odd(name, way, degrees > 0, pairs, grid(closings)), vacuum(name), None
    mine = np.array([0 in e for e in t.net.seams])
    if starts[0] == "p":                                # from the best one that was found with fewer pairs
        starts = (before(name, rule, starts[1:], closings, way, degrees),)
        s = np.array(starts[0]["signs"])
    for start in starts:
        hands = [s, np.where(np.arange(len(s)) == np.argmax(mine), -s, s)] if degrees and start == 0 else [s]                # with nothing turned both hands are alike
        for g in hands:
            E, m, _, slope, asked = settle(t, degrees, [0], g, start, asks=asks, sort="none", rules=[rule if x else "q+" for x in mine])
            assert (m.s == s)[~mine].all()
            if best is None or E < best["level"]:
                best = dict(net=name, rule=rule, pairs=pairs, closings=closings, way=way, degrees=degrees, level=E, levels=list(t.levels), slope=slope, asked=asked, start=start if isinstance(start, int) else "before", signs=m.s.tolist(),
                            frame=np.stack([m.frame[0].real, m.frame[0].imag]).tolist())
    print(f"{name}, {way:+d}, {degrees:g} degrees, rule {rule}, at most {pairs or 'all'} pairs, {closings or 'best'} closings: {best['level']:.4f} in all ({min(best['levels']):.4f} to {max(best['levels']):.4f}), "
          f"steepest slope left {best['slope']:.1e}, start {best['start']}", flush=True)
    return best


def in_full(job):
    """One odd corner, at most two pairs. co_both.Mixed works every half unit in full, and there the seams' signs settle by themselves; here both hands of the odd corner are tried."""
    name, way, degrees = job
    net, got = closed(name)[0], []
    t = Mixed(name, [way] + [-1] * (net.n - 1), [degrees > 0] + [True] * (net.n - 1), 2)
    full = t.ground(Mounts(t, [], best_signs(name), 0).amps(), t.turns(np.r_[degrees, np.full(net.n - 1, 120.)]))[0]
    t = Odd(name, way, degrees > 0, 2)
    hand = np.where(np.arange(len(net.seams)) == [0 in e for e in net.seams].index(True), -1, 1)
    for s in (vacuum(name), vacuum(name) * hand):
        m, turns = Mounts(t, [], s, 0), t.turns(degrees)
        E, x = t.ground(m.amps(), turns)
        got.append((E, (abs(x[0].reshape(t.rows, t.parts)) ** 2 * t.still).sum() + m.energy(t.seen(x, turns)).sum()))
    E, parts = min(got)
    assert abs(E - full) < 1e-4 and abs(E - parts) < 1e-4, (job, full, got)
    return f"{name}, {way:+d}, {degrees:g} degrees, at most 2 pairs: {E:.5f}, with every half unit in full {full:.5f}, what the ends cost and the moves bring {parts:.5f}"


def all_finished(job):
    """All corners finished, all pairs, one way to close the voxel: free ends that exclude."""
    name, closing = job
    t = Odd(name, odd=False, closings=closing and [closing])
    E, by_hand = t.ground(Mounts(t, [], vacuum(name), 0).amps(), t.turns(0.))[0], exact(name)(t.waves[0][:, 0])
    assert abs(E - by_hand) < 1e-4, (job, E, by_hand)
    return f"{name}, all finished, all pairs, closing {closing or 'the best one'}: {E:.5f}, free ends that exclude {by_hand:.5f}"


def closing_on_ports(sort):
    """All corners plain, mounts by lot, at most two pairs: one way to close Kelvin's voxel, once as waves and once by co_both.Mixed on the closed voxel with the same phases on its ports."""
    k, turns = (.7, 1.9, -2.6), np.zeros(6)
    t, u = Waves([1] * 6, [False] * 6, 2, [k]), Mixed("kelvin", [1] * 6, [False] * 6, 2)
    m, v = (Mounts(x, list(range(6)), vacuum("kelvin"), 5, sort) for x in (t, u))
    for (c, port), z in zip(u.at[:, 1], t.waves[0][:, 0]):
        v.phase[c, :, port] *= np.array([z, z.conj()])
    E, ports = t.ground(m.amps(), t.turns(turns))[0], u.ground(v.amps(), u.turns(turns))[0]
    assert abs(E - ports) < 1e-4, (sort, E, ports)
    return f"kelvin, all plain, ports add {sort}, at most 2 pairs, one closing: {E:.5f} as waves, {ports:.5f} with the closing's phases on the ports"


def check(crew=3):
    with multiprocessing.get_context("fork").Pool(crew) as pool:
        jobs = [pool.apply_async(all_finished, (x,)) for x in (("kelvin", (.7, 1.9, -2.6)), ("whole", None))]
        jobs += [pool.apply_async(in_full, ((name, way, degrees),)) for name in ("kelvin", "whole") for way, degrees in ((1, 0.), (-1, 0.), (1, 50.), (-1, 50.), (-1, 120.))]
        jobs += [pool.apply_async(closing_on_ports, (x,)) for x in ("any", "signs")]
        for x in jobs:
            print(x.get(), flush=True)


def partly(rule, mixed, sort, pairs, closings, who):
    """Kelvin's voxel with these corners finished and the others plain: its table, which corners are finished, how far their ports are turned, and the plain rule seam by seam."""
    part = [str(c) in who for c in range(6)]
    t = Waves([-1 if p else 1 for p in part], part, pairs, grid(closings, sort in ("none", "signs")))
    return t, part, np.where(part, 120., 0.), ["q+" if part[a] and part[b] else mixed if part[a] or part[b] else rule for a, b in t.net.seams]


def again(file, which, more):
    """The mounts that a run of some found, left as they are, at other numbers of closings: does the mean hang on how finely they are spread?"""
    old, out = sorted(load(file), key=lambda x: x["level"])[which], []
    for closings in more:
        t, _, degrees, rules = partly(*(old[k] for k in ("rule", "mixed", "sort", "pairs")), closings, old["who"])
        E, _ = t.ground(Mounts(t, [], np.array(old["signs"]), old, old["sort"], rules).amps(), t.turns(degrees))
        out.append(dict(file=file, which=which, closings=closings, level=E, levels=t.levels))
        print(f"{file}, number {which} from below: {old['level']:.4f} with {old['closings']} closings; the same mounts with {closings}: {E:.4f} ({min(t.levels):.4f} to {max(t.levels):.4f})", flush=True)
    return out


def some(rule, mixed, sort, pairs, closings, asks, who, starts):
    """Some corners finished, the others plain, on Kelvin's voxel."""
    (t, part, degrees, rules), out = partly(rule, mixed, sort, pairs, closings, who), []
    for start in starts:
        if start[0] == "p":
            old = sorted((x for f in OUT.glob(f"odd_some_{rule}_{mixed}_{sort}_{start[1]}_{closings}_*_{who}_*.json") for x in load(f.name)), key=lambda x: x["level"])
            old = [x for i, x in enumerate(old) if not i or x["level"] > old[i - 1]["level"] + 5e-4]              # those that lie alike are one
            first = old["ab".find(start[2:]) + 1 if start[2:] else 0]
            s = np.array(first["signs"])
        elif start[0] == "m":
            first = from_product(sort + (rule != "q+") * f".{rule}", start)
            s = np.array(first["signs"])
        else:
            first = int(start)
            s = np.random.default_rng([157, 61, first]).choice([1., -1.], len(t.net.seams))
        E, m, _, slope, asked = settle(t, degrees, [c for c in range(6) if not part[c]], s, first, rounds=10, asks=asks, sort=sort, rules=rules)
        out.append(dict(rule=rule, mixed=mixed, sort=sort, pairs=pairs, closings=closings, who=who, start=start, level=E, levels=t.levels, slope=slope, asked=asked, signs=m.s.tolist(),
                        frame=np.stack([m.frame.real, m.frame.imag]).tolist(), phase=np.angle(m.phase).tolist()))
        print(f"kelvin, {closings} closings, corners {who} finished, the others plain, rule {rule}, next to finished ones {mixed}, ports may add {sort}, at most {pairs or 'all'} pairs, start {start}: {E:.4f} in all "
              f"({min(t.levels):.4f} to {max(t.levels):.4f}), steepest slope left {slope:.1e}", flush=True)
    return out


if __name__ == "__main__":
    what, arg = sys.argv[1], sys.argv[2:]
    if what == "check":
        check()
    elif what == "finished":
        loose = arg[-1] == "free"
        save(f"odd_{'_'.join(sys.argv[1:])}.json", [finished(arg[0], int(arg[1]), int(c), loose) for c in arg[2:len(arg) - loose]])
    elif what == "deep":
        save(f"odd_{'_'.join(sys.argv[1:])}.json".replace(":", ""), deep(arg[0], arg[1], *map(int, arg[2:5]), arg[5], arg[6:]))
    elif what == "again":
        save(f"odd_again_{pathlib.Path(arg[0]).stem}_{'_'.join(arg[1:])}.json", again(arg[0], int(arg[1]), [int(c) for c in arg[2:]]))
    elif what == "some":
        save(f"odd_{'_'.join(sys.argv[1:])}.json", some(*arg[:3], *map(int, arg[3:6]), arg[6], arg[7:]))
    elif what == "path":
        (name, rule), (pairs, closings, asks, crew), starts = arg[:2], map(int, arg[2:6]), (0, 1, 2)
        if arg[6][0] == "p":
            starts = arg.pop(6)
        jobs = [(name, rule, pairs, closings, asks, int(x.partition(":")[0] + "1"), float(x.partition(":")[2]), starts) for x in arg[6:]]
        with multiprocessing.get_context("fork").Pool(crew) as pool:
            save(f"odd_{'_'.join(['path', *arg[:4], *arg[6:]])}.json".replace(":", ""), pool.map(odd_corner, jobs, chunksize=1))
