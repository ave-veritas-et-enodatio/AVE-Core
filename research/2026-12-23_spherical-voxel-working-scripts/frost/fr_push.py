"""One and the same stuff in voxels and gaps, and in every gap a new voxel that keeps starting and pushes. What stresses does that leave, and do lines then break on
one side of the voxels' surface only, with one light electron? Everything at rest; nothing is stepped in time.

Usage: fr_push.py <command> [arguments] <folder for the output>
  stress <m>                    pull and push in a block of eight voxels and eight gaps, for like and unlike stuff (Q445, Q446)
  window                        the costs at which waves without weight come in one even medium
  push <m> <keep> <q> <reach>   levels at the middle for a push q that all gaps share (Q447)
  other <m> <how> <q> <reach>   the same if an end feels the pull in another way; how: line, moves, all, uneven (Q448)
  gaps <m> <drawing>            eight gaps that push by unequal amounts (Q449)
  room <media> <part>           how much push random plain media can take (Q450)
  shield <m> <x>                what a push of x v/R leaves of a small extra cost in the electron's weight (Q451)
  strength                      pressures in pascals (Q452)
  zone <m> <q> <part> <of>      the lowest level at the other places of a grid of 4 x 4 x 4 (added after)
  shift <m>                     what is stored if voxels and gaps are arranged in another way, at equal shares (added after)
  bend                          the share of Q451 worked from how far an extra cost moves the wave off the surface (added after)
  ends                          pairs of ends that stand on a grain of one even medium, pulled and pushed (added after)
  check <m>                     this script against the earlier one, and one number worked in two ways
m is twice the number of grains in a voxel radius. keep: full (all 24 ways to stand) or short (the four lowest).
Energies are in units of D/3 = v, lengths in grains, levels on the net also in v/R.

A gap would like to be larger by the same fraction in every direction and is held back. Stresses are worked with displacements at the corners of the grains and
strains at their middles, by conjugate gradients on the energy; the medium as a whole carries no load. The ends of lines are those of ../single/sg_ends.py."""
import itertools, json, math, os, sys
import numpy as np
import scipy.fft as fft
import scipy.sparse as sp
from scipy.sparse.linalg import LinearOperator, eigsh

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "single"))
import sg_ends as sg

SIZE, SHAPE = 5 / 3, 1.0                                                                          # stiffness against a change of size and against a change of shape
PULL = lambda size, shape: 12 * size * shape / (3 * size + 4 * shape)                             # pull for each unit of missing swelling, by the theorem
PLAIN = sg.PLAIN


# ---------------------------------------------------------------- stresses

def slopes(n, how):
    """The differences along three axes for each wave of a block of n^3 grains. corner: displacements at the corners of a grain; smooth: the true slopes of each wave."""
    w = [2 * math.pi * fft.fftfreq(n), 2 * math.pi * fft.fftfreq(n), 2 * math.pi * fft.rfftfreq(n)]
    if how == "smooth":
        w = [np.where(abs(abs(x) - math.pi) < 1e-9, 0, x) for x in w]                             # the shortest wave has no slope of its own at the grains
        return 1j * np.stack(np.meshgrid(*w, indexing="ij"))
    z = np.meshgrid(*[np.exp(1j * x) for x in w], indexing="ij")
    return np.stack([(z[a] - 1) * (z[(a + 1) % 3] + 1) * (z[(a + 2) % 3] + 1) / 4 for a in range(3)])


def stresses(size, stretch, slide, swell, how="corner", tol=1e-9):
    """Stresses xx, yy, zz, yz, xz, xy at every grain of a block that repeats and carries no load. size: stiffness against a change of size; stretch and slide: against the
    two kinds of change of shape of a cubic crystal, equal in a stuff alike in all directions; swell: the fraction by which each grain would like to be larger."""
    n = swell.shape[0]
    size, stretch, slide = [np.broadcast_to(np.asarray(x, float), swell.shape) for x in (size, stretch, slide)]
    D = slopes(n, how)
    k2 = (abs(D) ** 2).sum(0)
    live = k2 > 1e-12
    k2 = np.where(live, k2, 1)
    count = np.full(k2.shape, 2.0)                                                                # a wave and its opposite are kept once
    count[..., 0] = count[..., -1] = 1.0
    B0, G0 = float(size.mean()), float((2 * stretch + 3 * slide).mean() / 5)                      # an even stuff to start each step from
    share = (B0 + G0 / 3) / (B0 + 4 * G0 / 3)
    pairs = [(0, 0), (1, 1), (2, 2), (1, 2), (0, 2), (0, 1)]
    twice = np.array([1, 1, 1, 2, 2, 2.0])

    def law(e):
        t = e[0] + e[1] + e[2]
        return np.stack([size * t + 2 * stretch * (e[i] - t / 3) for i in range(3)] + [2 * slide * e[i] for i in (3, 4, 5)])

    def strain(u, E):
        return fft.irfftn(np.stack([(D[i] * u[j] + D[j] * u[i]) / 2 for i, j in pairs]), s=(n,) * 3, axes=(1, 2, 3)) + E[:, None, None, None]

    def force(s):
        h = dict(zip(pairs, fft.rfftn(s, axes=(1, 2, 3))))
        return np.stack([sum(D[i].conj() * h[min(i, j), max(i, j)] for i in range(3)) for j in range(3)]), s.mean((1, 2, 3))

    def eased(f):
        """What an even stuff does under this force and this mean stress."""
        u = (f[0] - share * D.conj() * (D * f[0]).sum(0) / k2) / (G0 * k2) * live
        t = f[1][:3].mean()
        return u, np.concatenate([(f[1][:3] - t) / (2 * G0) + t / (3 * B0), f[1][3:] / (2 * G0)])

    inner = lambda a, b: float((count * (a[0].conj() * b[0]).real).sum() / n ** 6 + (twice * a[1] * b[1]).sum())
    free = np.stack([3 * size * swell] * 3 + [0 * swell] * 3)                                     # the stress if nothing gave way, with the sign changed
    r = force(free)
    x = (np.zeros_like(r[0]), np.zeros(6))
    z = eased(r)
    p, rz = z, inner(r, z)
    first = rz
    for turns in range(1, 4001):
        q = force(law(strain(*p)))
        a = rz / inner(p, q)
        x = (x[0] + a * p[0], x[1] + a * p[1])
        r = (r[0] - a * q[0], r[1] - a * q[1])
        z = eased(r)
        new = inner(r, z)
        if new < tol ** 2 * first:
            break
        p = (z[0] + new / rz * p[0], z[1] + new / rz * p[1])
        rz = new
    else:
        raise RuntimeError("the stresses did not settle", new / first)
    s = law(strain(*x)) - free
    return s, turns


