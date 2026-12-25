"""What a slow strain of the net does to a boundary that has stiffness and nothing else. Line Q544.

strain: the net is stretched by 2 per cent along one line and squeezed across it, at the same volume, and the film settles again until
it has no bend. The search keeps the film from sliding as a whole. On a covering that is not alike on both sides of the boundary this
leaves a small bend behind, one that belongs to a slide of the whole film, with strain and without. What is left of the bend, the share
of space inside voxels, and the average of (outward direction) x (outward direction), Q, are written down. On a film without bend a
coordinate has no slope that piles up charge, so
    light:    its electric part is carried in proportion to (surface over space) x (1 - Q); a wave along z whose field points along x
              has a speed squared of one over the xx part of that (magnetic part in all of space);
    electron: its top speed along a line is its speed on the boundary times the part of (1 - Q) along that line.

slow: the three slowest ripples when neither side is held. Moved as a whole, the net costs nothing, so at a phase of nought these three
rates are nought. A covering misses that by a little, which would swamp the slow waves; that miss, and nothing else, is taken out:
L(k) less the phased copy of L(0) - (1 - P) L(0) (1 - P), with P the three moves as a whole.

exact: the same strain on the exact films (Schwarz's D stretched along a cube edge, from the formula of Weierstrass), as a second way.

Usage: st_strain.py strain <grid> | slow <grid> <way 0 to 2> | exact
Writes <arguments>.json in the current folder. Lengths in voxel radii."""
import copy, json, math, os, sys

import numpy as np
import scipy.linalg as la
import scipy.sparse as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from st_hold import WAYS, balanced_right                   # noqa: E402
from tm_film import Surface                                # noqa: E402

NAMES = ("cube edge", "face diagonal", "body diagonal")


def stretch(s, along, size):
    """The film on a net stretched by size along a line, squeezed evenly across it, at the same volume, and settled again."""
    d = np.array(along) / np.linalg.norm(along)
    F = np.eye(3) + size * (1.5 * np.outer(d, d) - .5 * np.eye(3)); F /= np.linalg.det(F) ** (1 / 3)
    t = copy.copy(s); t.A, t.x = s.A @ F.T, s.x @ F.T; t.B = 2 * math.pi * np.linalg.inv(t.A).T; t.H0 = 0.
    steps = [t.newton(True) for _ in range(12)]
    t.f = Surface(t.normals(), t.T, t.X(), None, None); t.area = t.f.A.sum()
    return t, steps[-1] / s.R


def tell(s):
    f = s.f
    Q = np.einsum("ti,tj,t->ij", f.nt, f.nt, f.A) / s.area
    bend = f.H / f.mass
    slide = f.D @ np.linalg.lstsq(f.D * np.sqrt(f.mass)[:, None], bend * np.sqrt(f.mass), rcond=None)[0]
    return {"largest bend times R": float(abs(bend).max() * s.R), "without the part that belongs to a slide of the whole film": float(abs(bend - slide).max() * s.R), "share": s.share, "surface for each voxel": s.area / 2 / s.R ** 2, "Q": Q.tolist()}


def strain(grid, size=.02):
    s = balanced_right(grid); s.newton(True); out = {"grid": grid, "size": size, "level": tell(s)}
    for name, d in (("cube edge", (1, 0, 0)), ("body diagonal", (1, 1, 1))):
        for sign in (1, -1):
            t, last = stretch(s, d, sign * size)
            out["%s, %+g" % (name, sign * size)] = dict(tell(t), **{"last step": last})
    up, down = (np.array(out["cube edge, %+g" % x]["Q"]) for x in (size, -size))
    speed = lambda Q, i: 1 / math.sqrt(1 - Q[i, i])
    parts = [(speed(Q, 0) - speed(Q, 1)) / speed(np.eye(3) / 3, 0) / size * w for Q, w in ((up, 1), (down, -1))]
    out["polarizations part by, over the strain"] = parts
    out["electron along the line, change of its top speed over the strain"] = [float(((1 - Q[0, 0]) / (2 / 3) - 1) / size * w) for Q, w in ((up, 1), (down, -1))]
    return out


