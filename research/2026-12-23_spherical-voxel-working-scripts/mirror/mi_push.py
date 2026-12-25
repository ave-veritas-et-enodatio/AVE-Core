"""What one push does to the top speed of a half that it grips, on a net with a grain and a clock of its own. Lines Q573, Q574 and Q575.

A wave with the levels of a matrix h(k) is gripped by a carrier with waves q. The carrier sits on the links, so it adds a phase to every hop:
to first order the wave meets V_i = dh/dk_i half way between k and k + q, to second order half of d2h/dk_i2 times the carrier's own
trembling. The carrier beats at w = sqrt(sum_i 4 sin^2(q_i / 2) + M^2). All waves below the middle are filled. The level of a light wave
u at k then shifts by g^2 C times the sum over q of

    - sum_i <u| V_i X V_i |u> / 2w  +  <u| X |u> / 2w  +  sum_i <u| d2h/dk_i2 |u> / 4w ,     X = sign(h') / (w + |h' - E|),   h' = h(k + q),

in one gauge (Feynman's). In the other (Coulomb's, for M = 0) the second term is <u| sign(h') |u> / 2 qq with qq the sum of 4 sin^2(q_i / 2),
and only pushes across q are kept in the first and the third. The two agree at every k once q and -q are added, on any net whose hops
reach the next place only.

K is the shift over |k| for long waves: the top speed changes by g^2 C K. It is worked as the slope of the sum in k and E together, taken
at every q by itself and averaged over the three axes, so that what grows as one over q cubed drops out at every q.
**A carrier without weight needs one more piece.** Its waves as long as the wave's own do not follow that slope. They add 1 / (24 pi^2). It
follows from the same sum in the smooth limit, where a carrier of any small weight has to leave the top speed alone.

cubic                the two-part wave sigma . sin k, by the closed form: K, its parts, and K for carriers with a weight M
gauges               the same sum at a finite k in the two gauges, and the slope in both
finite               second way for that last piece: the whole sum at a finite k
sheets <grid> <part> the half at its depth in a coat of 24 sheets on a cubic net without twins at its corners (part of 4)
join                 adds the parts of `sheets` and fits the dependence on M
carriers             what it does to a half when its carriers run a little faster or slower than it does

Usage: mi_push.py <task> [arguments]. Writes <arguments>.json into out/. Lengths in spacings of the net, the top speed is 1."""
import glob, json, os, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
import mi_sheets                                            # noqa: E402

SG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
LONG = 1 / (24 * np.pi ** 2)
MASSES = (.3, .2, .1, .05, .03, .02, .01, .005, .003, .002, .001)


def nodes(n, both=True, p=3):
    """Points from 0 to pi with weights, crowded at 0, and at pi too if asked."""
    u, w = np.polynomial.legendre.leggauss(n)
    u, w = (u + 1) / 2, w / 2
    if both:
        a, b = u ** p, (1 - u) ** p
        return np.pi * a / (a + b), w * np.pi * p * (u * (1 - u)) ** (p - 1) / (a + b) ** 2
    return np.pi * u ** p, w * np.pi * p * u ** (p - 1)


def eighth(n, both=True, p=3):
    """The points with all three parts positive; everything summed here is even in each of them. Weights add up to one over the zone."""
    x, w = nodes(n, both, p)
    q = np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3)
    return q, np.einsum("i,j,k->ijk", w, w, w).ravel() / np.pi ** 3


# ---- the two-part wave on the cubic net, closed form

def parts(q, M):
    """The slope at every q, averaged over the axes: from the level's own change (a), from the motion (b), from the carrier's trembling."""
    s, c, h = np.sin(q), np.cos(q), np.cos(q / 2) ** 2
    E = np.sqrt((s ** 2).sum(1))
    n = s / E[:, None]
    w = np.sqrt((4 * np.sin(q / 2) ** 2).sum(1) + M * M)
    D, S = w + E, h.sum(1)
    a = (1 - S) / (2 * w * D ** 2)
    g = 1 + S[:, None] - 2 * h
    b = (((1 - n ** 2) * c / E[:, None] * g + n * s) / D[:, None] - n ** 2 * c * g / D[:, None] ** 2).mean(1) / (2 * w)
    return a, b, -1 / (4 * w)