pull_of = lambda s: (s[0] + s[1] + s[2]) / 3


class Block:
    """Eight voxels and eight gaps: (2m)^3 grains. `inside` is plus one in voxels and minus one in gaps, evenly over one grain at the surface."""

    def __init__(self, m):
        self.m, self.n, self.one = m, 2 * m, sg.grain_points(m)
        self.at = np.stack(np.meshgrid(*[np.arange(2 * m)] * 3, indexing="ij"), -1).reshape(-1, 3)
        self.back = self.one.index(self.at)                                                       # which grain of the smallest repeat each grain is
        self.inside = self.whole(-self.one.state(0.0)[0])
        half = m // 2
        near = [np.array(c) + s for s, some in ((0, ((m, 0, 0), (0, m, 0), (0, 0, m), (m, m, m))), (half, ((0, 0, 0), (0, m, m), (m, 0, m), (m, m, 0)))) for c in some]
        assert np.allclose([self.one.F[self.one.index(c[None])[0]] for c in near], -1)
        way = np.array([(self.at - c + m) % (2 * m) - m for c in near])                           # from the middle of each gap to each grain
        far = (way ** 2).sum(2)
        apart = np.sqrt(((((np.array(near)[:, None] - np.array(near)[None]) + m) % (2 * m) - m) ** 2).sum(2)) + np.eye(8)
        over = np.array([np.min([(far[i] - far[j]) / 2 / apart[i, j] for i in range(8) if i != j], axis=0) for j in range(8)])
        near_by = np.clip(0.5 + over, 0, 1)                                                       # how far a grain lies on this gap's side of the planes halfway to the others
        self.gap = (near_by / near_by.sum(0)).reshape(8, *self.inside.shape)                      # which gap a grain belongs to, changing evenly over one grain

    def whole(self, x):
        """Numbers on the smallest repeat, written on the block."""
        return x[self.back].reshape((self.n,) * 3)

    def small(self, x):
        """Numbers on the block that repeat with the smallest repeat, read back on it."""
        return x[tuple(self.one.n.T)]

    def core(self, share):
        return self.whole(-self.one.state(self.one.at_share(share))[0])

    def swell(self, amounts=(1,) * 8):
        return (1 - self.inside) / 2 * np.tensordot(np.array(amounts, float), self.gap, 1)


def amounts(drawing):
    """Eight pushes drawn evenly between nought and a greatest one, then scaled to a mean of one."""
    a = np.random.default_rng([20261225, 45, drawing]).uniform(0, 1, 8)
    return a / a.mean()


def stuffs(b):
    """The unlike stuffs of Q446: stiffnesses in units of the voxels' stiffness against a change of shape."""
    v, g = (1 + b.inside) / 2, (1 - b.inside) / 2
    one = lambda gap_size, gap_shape: (SIZE * (v + gap_size * g), SHAPE * (v + gap_shape * g), SHAPE * (v + gap_shape * g))
    out = {"gaps 10 times softer": one(0.1, 0.1), "gaps 10 times stiffer": one(10, 10), "gaps that hardly resist a change of shape": one(1, 1e-3)}
    for ratio in (0.4, 2.5):
        out["cubic crystal, %g to 1" % ratio] = (SIZE, SHAPE / math.sqrt(ratio), SHAPE * math.sqrt(ratio))
    skin = (1 - b.core(0.2)) / 2
    out["hollow voxels"] = (SIZE * skin, SHAPE * skin, SHAPE * skin)
    return out


def told(b, s, hollow=False):
    """What the stresses are like at the grains that the surface does not cut."""
    p = pull_of(s)
    uncut = b.inside > 1 - 1e-9
    if hollow:
        uncut &= b.core(0.2) < -1 + 1e-9
    v, g = p[uncut], p[b.inside < -1 + 1e-9]
    side = np.stack([s[i] - p for i in range(3)] + [s[i] * math.sqrt(2) for i in (3, 4, 5)])
    return {"mean pull in voxels": float(v.mean()), "least and greatest there": [float(v.min()), float(v.max())], "share of the voxels' grains that are pulled": float((v > 0).mean()),
            "spread there over its mean": float(v.std() / abs(v.mean())), "mean push in gaps": float(-g.mean()), "share of the gaps' grains that are pushed": float((g < 0).mean()),
            "spread in the gaps over its mean": float(g.std() / abs(g.mean())), "directed part in the voxels over the mean pull": float(np.sqrt((side ** 2).sum(0)[uncut].mean()) / abs(v.mean())),
            "mean stress of the whole over the mean pull": float(abs(s.mean((1, 2, 3))).max() / abs(v.mean())), "grains counted": int(uncut.sum())}


