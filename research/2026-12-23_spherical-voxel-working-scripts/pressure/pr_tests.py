"""A steady push on the voxels' surface: the calculations behind lines Q500 to Q506.

Lengths are in the net formula's own units inside and in voxel radii in every output. Rates are in surface speed over
voxel radius, and the half-full sea's energy in Planck's constant over 2 pi times that.

Usage: pr_tests.py family  <net> <grid>                     surface against space inside, along the films of one net
       pr_tests.py ripples <net> <grid> <m> <part> <of>     what ripples do to the surface, freely and with cells sealed or held
       pr_tests.py weight  <grid>                           a steady push on a stiff four-port surface
       pr_tests.py check   <grid>                           two answers known beforehand
       pr_tests.py reach   <net> <grid>                     how far a pull on the surface reaches (reported, not a line)
       pr_tests.py sea     <net> <grid> <m> <share below the balanced one>     the half-full sea's energy on one film
<net> is four, three or eight; m^3 is the number of wave vectors. Each run writes <arguments>.json in the current folder.
The films come from ../film/fm_tests.py, which needs scikit-image."""
import copy, itertools, json, math, os, sys

import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
from scipy.optimize import minimize
from scipy.sparse.linalg import eigsh, splu

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "film"))
from fm_tests import NETS, Film
from nk_tests import Surface


def balanced(net, grid):
    """The film with no bend. Its share of space inside voxels is found, not chosen."""
    return Film(net, 0, grid)


def carried(film, share):
    """The same covering carried along the family of films to another share, so that covering errors cancel in differences.
    For the four- and three-port nets. On the eight-port net the search overshoots on some coverings, so its films are built
    one by one."""
    s = copy.copy(film)
    steps = max(1, math.ceil(abs(share - film.share) / 0.021))
    for want in np.linspace(film.share, share, steps + 1)[1:]:
        s.want = want
        for _ in range(30):
            left = s.newton(False)
            if left < 1e-9:
                break
    assert left < 1e-6 and abs(s.share - share) < 1e-6, (left, s.share, share)
    s.f = Surface(s.normals(), s.T, s.X(), None, None)
    s.area, s.left = s.f.A.sum(), left
    return s


def about(s, net, grid):
    return {"net": net, "grid": grid, "points": len(s.x), "share inside": s.share, "bend": s.H0 * s.R,
            "area over space, times radius": s.area / s.V * s.R}


def family(net, grid):
    """Lines Q500 and Q501."""
    middle = balanced(net, grid)
    rows = {}
    for off in (-0.10, -0.05, 0.0, 0.03, 0.05, 0.07, 0.10):
        s = middle if off == 0 else Film(net, middle.share + off, grid) if net == "eight" else carried(middle, middle.share + off)
        rows["%+.2f" % off] = [s.share, s.area / s.V * s.R, s.H0 * s.R, s.left]
    slope = (rows["+0.07"][1] - rows["+0.03"][1]) / (rows["+0.07"][0] - rows["+0.03"][0])
    tens = [rows[k] for k in ("-0.10", "-0.05", "+0.00", "+0.05", "+0.10")]
    falls = [(b[2] - a[2]) / (b[0] - a[0]) for a, b in zip(tens, tens[1:])]
    return dict(about(middle, net, grid), **{"offset: share, surface, bend, last step of the search": rows,
                "slope of surface over twice the bend": slope / (2 * rows["+0.05"][2]), "bend's slope by interval": falls})


def centers(net):
    """Where voxels and gaps sit: where the net's formula is highest and lowest. On the eight-port net the formula is level
    along the struts, so its places are written out."""
    F, A, _ = NETS[net]
    if net == "eight":
        return np.zeros((1, 3)), math.pi * np.eye(3)
    out = []
    grid = np.array(list(itertools.product(range(8), repeat=3))) / 8 @ A
    for sign in (1, -1):
        start = grid[np.argsort(-sign * F(grid))[:40]]
        ends = [minimize(lambda x: -sign * F(x[None])[0], p, method="BFGS", options=dict(gtol=1e-10)) for p in start]
        best = min(r.fun for r in ends)
        found = []
        for r in ends:
            q = np.linalg.solve(A.T, r.x) % 1
            if r.fun < best + 1e-8 and all(abs((q - p + .5) % 1 - .5).max() > 1e-3 for p in found):
                found.append(q)
        out.append(np.array(found) @ A)
    return tuple(out)