def smooth(q, M):
    """The same in the smooth limit, for a carrier with a weight M; it adds up to LONG over all space whatever M is."""
    k = np.sqrt((q ** 2).sum(1))
    w = np.sqrt(k ** 2 + M * M)
    return 2 / 3 * (w - k) / (w * k * (w + k) ** 2)


def outside(M, n=60):
    """The part of that sum that lies outside the zone."""
    # one face of the cube, directions (x, y, 1): solid angle dx dy / (1 + x^2 + y^2)^(3/2), distance to the face pi root(1 + x^2 + y^2)
    x, g = np.polynomial.legendre.leggauss(n)
    r = 1 + x[:, None] ** 2 + x[None] ** 2
    z = np.arcsinh(np.pi * np.sqrt(r) / M)
    return float(6 * np.einsum("i,j,ij->", g, g, r ** -1.5 * 2 / 3 * (np.exp(-2 * z) / 4 - np.exp(-4 * z) / 8)) / (2 * np.pi) ** 3)


def fit(rows, top=.0201):
    """- (K(M) - K(0)) = M^2 (A + B ln 1/M) for M up to top, and how well that does at all of them."""
    M, d = np.array([r[0] for r in rows]), np.array([r[1] for r in rows])
    ok = M <= top
    X = np.c_[np.ones(ok.sum()), np.log(1 / M[ok])]
    A, B = np.linalg.lstsq(X, -d[ok] / M[ok] ** 2, rcond=None)[0]
    return {"A": float(A), "B": float(B), "rows": [{"M": float(m), "parting over g^2 C": float(-x), "over M^2": float(-x / m ** 2), "the formula over that, less one": float((A + B * np.log(1 / m)) / (-x / m ** 2) - 1)} for m, x in zip(M, d)]}


