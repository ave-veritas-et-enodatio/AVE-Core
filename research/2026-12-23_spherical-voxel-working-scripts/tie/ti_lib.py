"""The electron's two strands on the boundary between voxels and gaps, with a coat that joins them and the twins taken out by hand.

On a surface with outward direction n (from voxel to gap) and H, half the sum of its two bends, one strand obeys

    D = sigma . (n x p) + H ,      p = -i grad ,      n.sigma D = -D n.sigma ,

in units of the wave's speed on the boundary over the voxel's radius. On a level film the still waves are chi and (n.sigma) chi with one
spin chi everywhere, and the two hands are (1 -+ i n.sigma) chi: that spin turned by a quarter turn about n, one way or the other.

Strand A carries the label, strand B does not. The coat adds a grip G between them,

    psi_A* (level * G) psi_B + its mirror,

with G = 1 (on the spot), i n.sigma (through the sheet, from one side), D (along with the motion), i H n.sigma (through the sheet as
far as it bulges), or any field on the surface.

The twins, right-handed on A and left-handed on B, are taken out by hand: a wave Y of one hand that lives in all of space is coupled to
the surface through (1 +- i n.sigma)/root 2, which joins it to the twin and not to the light half. A Y with the label goes with A, one
without with B. No medium is claimed to do that.

The waves kept on a strand are all those with a rate below a top, found from the squared rate between spin along n and spin against n,
where no false still waves can come in. Those with spin against n are taken as the ones with spin along n, turned inside out about the
middle of a neck. So the set kept is closed under n.sigma, under that turning, and on a film with like sides under the step from voxel to
gap, and noughts that follow from these hold to the last digits.

The surfaces come from ../recheck/rc_surface.py (the exact four-port film) and ../boundary/bd_film.py (a formula, any share of space)."""
import itertools, os, sys

import numpy as np
import scipy.linalg as la
from skimage.measure import marching_cubes

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "recheck"), os.path.join(HERE, "..", "boundary")]
import bd_film                                              # noqa: E402
from rc_surface import film as exact_film                   # noqa: E402

SG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
E2, E4 = np.eye(2), np.eye(4)
EPS = np.zeros((3, 3, 3))
EPS[0, 1, 2] = EPS[1, 2, 0] = EPS[2, 0, 1] = 1
EPS[0, 2, 1] = EPS[2, 1, 0] = EPS[1, 0, 2] = -1


def inside_out(X, N, A):
    """The point about which the exact film turns into itself with its sides kept: the middle of a neck."""
    inv = np.linalg.inv(A)
    near = lambda c: _spread(2 * c - X[:40], -N[:40], X, N, inv)
    # middles of necks lie half way between two voxel centers; search the eighths of the cube's edge, which is four radii long
    grid = np.array(list(itertools.product(np.arange(8) / 8, repeat=3))) @ A
    best = min(grid, key=near)
    return best, near(best)


def _spread(P, M, X, N, inv):
    """How far the points P with directions M are from points of the film, repeats counted."""
    out = 0.
    for p, m in zip(P, M):
        d = (X - p) @ inv
        d -= np.round(d)
        out = max(out, np.min(np.linalg.norm(d @ np.linalg.inv(inv), axis=1) + np.linalg.norm(N - m, axis=1)))
    return out


def surface(kind, n, share=.5):
    """Points, outward directions, area weights, H, the repeat and the middle of a neck, in voxel radii. The formula's points are doubled
    so that turning inside out about the neck, and at one half also the step from voxel to gap, hold to the last digit."""
    if kind == "exact":
        X, N, w, A, _ = exact_film(n)
        c, left = inside_out(X, N, A)
        assert left < 1e-6, left
        return dict(X=X, N=N, w=w, H=np.zeros(len(X)), A=A, c=c)
    X, N, w, H, K, t = smooth(kind, share, n)
    R, A = bd_film.R, bd_film.A
    turning = float(w @ K / (4 * np.pi))                            # the two bends multiplied add up to -2 times 4 pi on this connection
    assert abs(turning + 2) < 1e-3, turning
    spots = [np.array(c) * np.pi / 4 for c in itertools.product(range(8), repeat=3)]
    c = next(c for c in spots if all(abs((a * np.exp(1j * (q @ c))).imag) < 1e-9 for q, a in t))
    X, N, w, H = np.concatenate([X, 2 * c - X]), np.concatenate([N, -N]), np.tile(w, 2) / 2, np.tile(H, 2)
    if share == .5:
        X, N, w, H = np.concatenate([X, X + A.sum(0) / 2]), np.concatenate([N, -N]), np.tile(w, 2) / 2, np.concatenate([H, -H])
    return dict(X=X / R, N=N, w=w / R ** 2, H=H * R, A=A / R, c=c / R)