def owners(s, places):
    """Which place each point of the covering is nearest to, with the repeat that place lies in. A point as near to two places
    as to one is shared between them. Returns lists of points, places, repeats and shares."""
    shifts = np.array(list(itertools.product(range(-2, 3), repeat=3)))
    d = np.concatenate([np.linalg.norm(s.x[:, None] - (p + shifts @ s.A)[None], axis=2) for p in places], 1)
    near = d < d.min(1)[:, None] + 1e-3 * s.R
    point, which = np.nonzero(near)
    return point, which // len(shifts), shifts[which % len(shifts)], 1 / near.sum(1)[point]


class Ripples:
    """Small outward moves u of a film with no bend, with phase k across the repeat. Values are taken times the root of each
    point's own surface, so that the plain length of a list of values is the ripple's size."""

    def __init__(self, s, net):
        self.s, self.root = s, np.sqrt(s.f.mass)
        self.voxels, self.gaps = centers(net)
        self.owner = [owners(s, self.voxels), owners(s, self.gaps)]

    def gain(self, k):
        """L: half of u L u is the surface gained."""
        f = self.s.f
        bend = f.H / f.mass
        L = self.s.flat(k) - sp.diags(4 * bend * bend * f.mass - 2 * f.bend)
        return (L.toarray() / self.root[:, None]) / self.root

    def holds(self, k, space, sides=(0, 1)):
        """The combinations of u that are kept at nought: each cell's move as a whole and, if asked, its space."""
        cols = []
        for side in sides:
            point, which, shift, part = self.owner[side]
            phase = np.exp(1j * (shift @ self.s.A) @ k)
            for c in range(len((self.voxels, self.gaps)[side])):
                w = np.zeros(len(self.root), complex)
                np.add.at(w, point, np.where(which == c, part, 0) * phase)
                w *= self.root
                cols += [w * self.s.f.D[:, a] for a in range(3)] + ([w] if space else [])
        return np.array(cols).T

    @staticmethod
    def beside(C):
        """A basis of everything at right angles to the columns of C. In the middle the voxels' moves and the gaps' moves add up
        to the same thing, so the columns are not all independent."""
        U, size, _ = la.svd(C)
        return U[:, int((size > 1e-7 * size[0]).sum()):]

    def least(self, B, C):
        Z = self.beside(C)
        return float(la.eigvalsh(Z.conj().T @ B @ Z, subset_by_index=[0, 0])[0]) * self.s.R ** 2

    def window(self, B, C):
        """The tensions, in stiffness over radius squared, between which tension times u L u plus stiffness times (L u)^2 stays
        above nought. With v = L u this asks for the ends of the inverse of L on the v that keep to the holds. None means that
        no tension of that sign upsets the surface."""
        G = la.inv(B)
        G = (G + G.conj().T) / 2
        Z = self.beside(G @ C)
        e = la.eigvalsh(Z.conj().T @ G @ Z)
        return (float(-self.s.R ** 2 / e[-1]) if e[-1] > 0 else None), (float(-self.s.R ** 2 / e[0]) if e[0] < 0 else None)


def ripples(net, grid, m, part=0, of=1):
    """Lines Q502 to Q504. Places come in pairs k and -k with the same answer; one of each pair is worked. The first place is
    the middle, where every repeat does the same."""
    s = balanced(net, grid)
    r = Ripples(s, net)
    u = (np.arange(m) + .5) / m - .5
    places = [np.array(v) @ s.B for v in itertools.product(u, repeat=3) if v[2] > 0]
    places = [np.zeros(3)] + places
    rows = []
    for n, k in enumerate(places):
        if n % of != part:
            continue
        B = r.gain(k)
        level = la.eigvalsh(B) * s.R ** 2
        rows.append({"k": np.linalg.solve(s.B.T, k).round(4).tolist(), "free": float(level[0]),
                     "free, next to nought": [float(level[level < 0].max()), float(level[level > 0].min())],
                     "sealed and held": r.least(B, r.holds(k, True)), "held only": r.least(B, r.holds(k, False)),
                     "voxels held only": r.least(B, r.holds(k, False, (0,))),
                     "window, held": r.window(B, r.holds(k, False)), "window, voxels held": r.window(B, r.holds(k, False, (0,)))})
    return dict(about(s, net, grid), voxels=len(r.voxels), gaps=len(r.gaps), rows=rows)