def run_stress(m, folder):
    b = Block(m)
    out = {"grains to a voxel radius": m / 2, "share of the voxels": float((1 + b.inside.mean()) / 2), "by the theorem, pull with all gaps alike": PULL(SIZE, SHAPE) / 2}
    layers = np.arange(b.n) < m                                                                   # a check with an exact answer: flat layers, one kind ten times stiffer
    stiff = np.broadcast_to(np.where(layers, 1.0, 10.0), (b.n,) * 3)
    s, _ = stresses(SIZE * stiff, SHAPE * stiff, SHAPE * stiff, np.broadcast_to(np.where(layers, 0.0, 1.0), (b.n,) * 3))
    want = PULL(SIZE, SHAPE) * np.array([10 / 11, -10 / 11])
    out["flat layers against the exact answer, worst miss"] = float(max(abs(pull_of(s)[..., :m] - want[0]).max(), abs(pull_of(s)[..., m:] - want[1]).max()))
    like = {}
    for how in ("smooth", "corner"):
        for name, swell in [("all gaps alike", b.swell())] + ([("unequal gaps, drawing %d" % i, b.swell(amounts(i))) for i in range(3)] if how == "smooth" else []):
            s, turns = stresses(SIZE, SHAPE, SHAPE, swell, how)
            p, law = pull_of(s), PULL(SIZE, SHAPE) * (swell.mean() - swell)
            like[name + ("" if how == "smooth" else ", worked as for unlike stuff")] = dict(told(b, s), **{
                "worst miss of the voxels' pull from its mean, over the mean": float(abs(p[b.inside > 1 - 1e-9] / p[b.inside > 1 - 1e-9].mean() - 1).max()),
                "worst miss from the theorem at any grain, over the mean pull": float(abs(p - law).max() / law.max()),
                "stored energy over the theorem's": float(-(p * swell).mean() / (PULL(SIZE, SHAPE) * ((swell ** 2).mean() - swell.mean() ** 2)))})
    s, _ = stresses(SIZE, SHAPE / 1000, SHAPE / 1000, b.swell(), "smooth")
    like["a thousandth of the stiffness against changes of shape"] = told(b, s)
    out["one stuff"] = like
    unlike = {}
    for name, stuff in stuffs(b).items():
        s, turns = stresses(*stuff, b.swell())
        unlike[name] = dict(told(b, s, name == "hollow voxels"), turns=turns)
    out["unlike stuff"] = unlike
    save(folder, "stress_%d" % m, out)


def halved(h):
    """Plus one where a smooth field is high and minus one where it is low, half of the block each, evenly over one grain between."""
    n = h.shape[0]
    grade = np.sqrt(sum(fft.irfftn(d * fft.rfftn(h), s=(n,) * 3) ** 2 for d in slopes(n, "smooth")))
    cut = lambda c: np.clip(2 * (h - c) / np.maximum(grade, 1e-9 * grade.max()), -1, 1)
    lo, hi = h.min(), h.max()
    for _ in range(60):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if cut(c).mean() > 0 else (lo, c)
    return cut(c)