def smooth(kind, share, n):
    """Points and weights on a film given by a formula: flat triangles from a grid of n steps, moved onto the film along directions that
    neighboring triangles share, seven points on each with the true element of surface."""
    t = bd_film.terms(kind)
    c = bd_film.cut(t, share)
    g = np.arange(n + 1) / n
    q = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1)
    v, T, _, _ = marching_cubes(bd_film.value(t, q @ bd_film.A), c)
    v = v / n @ bd_film.A
    for _ in range(6):
        s = bd_film.slope(t, v)
        v = v - ((bd_film.value(t, v) - c) / (s ** 2).sum(1))[:, None] * s
    s = bd_film.slope(t, v)
    m = -s / np.linalg.norm(s, axis=1)[:, None]                     # out of the voxel at every corner
    a, b, d = v[T[:, 0]], v[T[:, 1]], v[T[:, 2]]
    ok = np.linalg.norm(np.cross(b - a, d - a), axis=1) > 1e-9
    T, a, b, d = T[ok], a[ok], b[ok], d[ok]
    ma, mb, md = m[T[:, 0]], m[T[:, 1]], m[T[:, 2]]
    r = np.sqrt(15)
    p1, p2 = (6 - r) / 21, (6 + r) / 21
    rule = [(1 / 3, 1 / 3, 9 / 40)] + [(x, y, (155 - r) / 1200) for x, y in ((p1, p1), (1 - 2 * p1, p1), (p1, 1 - 2 * p1))] \
        + [(x, y, (155 + r) / 1200) for x, y in ((p2, p2), (1 - 2 * p2, p2), (p2, 1 - 2 * p2))]
    X, N, w = [], [], []
    for x, y, h in rule:
        flat, way = a + x * (b - a) + y * (d - a), ma + x * (mb - ma) + y * (md - ma)
        z = np.zeros(len(a))
        for _ in range(8):
            z -= (bd_film.value(t, flat + z[:, None] * way) - c) / (bd_film.slope(t, flat + z[:, None] * way) * way).sum(1)
        P = flat + z[:, None] * way
        s = bd_film.slope(t, P)
        side = []
        for e, me in ((b - a, mb - ma), (d - a, md - ma)):
            e = e + z[:, None] * me
            side.append(e - ((s * e).sum(1) / (s * way).sum(1))[:, None] * way)
        X.append(P)
        N.append(-s / np.linalg.norm(s, axis=1)[:, None])
        w.append(h / 2 * np.linalg.norm(np.cross(*side), axis=1))
    X, N, w = np.concatenate(X), np.concatenate(N), np.concatenate(w)
    s, h = bd_film.slope(t, X), bd_film.second(t, X)
    l = np.linalg.norm(s, axis=1)
    H = -(np.trace(h, axis1=1, axis2=2) - np.einsum("pi,pij,pj->p", s, h, s) / l ** 2) / l / 2
    adj = np.stack([np.cross(h[:, 1], h[:, 2]), np.cross(h[:, 2], h[:, 0]), np.cross(h[:, 0], h[:, 1])], 1)
    return X, N, w, H, np.einsum("pi,pij,pj->p", s, adj, s) / l ** 4, t


def lattice(A, cap):
    """All wave numbers of the repeat up to cap."""
    B = 2 * np.pi * np.linalg.inv(A).T
    m = int(cap / (np.pi / np.linalg.norm(A, axis=1).max())) + 2
    q = np.array(list(itertools.product(range(-m, m + 1), repeat=3))) @ B
    q = q[np.linalg.norm(q, axis=1) < cap]
    return q[np.argsort(np.linalg.norm(q, axis=1), kind="stable")]