def weight(grid):
    """Line Q505. A steady uneven push P on the balanced four-port surface with stiffness and no tension: u = (P/stiffness) L^-2 1."""
    s = balanced("four", grid)
    f = s.f
    n = len(s.x)
    bend = f.H / f.mass
    L = s.flat(np.zeros(3)).real - sp.diags(4 * bend * bend * f.mass - 2 * f.bend)
    N = s.normals()
    slide = sp.csc_matrix(N * f.mass[:, None])
    solve = splu(sp.bmat([[L, slide], [slide.T, None]], format="csc")).solve
    w = solve(np.r_[f.mass, np.zeros(3)])[:n]
    z = solve(np.r_[f.mass * w, np.zeros(3)])[:n]
    out = about(s, "four", grid)
    out["average bend, times stiffness over P R^2"] = float(f.mass @ w / 2 / s.area / s.R ** 2)
    out["bend by place, least and most, over the average"] = [float(v / (f.mass @ w / s.area)) for v in (abs(w).min(), abs(w).max())]
    out["one sign everywhere"] = bool((w < 0).all() or (w > 0).all())
    out["share gained, times stiffness over P R^3"] = float(f.mass @ z / s.V / s.R ** 3)
    out["by tension: push for a unit of share, average bend for a unit of share"] = {}
    for tension in (-1.0, -0.5, 0.0, 1.0, 2.0, 3.0, 3.3):                      # in stiffness over radius squared
        both = sp.bmat([[L + sp.diags(tension / s.R ** 2 * f.mass), slide], [slide.T, None]], format="csc")
        v = splu(both).solve(np.r_[f.mass * w, np.zeros(3)])[:n]
        share = f.mass @ v / s.V
        out["by tension: push for a unit of share, average bend for a unit of share"]["%+.1f" % tension] = [
            float(s.R ** 3 / share), float((L @ v).sum() / 2 / s.area * s.R / share)]
    out["pushed films"] = []
    for off in (0.01, 0.02, 0.04):
        t = copy.copy(s)
        t.move((off * s.V / (f.mass @ z) * z)[:, None] * N)
        t.f = Surface(t.normals(), t.T, t.X(), None, None)
        area = t.f.A.sum()
        rate = t.waves(np.zeros(3), 6)[4]
        local = t.f.H / t.f.mass * s.R
        # point by point the bend read off a covering is rough, so it is evened out over a tenth of the radius first
        even = splu((sp.diags(t.f.mass) + (.1 * s.R) ** 2 * t.flat(np.zeros(3)).real).tocsc()).solve
        read, told = even(t.f.H), even(t.f.mass * w)
        out["pushed films"].append({"most over least bend, evened out: read off, and by the solution": [float(max(abs(q)) / min(abs(q))) for q in (read, told)],
                                    "share gained": t.share - s.share, "average bend": float(t.f.H.sum() / area * s.R),
                                    "electron's level": float(la.svdvals(rate[:2, :2])[0] * s.R),
                                    "level from four waves": float(la.svdvals(rate[:4, :4]).min() * s.R),
                                    "bend from place to place": np.quantile(local, [0, .05, .5, .95, 1]).tolist()})
    return out