def run_shift(m, folder):
    """The net, flat layers, and three heaps with neither order nor pattern, made from noise that is even over about half a voxel radius."""
    b, n, out = Block(m), 2 * m, {}
    x = 2 * math.pi * np.arange(n) / n
    kinds = {"the net": b.inside, "flat layers": halved(np.broadcast_to(np.cos(x)[:, None, None], (n,) * 3).copy())}
    w = 2 * math.pi * fft.fftfreq(n)
    k2 = w[:, None, None] ** 2 + w[None, :, None] ** 2 + w[None, None, :n // 2 + 1] ** 2
    for i in range(3):
        noise = fft.rfftn(np.random.default_rng([20261225, 46, i]).normal(size=(n,) * 3)) * np.exp(-k2 * (m / 4) ** 2 / 2)
        noise[0, 0, 0] = 0
        kinds["heap %d" % i] = halved(fft.irfftn(noise, s=(n,) * 3))
    for name, inside in kinds.items():
        swell = (1 - inside) / 2
        spread = float((swell ** 2).mean() - swell.mean() ** 2)
        row = {"share of the voxels": float((1 + inside.mean()) / 2)}
        for stuff, soft in (("one stuff", 1.0), ("gaps 10 times softer", 0.1), ("gaps 10 times stiffer", 10.0)):
            part = (1 + inside) / 2 + soft * (1 - inside) / 2
            s, _ = stresses(SIZE * part, SHAPE * part, SHAPE * part, swell)
            p = pull_of(s)
            row[stuff] = {"stored energy": float(-1.5 * (p * swell).mean()), "over the theorem's for one stuff": float(-(p * swell).mean() / (PULL(SIZE, SHAPE) * spread)),
                          "mean pull in voxels, and its spread over the mean": [float(p[inside > 1 - 1e-9].mean()), float(p[inside > 1 - 1e-9].std() / p[inside > 1 - 1e-9].mean())]}
        out[name] = row
    save(folder, "shift_%d" % m, out)


# ---------------------------------------------------------------- the net

class Pushed(sg.Net):
    """The net of the step on one light electron, with the cost without pair-making entered place by place, counted from an end at rest. `cost` may hold three rows, one
    for each axis along which an end's line can leave. `strength` changes every move, and `pairs` the making of pairs, by a factor of its own at every grain."""

    def __init__(self, m, medium=PLAIN, keep="full", block=None):
        super().__init__(m, dict(medium), keep)
        self.zero = sg.bottom(self.medium)
        self.wide = sg.pieces(self.medium, keep)
        self.keep = keep
        if block is not None:                                                                     # eight voxels and eight gaps instead of the smallest repeat
            n, at = block.n, block.at
            place = lambda x: (x[:, 0] % n * n + x[:, 1] % n) * n + x[:, 2] % n
            self.s = type("Eight", (), {})()
            self.s.N, self.s.n = n ** 3, at
            self.s.step = [sp.csr_matrix((np.ones(n ** 3), (np.arange(n ** 3), place(at + e))), (n ** 3,) * 2) for e in np.eye(3, dtype=int)]
            self.trades = False

    def halves(self, wide):
        x = self.down.conj().T @ wide @ self.up
        return sp.csr_matrix(np.where(abs(x) < 1e-12, 0, x))

    def lines(self):
        """The charge, split by the axis along which an end's line leaves."""
        along = np.array([abs(R[:, 2]) for R in sg.TURNS])
        out = []
        for a in range(3):
            c = np.kron(np.diag([1, -1]), np.diag(along[:, a].astype(float)))
            if self.keep == "short":
                W = np.kron(np.eye(2), sg.FOUR)
                c = W.conj().T @ c @ W
            assert max(abs(self.up.conj().T @ c @ self.up).max(), abs(self.down.conj().T @ c @ self.down).max()) < 1e-9
            out.append(self.halves(c))
        return out

    def rate(self, cost, k=(0, 0, 0), strength=None, pairs=None):
        N = self.s.N
        cost = np.asarray(cost) + self.zero
        if cost.ndim == 2:
            out = sum(sp.kron(sp.diags(c), q) for c, q in zip(cost, self.lines()))
        else:
            out = sp.kron(sp.diags(np.broadcast_to(cost, N)), self.charge)
        n = len(self.wide[(0, 0, 0)]) // 2
        made = np.kron([[0, 1], [1, 0]], np.ones((n, n)))                                         # the entries that make or take away a pair
        for part, factor in (((1 - made), strength), (made, pairs)):
            f = np.ones(N) if factor is None else np.asarray(factor)
            B = {d: self.halves(b * part) for d, b in self.wide.items()}
            out = out + sp.kron(sp.diags(f), B[(0, 0, 0)])
            for a in range(3):
                d = tuple(int(i == a) for i in range(3))
                hop = self.s.step[a].T * np.exp(-1j * k[a])
                hop = (sp.diags(f) @ hop + hop @ sp.diags(f)) / 2
                out = out + sp.kron(hop, B[d]) + sp.kron(hop.conj().T, B[tuple(-x for x in d)])
        out = sp.csr_matrix(out)
        out.eliminate_zeros()
        return out

    def middle(self, reach, *how, block=12):
        """All levels within `reach` (in v/R) of nought at the middle, with their sign under turning inside out; each stands for one level up and one down. `block` is how many
        waves are followed at once; it is doubled when more than that turn up."""
        K = sp.csr_matrix(sp.kron(self.places, sp.csr_matrix(self.mirror)) @ self.rate(*how))
        K.eliminate_zeros()
        assert abs(K - K.conj().T).max() < 1e-6
        K = (K + K.conj().T) / 2
        e, miss = sg.within(K, K, K, reach / self.R, block)
        return e * self.R, miss * self.R


def just_nothing(medium=PLAIN, keep="full"):
    """The cost without pair-making at which a lightest end at rest costs nothing."""
    return float(sg.crossings(sg.pieces(dict(medium), keep), sg.SPOTS["at rest"], sg.bottom(medium))[0])


def counted(e, reach, near=0.5):
    """How many levels lie near nought, and where the next one is."""
    a = np.sort(abs(np.asarray(e)))
    return {"looked within, in v/R": reach, "levels there in v/R, each up and down": [float(x) for x in e], "levels within %g v/R, up and down together" % near: int(2 * (a < near).sum()),
            "levels within 1 v/R, up and down together": int(2 * (a < 1).sum()), "next one in v/R": float(min(a[a >= near], default=reach)), "electron's weight in v/R": float(a[0]) if len(a) else None}


def run_window(folder):
    """The first cost, as it falls, at which a weightless wave comes at each of the four kinds of place, and the whole number of waves on the way down."""
    out = {}
    for keep in ("full", "short"):
        blocks = sg.pieces(PLAIN, keep)
        first = {name: float(sg.crossings(blocks, spot, sg.bottom(PLAIN))[0]) for name, spot in sg.SPOTS.items()}
        top = first["at rest"]
        out[keep] = {"cost without pair-making at the first crossing": first, "room for the push": top - max(v for k, v in first.items() if k != "at rest"),
                     "whole number at pushes of": {("%g" % q): whole_number(blocks, top - q + sg.bottom(PLAIN)) for q in (-4.5, -0.6, -0.2, 0.2, 0.6, 1.2, 2.4, 3.0, 4.5)}}
    save(folder, "window", out)


def run_push(m, keep, q, reach, folder):
    net = Pushed(m, PLAIN, keep)
    inside = -net.s.state(0.0)[0]
    e, miss = net.middle(reach, just_nothing(keep=keep) - q * inside, block=24 if q > 3.2 else 12)         # many waves are to be expected past the room of the push
    save(folder, "push_%d_%s_%s" % (m, keep, name_of(q)), dict({"radius in grains": net.R, "push": q, "push in v/R": q * net.R, "miss": miss}, **counted(e, reach)))


def run_other(m, how, q, reach, folder):
    net, b = Pushed(m, PLAIN, "full"), Block(m)
    zero, inside, more = just_nothing(), -net.s.state(0.0)[0], {}
    if how == "line":                                                                             # only the stress along the way an end's line leaves
        s, _ = stresses(SIZE, SHAPE, SHAPE, b.swell(), "smooth")
        unit = pull_of(s)[b.inside > 1 - 1e-9].mean()
        rows = np.stack([b.small(s[i]) for i in range(3)]) / unit
        more["stress along a line over the mean pull: least and greatest in voxels, least and greatest in gaps"] = [float(f(rows[:, cut])) for cut in (inside > 1 - 1e-9, inside < -1 + 1e-9) for f in (np.min, np.max)]
        given = (zero - q * even(net, rows),)
    elif how == "moves":                                                                          # q is then the change of every strength in parts of one, pair-making as well
        given = (np.full(net.s.N, zero), (0, 0, 0), 1 + q * inside, 1 + q * inside)
        more["what it takes off the cost of an end in voxels"] = q * sg.bottom(PLAIN)
    elif how == "all":                                                                            # the same, with the making of pairs left as it is
        given = (np.full(net.s.N, zero), (0, 0, 0), 1 + q * inside)
        more["what it takes off the cost of an end in voxels"] = q * sg.bottom(PLAIN)
    else:                                                                                         # the most uneven pull among the stuffs with whole voxels
        worst = {}
        for name, stuff in stuffs(b).items():
            if name != "hollow voxels":
                s, _ = stresses(*stuff, b.swell())
                worst[name] = (told(b, s)["spread there over its mean"], pull_of(s) / told(b, s)["mean pull in voxels"])
        name = max(worst, key=lambda x: worst[x][0])
        more = {"stuff": name, "spread of the pull over its mean, here": worst[name][0], "spreads": {k: v[0] for k, v in worst.items()}}
        given = (zero - q * even(net, b.small(worst[name][1])[None])[0],)
    e, miss = net.middle(reach, *given)
    save(folder, "other_%d_%s_%s" % (m, how, name_of(q)), dict({"radius in grains": net.R, "push": q, "miss": miss}, **more, **counted(e, reach, 0.6)))


def even(net, rows):
    """The mean of a set of numbers and of the same turned inside out about the neck between two voxels, which the stresses share but for the last figures."""
    other = net.s.index(-net.m // 2 - net.s.n)
    assert abs(rows[:, other] - rows).max() < 1e-5, abs(rows[:, other] - rows).max()
    return (rows + rows[:, other]) / 2


def lowest(D):
    """The level nearest nought and its wave, by Lanczos on the square."""
    B, n, g = sp.csr_matrix(D.conj().T), D.shape[1], np.random.default_rng(0)
    lift = 0.04                                                                                   # the search stops at a miss of tol times the level, so it is lifted off nought
    e, u = eigsh(LinearOperator((n, n), matvec=lambda v: B @ (D @ v) + lift * v, dtype=complex), 1, which="SA", ncv=30, tol=1e-7, maxiter=20000, v0=g.normal(size=n) + 1j * g.normal(size=n))
    return math.sqrt(max(0.0, float(e[0]) - lift)), u[:, 0]


def run_gaps(m, drawing, folder):
    """Eight gaps that push by unequal amounts, on the block of eight. Every level is there twice, for the two ways of the spin."""
    b = Block(m)
    a = amounts(drawing)
    swell = b.swell(a)
    pull = ((swell.mean() - swell) / swell.mean()).reshape(-1)                                    # by the theorem, over the pull in the voxels
    net = Pushed(m, PLAIN, "short", b)
    zero, R = just_nothing(keep="short"), net.R
    charge = sp.kron(sp.identity(net.s.N), net.charge, format="csr")
    out = {"radius in grains": R, "pushes over their mean": a.tolist(), "pull in the voxels, least and greatest over the mean": [float(f(pull[b.inside.reshape(-1) > 1 - 1e-9])) for f in (np.min, np.max)]}
    out["mean push 0.1, weight in v/R with an end that costs just nothing"] = lowest(net.rate(zero - 0.1 * pull))[0] * R
    shift, tried = 0.0, []
    for _ in range(6):                                                                            # to the cost at which the level nearest nought is least, by the slope that the wave itself gives
        D = net.rate(zero + shift - 0.6 * pull)
        s, v = lowest(D)
        tried.append([shift, s * R])
        c = np.vdot(D @ v / s, charge @ v)
        go = -c.real * s / abs(c) ** 2
        if abs(go) < 1e-4:
            break
        shift += go
    shift = min(tried, key=lambda t: t[1])[0]
    D = net.rate(zero + shift - 0.6 * pull)
    e, miss = sg.within(sp.csr_matrix(D.conj().T), D, None, 1.0 / R, 6)
    out.update({"mean push 0.6, weight in v/R with an end that costs just nothing": tried[0][1], "shifts of the cost tried, and the least level in v/R": tried, "shift at which the weight is least": shift,
                "levels there within 1 v/R, each up and down": [float(x) * R for x in e], "levels within 0.02 v/R, up and down together": int(2 * (e * R < 0.02).sum()),
                "next one in v/R, or 1 if there is none nearer": float(min(e[e * R >= 0.02], default=1.0 / R)) * R, "miss": miss * R})
    save(folder, "gaps_%d_%d" % (m, drawing), out)


# ---------------------------------------------------------------- one even medium

def wedge(n):
    """Wave numbers that stand for all others by the turns and mirrors of a cube, and how many each stands for."""
    k, w = [], []
    for a, b, c in itertools.combinations_with_replacement(range(n // 2 + 1), 3):
        k.append((a, b, c))
        w.append(len(set(itertools.permutations((a, b, c)))) * np.prod([1 if x in (0, n // 2) else 2 for x in (a, b, c)]))
    assert sum(w) == n ** 3
    return 2 * math.pi / n * np.array(k), np.array(w, float)


HALVES = {}


def half_blocks(blocks):
    """The off-diagonal half of each block in the basis that the likeness of plus and minus and of time backward gives (as in the net)."""
    n = len(blocks[(0, 0, 0)])
    if n not in HALVES:
        flip = sg.Net.turned_over(None, blocks, n)
        w, V = np.linalg.eigh(flip)
        HALVES[n] = V[:, w > 0], V[:, w < 0]
    up, down = HALVES[n]
    charge = np.kron(np.diag([1.0, -1]), np.eye(n // 2))
    assert max(abs(up.conj().T @ B @ up).max() for B in list(blocks.values()) + [charge]) < 1e-8
    return {d: down.conj().T @ B @ up for d, B in blocks.items()}, down.conj().T @ charge @ up


def whole_number(blocks, cost):
    """How often the filled levels wind over all wave numbers: the count of weightless waves that a flat wall to an unbroken medium carries, with their handedness. The
    grid of wave numbers is made finer until two grids in a row give the same whole number, the second to one part in a hundred."""
    last = None
    for n in (16, 24, 32, 48, 64, 96):
        w = winding(blocks, cost, n)
        if last is not None and abs(w - round(w)) < 0.01 and abs(last - round(w)) < 0.2:
            return int(round(w))
        last = w
    return None                                                                                   # too near a crossing to tell


def winding(blocks, cost, n, everywhere=False):
    half, charge = half_blocks(blocks)
    k, w = wedge(n)
    if everywhere:
        k = 2 * math.pi / n * np.array(list(itertools.product(range(n), repeat=3)))
        w = np.ones(len(k))
    phase = {d: np.exp(-1j * k @ np.array(d)) for d in half}
    D = sum(phase[d][:, None, None] * B for d, B in half.items()) + cost * charge
    back = np.linalg.inv(D)
    A = [back @ sum(-1j * d[a] * phase[d][:, None, None] * B for d, B in half.items() if d[a]) for a in range(3)]
    t = np.einsum("nij,nji->n", A[0], A[1] @ A[2] - A[2] @ A[1]) * 3
    return float((w * t).sum().real * (2 * math.pi / n) ** 3 / (24 * math.pi ** 2))


def run_ends(folder):
    """How many pairs of ends the filled levels hold, for each grain of an even medium that is pulled or pushed as hard as voxels and gaps are, with exclusion."""
    out = {}
    for keep in ("full", "short"):
        blocks, zero = sg.pieces(PLAIN, keep), just_nothing(keep=keep) + sg.bottom(PLAIN)
        n = len(blocks[(0, 0, 0)]) // 2
        sign = np.concatenate([np.ones(n), -np.ones(n)])
        k, w = wedge(24)
        out[keep] = {}
        for q in (0.0, 0.2, 0.6, 1.2, 3.0):
            pairs = []
            for cost in (zero - q, zero + q):
                H = sum(np.exp(-1j * k @ np.array(d))[:, None, None] * B for d, B in blocks.items()) + cost * np.diag(sign)
                filled = np.linalg.eigh(H)[1][:, :, :n]                                           # with no ends at all every filled level would be of the lower kind
                pairs.append(float((w * ((abs(filled) ** 2 * sign[None, :, None]).sum((1, 2)) + n) / 2).sum() / w.sum()))
            out[keep]["push %g, pulled and pushed" % q] = pairs
    save(folder, "ends", out)


def drawn(rng):
    """One plain medium, drawn as in the step on one light electron."""
    f = 3.0 ** rng.uniform(-1, 1, 7)
    return dict(turn=tuple(6 * f[:3]), slide=f[3], step=tuple(f[4:6]), pair=3 * f[6], shared=rng.uniform(0.1, 0.9), electric=0.0)


def run_room(media, part, folder):
    rng = np.random.default_rng([20261224, 31, part])
    rows = []
    for _ in range(media):
        medium = drawn(rng)
        blocks, zero, v = sg.pieces(medium), sg.bottom(medium), medium["pair"] / 3
        at = {name: sg.crossings(blocks, spot, zero) for name, spot in sg.SPOTS.items()}
        first = max((c[0], name) for name, c in at.items() if len(c)) if any(len(c) for c in at.values()) else (None, "none")
        row = {"first": first[1], "speed": v}
        if first[1] == "at rest":
            top = first[0]
            signs = [sg.filled_signs(sg.at(blocks, (0, 0, 0), top + way * max(1e-3, 1e-3 * abs(top)) + zero))[0] for way in (1, -1)]
            row["pairs of levels that change"] = int(round(abs(signs[0] - signs[1])))
            others = [c for name, cs in at.items() for c in cs if name != "at rest"] + [c for c in at["at rest"] if top - c > 1e-6 * (1 + abs(top))]
            row["room in units of the speed over a grain"] = float((top - max(others)) / v) if others else None
            row["whole number at pushes of 2 and 4 v/R"] = [whole_number(blocks, top - q / 5 * v + zero) for q in (2, 4)]
        rows.append(row)
    one = [r for r in rows if r.get("pairs of levels that change") == 1]
    room = [r["room in units of the speed over a grain"] for r in one]
    save(folder, "room_%d" % part, {"media": media, "one wave at rest comes first": len(one), "of them with room for four times v/R at 5 grains": sum(x is None or x >= 0.8 for x in room),
                                    "of them with one wave, by the whole number, at 2 and 4 v/R": [sum(r["whole number at pushes of 2 and 4 v/R"][i] in (1, -1) for r in one) for i in range(2)],
                                    "of them where the whole number and the four places do not agree, at 2 and 4 v/R": [sum(w is not None and (w in (1, -1)) != (x is None or x > q / 5) for x, w in ((r["room in units of the speed over a grain"], r["whole number at pushes of 2 and 4 v/R"][i]) for r in one)) for i, q in enumerate((2, 4))],
                                    "of them undecided, at 2 and 4 v/R": [sum(r["whole number at pushes of 2 and 4 v/R"][i] is None for r in one) for i in range(2)],
                                    "room, least, middle and greatest": [float(np.quantile([99 if x is None else x for x in room], t)) for t in (0, 0.5, 1)], "rows": rows})


def run_shield(m, x, folder):
    net = Pushed(m, PLAIN, "short")
    inside, zero, q, M = -net.s.state(0.0)[0], just_nothing(keep="short"), x / net.R, sg.hold(PLAIN)[0]
    rest = lambda K: math.sqrt((M + K) ** 2 + PLAIN["pair"] ** 2) - M                             # what an end at rest costs, pair-making included
    out, step = {}, 0.02
    for way in (-1, 1):
        e, miss = net.middle(0.9, zero + way * step - q * inside)
        near = np.sort(e[np.argsort(abs(e))[:2]])
        assert near[1] - near[0] < 1e-5, near
        out[way] = float(near.mean())
    save(folder, "shield_%d_%s" % (m, name_of(x)), {"radius in grains": net.R, "push in v/R": x, "push": q, "weight in v/R with the cost lower and higher": [out[-1], out[1]], "change of the cost of an end at rest": rest(zero + step) - rest(zero - step),
                                                    "weight for each unit of cost": abs(out[1] - out[-1]) / net.R / (rest(zero + step) - rest(zero - step)), "estimate 1.64 over the square of the push": 1.64 / x ** 2, "miss": miss})


def run_bend(folder):
    """An extra cost moves the middle of the wave off the surface by a distance z. A surface parallel to the balanced one has a mean bend of z times the bend by Gauss, and
    the weight is the electron's speed times that bend. The bend by Gauss adds up to 8 pi over one repeat of the net (Gauss and Bonnet), so its mean follows from the area."""
    n = 240
    x = 2 * math.pi * (np.arange(n) + 0.5) / n
    c, s = np.cos(x), np.sin(x)
    cut = lambda f, g: np.einsum("i,j,k->ijk", *f) - np.einsum("i,j,k->ijk", *g)
    F = cut((c, c, c), (s, s, s))
    slope = np.sqrt(sum(cut(*(tuple((other if a == b else own) * (sign if a == b else 1) for b in range(3)) for own, other, sign in ((c, s, -1), (s, c, 1)))) ** 2 for a in range(3)))
    near = 0.15
    area = float((slope * (abs(F) < near)).mean() * (2 * math.pi) ** 3 / (2 * near)) * (2 / math.pi) ** 2 / 4  # of one repeat, in voxel radii: a radius is a quarter of pi of x, a block four repeats
    gauss = 8 * math.pi / area
    M, zero = sg.hold(PLAIN)[0], just_nothing(keep="short")
    rest = lambda K: np.sqrt((M + K) ** 2 + PLAIN["pair"] ** 2) - M
    z = np.linspace(-60, 60, 600001)                                                              # across the surface, voxels where it is positive

    def middle(q, more):
        m = rest(zero + more - q * np.clip(2 * z, -1, 1))
        phase = np.cumsum(m) * (z[1] - z[0])
        w = np.exp(2 * (phase - phase.max()))
        return float((w * z).sum() / w.sum())

    out = {"area of one repeat over the square of a radius": area, "mean bend by Gauss times the square of a radius": gauss, "share": {}}
    for R, xs in ((5, (5,)), (7, (1, 2, 3, 5, 7, 10)), (10, (5,))):
        for v in xs:
            out["share"]["%d grains, %g v/R" % (R, v)] = abs(middle(v / R, 1e-3) - middle(v / R, -1e-3)) / float(rest(zero + 1e-3) - rest(zero - 1e-3)) * gauss / R ** 2
    save(folder, "bend", out)


def run_check(m, folder):
    out = {}
    for keep in ("short", "full"):
        net, old = Pushed(m, PLAIN, keep), sg.Net(m, dict(PLAIN), keep)
        level, k, ones = old.s.state(0.0)[0] / 2, (0.3, -0.2, 0.7), np.ones(net.s.N)
        cost = old.cost(level) - net.zero
        out["the same medium as the earlier script builds, worst miss, " + keep] = float(max(abs(net.rate(cost, q) - old.rate(level, q)).max() for q in ((0, 0, 0), k)))
        out["three equal rows of cost, or strengths of one, change nothing, worst miss, " + keep] = float(max(abs(net.rate(np.stack([cost] * 3), k) - net.rate(cost, k)).max(), abs(net.rate(cost, k, ones, ones) - net.rate(cost, k)).max()))
    b, one = Block(m), Pushed(m, PLAIN, "short")
    zero = just_nothing(keep="short")
    eight = Pushed(m, PLAIN, "short", b)
    out["weight in v/R at a push of 0.6, on the block of eight and on the smallest repeat"] = [lowest(eight.rate(zero - 0.6 * b.inside.reshape(-1)))[0] * one.R, lowest(one.rate(zero + 0.6 * one.s.state(0.0)[0]))[0] * one.R]
    blocks = sg.pieces(PLAIN, "full")
    out["winding at a push of 0.6 on a grid of 12, by the wedge and by every wave number"] = [winding(blocks, just_nothing() - 0.6 + sg.bottom(PLAIN), 12, w) for w in (False, True)]
    worst = 0.0
    for part in range(3):
        rng = np.random.default_rng([20261224, 31, part])
        for r in json.load(open(os.path.join(HERE, "..", "single", "first_%d.json" % part)))["rows"]:
            d = drawn(rng)
            worst = max(worst, max(float(abs(np.asarray(d[k], float) - np.asarray(r[k], float)).max()) for k in ("turn", "slide", "step", "pair", "shared")))
    out["the 300 media are those of the earlier script, worst miss"] = worst
    save(folder, "check_%d" % m, out)


def run_zone(m, q, part, of, folder):
    net = Pushed(m, PLAIN, "short")
    cost = just_nothing(keep="short") + q * net.s.state(0.0)[0]
    A = m * np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1.0]])
    B = 2 * math.pi * np.linalg.inv(A).T
    shifts = np.array(list(itertools.product((-2, -1, 0, 1, 2), repeat=3))) @ B
    seen, todo = set(), []
    for a in itertools.product(range(4), repeat=3):
        b = tuple((-x) % 4 for x in a)                                                            # a place and its opposite have the same levels
        if a in seen or b in seen:
            continue
        seen.add(a)
        k = (np.array(a) / 4) @ B
        far = float(np.sqrt(((k - shifts) ** 2).sum(1)).min()) * net.R
        if far > 0.4:
            todo.append((k, far, a))
    rows = [[net.least(cost, k) * net.R, far, list(a)] for k, far, a in todo[part::of]]
    save(folder, "zone_%d_%s_%d_%d" % (m, name_of(q), part, of), {"radius in grains": net.R, "push": q, "places": len(rows), "level in v/R, distance from the middle times R, place": sorted(rows)})


# ---------------------------------------------------------------- pascals

def run_strength(folder):
    """An end that makes one grain of room, five grains to a voxel radius, neighbors 5e-28 m apart; the electron's top speed in the bulk is one and a half times light's, so that it is light's on the surface."""
    hbar, c, me, e = 1.054571817e-34, 299792458.0, 9.1093837e-31, 1.602176634e-19
    R = 5e-28 / math.sqrt(3)
    a = R / 5
    one = hbar * 1.5 * c / R / a ** 3
    G, H0 = 6.6743e-11, 67.4e3 / 3.0857e22
    expansion = 0.685 * 3 * H0 ** 2 * c ** 2 / (8 * math.pi * G)
    star = 1e35 * a ** 3
    save(folder, "strength", {"radius in m": R, "grain in m": a, "pressure for a push of 1 v/R, in Pa": one, "push of the measured expansion, in Pa": expansion, "short of it by a factor": one / expansion,
                              "what 1e35 Pa does to the cost of an end, in eV": star / e, "over the electron's weight": star / (me * c ** 2)})


# ----------------------------------------------------------------

name_of = lambda x: ("%g" % x).replace(".", "p").replace("-", "m")


def save(folder, name, data):
    with open(os.path.join(folder, name + ".json"), "w") as f:
        json.dump(data, f, indent=1)
    print(name, json.dumps({k: v for k, v in data.items() if k != "rows"})[:2600])


if __name__ == "__main__":
    a = sys.argv[1:]
    number = lambda x: float(x) if "." in x else int(x) if x.lstrip("-").isdigit() else x
    known = {"stress": run_stress, "window": run_window, "push": run_push, "other": run_other, "gaps": run_gaps, "room": run_room, "shield": run_shield, "strength": run_strength, "zone": run_zone, "shift": run_shift, "bend": run_bend, "ends": run_ends, "check": run_check}
    if len(a) < 2 or a[0] not in known:
        sys.exit(__doc__)
    known[a[0]](*[number(x) for x in a[1:-1]], a[-1])