def cubic(n=96):
    out = {}
    for m in (int(n), int(n) * 3 // 4):
        q, w = eighth(m)
        a, b, t = (float(w @ x) for x in parts(q, 0.))
        zero = np.add.reduce(parts(q, 0.))
        rows = [(M, float(w @ (np.add.reduce(parts(q, M)) - zero - (2 * np.pi) ** 3 / (2 * np.pi) ** 3 * smooth(q, M))) - outside(M)) for M in MASSES]
        out[str(m)] = {"K": float(w @ zero) + LONG, "from the slope alone": float(w @ zero), "of it the carrier's trembling": t, "with a weight": fit(rows)}
    return out


# ---- any net with hops to the next place only

class Weyl:
    """sigma . sin k"""
    size = 2

    def h(self, k):
        return np.einsum("ni,iab->nab", np.sin(k), SG)

    def v(self, k, i):
        return np.cos(k[:, i])[:, None, None] * SG[i]

    def curve(self, k, i):
        return -np.sin(k[:, i])[:, None, None] * SG[i]

    def second(self, k, i, u):
        return (u.conj() @ self.curve(k, i) @ u).real

    def run(self, j):
        """Minus the third change of the level with k along j: what the carrier's trembling takes from the speed."""
        return 1.

    def light(self, j):
        return np.array([[1, 1], [1, 1j], [1, 0]][j]) / (np.sqrt(2) if j < 2 else 1.)          # spin along the axis j, runs with it


class Sheets:
    """The half in its coat: on each sheet z (m_l + sum_i (1 - cos k_i)) + x sigma . sin k, from sheet to sheet -4c z + w y, as in section
    9AM but on a cubic net and with a port step that carries no motion along the boundary, so that every sheet is equally fast. The twin on
    the sheet next to the boundary is tied by one hop to a partner that carries the same label and runs as the light half does."""

    def __init__(self, count=24, between=11.7315):
        M = 1 / (1 / 4 - mi_sheets.thick(between) * (np.arange(count, 0, -1) - .5))
        n = len(M)
        self.size = 4 * n + 2
        x, z, one = np.array([[0, 1.], [1, 0]]), np.diag([1., -1.]), np.eye(n)
        grow = lambda A: np.block([[A, np.zeros((len(A), 2))], [np.zeros((2, len(A))), np.zeros((2, 2))]]).astype(complex)
        self.rest = grow(np.kron(mi_sheets.core(n, M, mi_sheets.C, mi_sheets.W), np.eye(2)))
        tie = np.kron(np.kron(one[-1], mi_sheets.UP)[:, None], np.eye(2))
        self.rest[:-2, -2:], self.rest[-2:, :-2] = tie, tie.T
        self.z = grow(np.kron(np.kron(one, z), np.eye(2)))
        self.x = np.array([grow(np.kron(np.kron(one, x), s)) for s in SG])
        self.x[:, -2:, -2:] = -SG
        f, _ = mi_sheets.deep_half(M)
        last = -((M[-1] - 4) * f[-1] + (mi_sheets.W - 4 * mi_sheets.C) * f[-2])
        self.f = np.r_[np.outer(f, mi_sheets.DOWN).ravel(), last]
        assert abs(self.rest @ np.kron(self.f[:, None], np.eye(2))).max() < 1e-12 and abs(np.linalg.norm(self.f) - 1) < 1e-12

    def h(self, k):
        return self.rest + (1 - np.cos(k)).sum(1)[:, None, None] * self.z + np.einsum("ni,iab->nab", np.sin(k), self.x)

    def v(self, k, i):
        return np.sin(k[:, i])[:, None, None] * self.z + np.cos(k[:, i])[:, None, None] * self.x[i]

    def curve(self, k, i):
        return np.cos(k[:, i])[:, None, None] * self.z - np.sin(k[:, i])[:, None, None] * self.x[i]

    def second(self, k, i, u):
        return (self.curve(k, i) @ u @ u.conj()).real

    def run(self, j):
        return 1.

    def light(self, j):
        # DOWN runs against its spin
        return np.kron(self.f, np.array([[1, -1], [1, -1j], [0, 1]][j]) / (np.sqrt(2) if j < 2 else 1.))


def push(net, q, k, E, u, masses=(0.,), gauge="feynman"):
    """The sum's term at every q, for every weight of the carrier. k and E may differ from q to q."""
    k, E = np.broadcast_to(k, q.shape), np.broadcast_to(E, len(q))
    e, U = np.linalg.eigh(net.h(k + q))
    qh = 2 * np.sin(q / 2)
    qq = (qh ** 2).sum(1)
    a = np.stack([np.einsum("nba,nb->na", U.conj(), net.v(k + q / 2, i) @ u) for i in range(3)], 1)
    a0 = abs(np.einsum("nba,b->na", U.conj(), u)) ** 2
    sign, size = np.sign(e), (abs(a) ** 2).sum(1)
    bend = np.stack([net.second(k, i, u) for i in range(3)], 1)
    out = []
    for M in masses:
        w = np.sqrt(qq + M * M)
        X = sign / (w[:, None] + abs(e) - sign * E[:, None])
        if gauge == "feynman":
            out.append(((a0 - size) * X).sum(1) / (2 * w) + bend.sum(1) / (4 * w))
        else:
            along = abs(np.einsum("ni,nia->na", qh, a)) ** 2 / qq[:, None]
            out.append((a0 * sign).sum(1) / (2 * qq) - ((size - along) * X).sum(1) / (2 * w) + ((1 - qh ** 2 / qq[:, None]) * bend).sum(1) / (4 * w))
    return np.array(out)


def slope(net, q, masses=(0.,), gauge="feynman", lump=2000, speed=1.):
    """The slope of `push` in k and E together at k = 0, averaged over the axes, at every q by itself. Worked without small steps: the change of
    a function X of the matrix h is, between its own waves i and j, (X_i - X_j) / (e_i - e_j) times the change of h."""
    out = np.zeros((len(masses), len(q)))
    for part in np.array_split(np.arange(len(q)), max(1, len(q) // lump)):
        p = q[part]
        e, U = np.linalg.eigh(net.h(p))
        Uh = U.conj().swapaxes(1, 2)
        turn = [Uh @ net.v(p, j) @ U for j in range(3)]
        qh = 2 * np.sin(p / 2)
        qq = (qh ** 2).sum(1)
        far = abs(e[:, :, None]) + abs(e[:, None, :])
        sign, unlike = np.sign(e), np.sign(e)[:, :, None] != np.sign(e)[:, None, :]
        for j in range(3):
            u = net.light(j)
            a0 = Uh @ u
            a = [np.einsum("nab,nb->na", Uh, net.v(p / 2, i) @ u) for i in range(3)]
            da = np.einsum("nab,nb->na", Uh, net.curve(p / 2, j) @ u)               # only the grip along j changes with k along j
            for m, M in enumerate(masses):
                w = speed * np.sqrt(qq + M * M)
                D = w[:, None] + abs(e)
                X = sign / D
                # between waves on the same side of the middle -1 / (D_i D_j); across it (D_i + D_j) / (D_i D_j) over their distance
                L = np.where(unlike, (D[:, :, None] + D[:, None, :]) / np.where(unlike, far, 1.), -1.) / (D[:, :, None] * D[:, None, :]) * turn[j]
                full = lambda x, y: np.einsum("na,nab,nb->n", x.conj(), L, y).real + (x.conj() * y / D ** 2).sum(1).real
                if gauge == "feynman":
                    r = full(a0, a0) - sum(full(x, x) for x in a) - 2 * (da.conj() * X * a[j]).sum(1).real
                    out[m, part] += (r / (2 * w) - net.run(j) / (4 * w)) / 3
                else:
                    along = sum(qh[:, i, None] * a[i] for i in range(3))
                    r = -sum(full(x, x) for x in a) - 2 * (da.conj() * X * a[j]).sum(1).real + (full(along, along) + 2 * qh[:, j] * (da.conj() * X * along).sum(1).real) / qq
                    S = np.where(unlike, 2 / np.where(unlike, far, 1.), 0.) * turn[j]
                    still = np.einsum("na,nab,nb->n", a0.conj(), S, a0).real / (2 * qq)
                    out[m, part] += (still + r / (2 * w) - net.run(j) * (1 - qh[:, j] ** 2 / qq) / (4 * w)) / 3
    return out


def gauges():
    net, out = Weyl(), {}
    x = 2 * np.pi * (np.arange(24) + .5) / 24 - np.pi
    q = np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3)
    for k in (.3, .7):
        v = [float(push(net, q, np.array([0, 0, k]), np.sin(k), net.light(2), (0.,), g).mean()) for g in ("feynman", "coulomb")]
        out["shift at k = %g on 24 waves an axis" % k] = v + [v[0] - v[1]]
    q, w = eighth(24)
    # the slope is even in every part of q only after q and -q are added
    v = {g: float(w @ (slope(net, q, (0.,), g) + slope(net, -q, (0.,), g))[0] / 2) for g in ("feynman", "coulomb")}
    out["slope, 24 points an axis"] = v | {"closed form": float(w @ np.add.reduce(parts(q, 0.))), "gauges differ by": v["feynman"] - v["coulomb"]}
    return out


def carriers():
    """The carriers' own top speed is 1 + s. In Coulomb's gauge that touches the push across q only: they beat at (1 + s) times the size of q.
    The change of K for a small s grows by the same amount with every factor in the length of the waves; by head by 1 / (3 pi^2) for each
    factor e. Here the change is summed over all directions at a few lengths of q."""
    x, g = np.polynomial.legendre.leggauss(24)
    turn = 2 * np.pi * (np.arange(48) + .5) / 48
    z, f = (y.ravel() for y in np.meshgrid(x, turn, indexing="ij"))
    way = np.stack([np.sqrt(1 - z ** 2) * np.cos(f), np.sqrt(1 - z ** 2) * np.sin(f), z], 1)
    share = np.repeat(g, 48) / 96
    rows = []
    for size in (.3, .1, .03, .01):
        q = size * way
        d = [float(share @ slope(Weyl(), q, (0.,), "coulomb", speed=1 + s)[0]) for s in (1e-3, -1e-3)]
        rows.append({"length of q": size, "change of K over s, for each factor e": (d[0] - d[1]) / 2e-3 * size ** 3 / (2 * np.pi ** 2)})
    return {"rows": rows, "by head": 1 / (3 * np.pi ** 2)}


def finite():
    """Second way for the piece 1 / (24 pi^2): the whole shift of a wave with k = 2 pi / 128 to 2 pi / 16 along an axis, by the closed form of
    the sum, with a carrier without weight. The points crowd at the carrier without momentum and at the wave without momentum. The slope of
    the shift for long waves then follows from K + k^2 (a + b ln k)."""
    def at(k, n):
        x, g = nodes(n, False)
        z, h = [], []
        for start, length in ((-k, -(np.pi - k)), (-k, k / 2), (0, -k / 2), (0, np.pi)):
            z.append(start + length * x / np.pi)
            h.append(abs(length) * g / np.pi)
        z, h = np.concatenate(z), np.concatenate(h) / (2 * np.pi)
        qx, qy, qz = np.meshgrid(x, x, z, indexing="ij")
        weight = np.einsum("i,j,k->ijk", g / np.pi, g / np.pi, h)                   # even in the two parts across k
        s = np.stack([np.sin(qx), np.sin(qy), np.sin(k + qz)])
        E = np.sqrt((s ** 2).sum(0))
        w = 2 * np.sqrt(np.sin(qx / 2) ** 2 + np.sin(qy / 2) ** 2 + np.sin(qz / 2) ** 2)
        cz = np.cos(k + qz / 2) ** 2
        S = np.cos(qx / 2) ** 2 + np.cos(qy / 2) ** 2 + cz
        D = (w + E) ** 2 - np.sin(k) ** 2
        return float((weight * (((w + E) / D * s[2] / E * (1 + S - 2 * cz) + np.sin(k) / D * (1 - S)) / (2 * w) - np.sin(k) / (4 * w))).sum() / np.sin(k))
    k = 2 * np.pi / np.array([128, 64, 32, 16])
    y = {n: np.array([at(x, n) for x in k]) for n in (32, 48)}
    X = np.c_[np.ones(4), k ** 2, k ** 2 * np.log(k)]
    return {"k in 2 pi": [1 / 128, 1 / 64, 1 / 32, 1 / 16], "shift over sin k, 32 and 48 points": [y[32].tolist(), y[48].tolist()], "for long waves": float(np.linalg.lstsq(X[:3], y[48][:3], rcond=None)[0][0]), "with all four": float(np.linalg.lstsq(X, y[48], rcond=None)[0][0])}


def sheets(grid=12, part=0):
    """One of four parts of the sum for the half in its coat. The average over the axes makes the sum alike in the three parts of q, so only
    ordered triples are taken; q and -q are added."""
    net, (x, w) = Sheets(), nodes(int(grid), False)
    i, j, k = np.meshgrid(*[np.arange(len(x))] * 3, indexing="ij")
    ok = (i <= j) & (j <= k)
    i, j, k = i[ok], j[ok], k[ok]
    many = np.where((i == j) & (j == k), 1, np.where((i == j) | (j == k), 3, 6))
    q, w = np.stack([x[i], x[j], x[k]], 1)[int(part)::4], (w[i] * w[j] * w[k] * many / np.pi ** 3)[int(part)::4]
    masses = (0.,) + MASSES[:8]
    r = (slope(net, q, masses, lump=40) + slope(net, -q, masses, lump=40)) / 2
    return {"K": float(w @ r[0]), "with a weight": [[M, float(w @ (r[l + 1] - r[0] - smooth(q, M)))] for l, M in enumerate(masses[1:])]}


def join():
    out = {}
    for grid in (8, 12, 16, 20, 24):
        got = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(HERE, "out", "sheets_%d_*.json" % grid)))]
        if len(got) != 4:
            continue
        rows = [(m[0], sum(g["with a weight"][l][1] for g in got) - outside(m[0])) for l, m in enumerate(got[0]["with a weight"])]
        out[str(grid)] = {"K": sum(g["K"] for g in got) + LONG, "with a weight": fit(rows, .0501)}
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    r = globals()[a[0]](*[float(x) for x in a[1:]])
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    json.dump(r, open(os.path.join(HERE, "out", "_".join(a) + ".json"), "w"), indent=1)
    print(json.dumps(r, indent=1)[:6000])