def slow(grid, way):
    s = balanced_right(grid); f = s.f; q = 1 / np.sqrt(f.mass)
    def L(k):
        A = (sp.diags(q) @ (s.flat(k) + sp.diags(2 * f.bend)) @ sp.diags(q) * s.R ** 2).toarray()
        return (A + A.conj().T) / 2
    whole = la.qr(f.D / q[:, None], mode="economic")[0]                   # the three moves as a whole
    L0 = L(np.zeros(3)).real; kept = L0 - whole @ (whole.T @ L0); kept = kept - (kept @ whole) @ whole.T
    miss = L0 - kept
    out = {"grid": grid, "way": NAMES[way], "miss of the covering at nought": float(np.linalg.norm(L0 @ whole, 2)), "rates": {}, "with the miss left in": {}}
    for size in (.05, .1):
        k = size / s.R * WAYS[way]; at = np.exp(1j * s.x @ k); A = L(k)
        for name, M in (("rates", A - at[:, None] * miss * at.conj()), ("with the miss left in", A)):
            e = la.eigvalsh((M + M.conj().T) / 2, subset_by_value=(-.4, .4)); out[name][str(size)] = e[np.argsort(abs(e))][:3].tolist()
    a, b = (np.sort(np.abs(out["rates"][x])) for x in ("0.05", "0.1"))
    out["slower by"] = (b / a).tolist(); out["rates over the phase squared"] = (b / .01).tolist()
    return out


def exact(size=.02):
    """Films without bend whose outward directions cover the sphere twice, with branch points at z^8 + m z^4 + 1 = 0; m = 14 is the cube's.
    Branch points are places round which the film is its own image turned inside out, so the way between two of them is half a step of the
    net: an integral of (1 - z^2, i (1 + z^2), 2 z) / root along an arc between them, imaginary part for the four-port film. The film's
    surface over a piece of the sphere goes as (1 + |z|^2)^4 / |z^8 + m z^4 + 1|."""
    t, w = np.polynomial.chebyshev.chebgauss(4000)
    def way(path, slope, m):
        z, d = path(t), slope(t); v = np.sqrt((z ** 8 + m * z ** 4 + 1) / (1 - t * t) + 0j)
        order = np.argsort(t); flip = np.ones(len(t))                     # keep the root on one sheet
        for a, b in zip(order[:-1], order[1:]):
            flip[b] = flip[a] if (v[b] * np.conj(v[a])).real > 0 else -flip[a]
        return np.array([(w * g(z) * d / (v * flip)).sum() for g in (lambda z: 1 - z * z, lambda z: 1j * (1 + z * z), lambda z: 2 * z)]).imag
    def net(m):
        """Height of a cube's edge over its width: the half step from one branch point to the next on the same circle, and to the one above."""
        r = ((m - math.sqrt(m * m - 4)) / 2) ** .25; u = math.log(1 / r); q = 1j * math.pi / 4
        across = way(lambda t: r * np.exp(q * t), lambda t: r * np.exp(q * t) * q, m)
        along = way(lambda t: np.exp(u * t + q), lambda t: u * np.exp(u * t + q), m)
        assert abs(along[2]) < 1e-9 and abs(abs(along[0]) - abs(across[0])) < 1e-9 and abs(across[1]) < 1e-9
        return abs(across[2] / across[0])
    def upright(m):
        """The average of the squared upright part of the outward direction, over the film's surface."""
        c, wc = np.polynomial.legendre.leggauss(800); turn = np.exp(1j * (np.arange(800) + .5) * 2 * math.pi / 800)
        r2 = ((1 + c) / (1 - c))[:, None]; weight = wc[:, None] * (1 + r2) ** 4 / np.abs((np.sqrt(r2) * turn) ** 8 + m * (np.sqrt(r2) * turn) ** 4 + 1)
        return float((weight * c[:, None] ** 2).sum() / weight.sum())
    from scipy.optimize import brentq
    out = {"cube: height over width, upright part": [net(14.), upright(14.)]}; parts = []
    for z in (size, -size):
        m = brentq(lambda m: net(m) - (1 + z) / (1 - z / 2), 12, 17); Q = upright(m); across = (1 - Q) / 2
        parts.append(((1 - Q) ** -.5 - (1 - across) ** -.5) / 1.5 ** .5 / z); out["%+g" % z] = {"m": m, "upright part": Q}
    out["polarizations part by, over the strain"] = parts
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    result = {"strain": strain, "slow": slow, "exact": exact}[a[0]](*[int(x) for x in a[1:]])
    json.dump(result, open("_".join(a) + ".json", "w"), indent=1); print(json.dumps(result, indent=1))