class Boundary:
    """One surface with all of a strand's waves up to a top rate on it. Phases are taken off, so a phase k from repeat to repeat only
    adds sigma . (n x k)."""

    def __init__(self, s, cap=11., top=7., floor=1e-8):
        self.s = s
        X, N, w, H = s["X"], s["N"], s["w"], s["H"]
        self.area, self.V = w.sum(), abs(np.linalg.det(s["A"]))
        self.bend, self.rms = float(w @ H / self.area), float(np.sqrt(w @ H ** 2 / self.area))
        G = lattice(s["A"], cap)
        F = np.exp(1j * X @ G.T) * np.sqrt(w)[:, None]
        th, ph = np.arccos(np.clip(N[:, 2], -1, 1)) / 2, np.arctan2(N[:, 1], N[:, 0])
        up = np.stack([np.cos(th), np.sin(th) * np.exp(1j * ph)], 1)
        dn = np.stack([-np.sin(th) * np.exp(-1j * ph), np.cos(th) + 0j], 1)
        along = np.concatenate([up[:, a].conj()[:, None] * F for a in range(2)], 1)       # spin along n, one column for each wave and part
        W = np.einsum("pa,kab,kli,pl->pib", dn.conj(), SG, EPS, N)
        rate = np.concatenate([sum(W[:, i, b][:, None] * F * G[:, i] for i in range(3)) + (dn[:, b].conj() * H)[:, None] * F for b in range(2)], 1)
        e, u = la.eigh(along.conj().T @ along)
        T = u[:, e > floor * e[-1]] / np.sqrt(e[e > floor * e[-1]])
        r = rate @ T
        e, u = la.eigh(r.conj().T @ r)
        e = np.sqrt(np.clip(e, 0, None))
        j = int(np.searchsorted(e, top))
        while j < len(e) and e[j] - e[j - 1] < 1e-3:                # never cut through waves of one rate
            j += 1
        self.rates = e[:j]
        C = T @ u[:, :j]
        plus, moved = along @ C, r @ u[:, :j]
        # the same waves turned inside out about the middle of a neck: spin against n
        back = np.exp(-1j * X @ G.T) * np.exp(2j * G @ s["c"]) * np.sqrt(w)[:, None]
        minus = np.concatenate([dn[:, a].conj()[:, None] * back for a in range(2)], 1) @ C
        self.K = j
        self.B = np.concatenate([up[:, :, None] * plus[:, None, :], dn[:, :, None] * minus[:, None, :]], 2)       # point, part, wave
        d = minus.conj().T @ moved
        d = (d + d.conj().T) / 2                                   # turning inside out leaves D as it is
        self.lost = float(abs(la.svdvals(d) - np.sort(self.rates)[::-1]).max())                    # what the choice of the second half costs
        self.D = np.block([[np.zeros((j, j)), d.conj().T], [d, np.zeros((j, j))]])
        self.nS = np.einsum("pl,lab->pab", N, SG)
        o = self.B.reshape(-1, 2 * j)
        self.off = float(abs(o.conj().T @ o - np.eye(2 * j)).max())

    def put(self, M, right=None):
        """A field of 2 by 2 matrices on the surface, as a matrix between the waves kept, or from other functions on the surface."""
        right = self.B if right is None else right
        left = np.einsum("pba,pbi->pai", M.conj(), self.B, optimize=True)
        return left.reshape(-1, left.shape[2]).conj().T @ right.reshape(-1, right.shape[2])

    def push(self, k):
        """sigma . (n x k), which a phase k from repeat to repeat adds to the rate."""
        return self.put(np.einsum("pl,lab->pab", np.cross(self.s["N"], k), SG))

    def grip(self, name):
        """The plain ways to grip, as matrices between strand A and strand B."""
        return {"on the spot": lambda: self.put(np.broadcast_to(E2, self.nS.shape)), "one side": lambda: self.put(1j * self.nS), "along": lambda: self.D,
                "bulge": lambda: self.put(1j * self.s["H"][:, None, None] * self.nS)}[name]()

    def still(self, hand):
        """The still waves of one hand, (1 + i hand n.sigma) chi, as columns of size 1."""
        f = (E2 + 1j * hand * self.nS) / np.sqrt(2 * self.area) * np.sqrt(self.s["w"])[:, None, None]
        c = self.B.reshape(-1, 2 * self.K).conj().T @ f.reshape(-1, 2)
        self.outside = float(abs(c.conj().T @ c - E2).max())
        u, _, v = la.svd(c, full_matrices=False)
        return u @ v

    def right(self):
        """+1 if (1 + i n.sigma) chi runs along its spin, and the speed of the still waves."""
        c, q = self.still(1), np.array([0, 0, 1.])
        v = c.conj().T @ self.push(q) @ c
        assert abs(v - v[0, 0].real * SG[2]).max() < 1e-3, v
        return int(np.sign(v[0, 0].real)), float(abs(v[0, 0].real))