def check(grid):
    """Two answers known beforehand. On a ball of radius 1 the levels of L are l(l+1) - 2, each 2l + 1 times. And the surface that
    a small move gains, measured on the moved covering, has to be half the level times the square of the move."""
    from nk_tests import even
    from scipy.spatial import ConvexHull
    q = even(np.zeros((0, 3)), lambda x: np.ones(len(x), bool), .12)
    T = ConvexHull(q).simplices.copy()
    X = q[T]
    turned = np.einsum("ij,ij->i", np.cross(X[:, 1] - X[:, 0], X[:, 2] - X[:, 0]), X.sum(1)) < 0
    T[turned] = T[turned][:, [0, 2, 1]]
    f = Surface(q, T, q[T], None, None)
    flat = np.zeros((f.n, f.n))
    for a in range(3):
        i, j = T[:, (a + 1) % 3], T[:, (a + 2) % 3]
        w = f.cot[:, a] / 2
        for row, col, sign in ((i, i, 1), (j, j, 1), (i, j, -1), (j, i, -1)):
            np.add.at(flat, (row, col), sign * w)
    bend, q = f.H / f.mass, 1 / np.sqrt(f.mass)
    ball = la.eigvalsh(q[:, None] * (flat - np.diag(4 * bend * bend * f.mass - 2 * f.bend)) * q)[:9]
    s = balanced("four", grid)
    r = Ripples(s, "four")
    e, v = la.eigh(r.gain(np.zeros(3)).real)
    rows = []
    for n in (0, 4, 6):
        u = v[:, n] / r.root
        size = .02 * s.R / abs(u).max()
        areas = []
        for sign in (1, -1):
            t = copy.copy(s)
            t.move((sign * size * u)[:, None] * s.f.D)
            areas.append(Surface(t.normals(), t.T, t.X(), None, None).A.sum())
        rows.append({"level": float(e[n] * s.R ** 2), "level from the surface gained": float((sum(areas) - 2 * s.area) / size ** 2 * s.R ** 2)})
    return dict(about(s, "four", grid), **{"ball, levels of L": ball.tolist(), "moved film": rows})


def reach(net, grid):
    """Reported, not a line. How the push that is needed for a wave of the offset grows with its wave number, for a stiff surface
    without tension whose voxels are held: push over offset = K (1 + (reach k)^2). Values in stiffness over radius cubed."""
    s = balanced(net, grid)
    r = Ripples(s, net)
    out = []
    for d in ([0, 0, 0], [1, 0, 0], [1, 1, 1]):
        for size in (0.1, 0.2) if any(d) else (0,):
            k = size * np.array(d) / max(1, np.linalg.norm(d)) / s.R
            B = r.gain(k)
            Z = r.beside(r.holds(k, False, (0,)))
            b = Z.conj().T @ (r.root * np.exp(1j * s.x @ k))
            half = B @ Z
            soft = (b.conj() @ la.solve(half.conj().T @ half, b, assume_a="pos")).real / s.V
            out.append({"direction": d, "k R": size, "push for a unit of offset": float(s.R ** 3 / soft)})
    return dict(about(s, net, grid), rows=out)


def sea(net, grid, m, off):
    """Line Q506. The energy of the half-full sea for each voxel on one film, with each rate weighed by exp(-(t rate)^2), and
    with a fixed number of waves for each voxel."""
    s = balanced(net, grid)
    voxels = NETS[net][2]
    if off:
        s = carried(s, s.share - off)
    want = 50 * voxels
    u = (np.arange(m) + .5) / m - .5
    places = [np.array(v) @ s.B for v in itertools.product(u, repeat=3) if v[2] > 0]
    e = np.array([np.sort(eigsh(s.f.squared(k), want, sigma=-.02, v0=np.ones(s.f.n) + 0j, tol=1e-9, return_eigenvectors=False)) for k in places])
    rate = np.sqrt(np.clip(e, 0, None)) * s.R
    out = about(s, net, grid)
    out["highest rate reached everywhere"] = float(rate[:, -1].min())
    for t in (0.35, 0.5, 0.7, 1.0):
        out["energy at t = %s" % t] = float(-(rate * np.exp(-(t * rate) ** 2)).sum() / len(places) / voxels)
    for number in (10, 20, 30):
        out["energy of %d waves a voxel" % number] = float(-np.sort(rate.ravel())[:number * voxels * len(places)].sum() / len(places) / voxels)
    return out


if __name__ == "__main__":
    args = sys.argv[1:]
    values = [a if a.isalpha() else float(a) if "." in a else int(a) for a in args[1:]]
    result = {"family": family, "ripples": ripples, "weight": weight, "check": check, "reach": reach, "sea": sea}[args[0]](*values)
    json.dump(result, open("_".join(args) + ".json", "w"), indent=1)
    print("_".join(args), json.dumps(result)[:1800])