class Pair:
    """Both strands with the two waves that take the twins out, for one phase k from repeat to repeat."""

    def __init__(self, b, hide, cap_y=6.5, k=(0., 0., 0.), out=True):
        self.b, self.hide, k = b, hide, np.asarray(k, float)
        r, self.speed = b.right()
        G = lattice(b.s["A"], cap_y) if out else np.zeros((0, 3))
        self.ny, self.m = len(G), 2 * b.K
        spin = np.zeros((2 * self.ny, 2 * self.ny), complex)
        for i, q in enumerate(G + k):
            spin[2 * i:2 * i + 2, 2 * i:2 * i + 2] = np.einsum("l,lab->ab", q, SG)
        plane = np.exp(1j * b.s["X"] @ G.T) * np.sqrt(b.s["w"] / b.V)[:, None]
        both = np.zeros((len(plane), 2, 2 * self.ny), complex)
        both[:, 0, 0::2], both[:, 1, 1::2] = plane, plane

        def couple(hand):
            return hide * np.sqrt(b.V / b.area) * b.put((E2 + 1j * hand * b.nS) / np.sqrt(2), both)

        D = b.D + b.push(k)
        D = (D + D.conj().T) / 2
        # the twin on A is right-handed, so its partner is left-handed; on B the other way about
        a, c = couple(r), couple(-r)
        self.HA = np.block([[D, a], [a.conj().T, -self.speed * spin]])
        self.HB = np.block([[D, c], [c.conj().T, self.speed * spin]])
        self.size = self.m + 2 * self.ny
        pad = lambda c: np.vstack([c, np.zeros((2 * self.ny, 2))])
        self.left, self.righ = pad(b.still(-r)), pad(b.still(r))              # the light halves: left-handed on A, right-handed on B

    def whole(self, level, grip):
        """The full matrix, strand A first."""
        n, m = self.size, self.m
        J = np.zeros((n, n), complex)
        J[:m, :m] = level * grip
        return np.block([[self.HA, J], [J.conj().T, self.HB]])

    def between(self, level, grip):
        """What is left between the light halves at no energy, with everything else worked out of the way and nothing left out: the size of
        what joins B's right half to A's left half (the weight), and the level each half has by itself."""
        n = self.size
        H = self.whole(level, grip)
        P = np.zeros((2 * n, 4), complex)
        P[:n, :2], P[n:, 2:] = self.left, self.righ
        HP = H @ P
        HPP = P.conj().T @ HP
        W = HP - P @ HPP                                            # from the light waves into the rest
        K = H - P @ HP.conj().T - HP @ P.conj().T + P @ (HPP + E4) @ P.conj().T       # the rest by itself; the light waves stand apart in it
        S = la.solve(K, W, assume_a="her")
        eff, Z = HPP - W.conj().T @ S, E4 + S.conj().T @ S
        r = la.inv(la.sqrtm(Z))
        eff = r @ eff @ r
        s = la.svdvals(eff[:2, 2:])
        return dict(weight=float(s.max()), least=float(s.min()), left=float(abs(eff[:2, :2]).max()), right=float(abs(eff[2:, 2:]).max()),
                    dressed=[float(x) for x in la.eigvalsh(Z)[[0, -1]]], eff=eff)
