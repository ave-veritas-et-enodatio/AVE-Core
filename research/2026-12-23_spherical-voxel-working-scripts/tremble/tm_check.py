"""Second ways for the trembling boundary. Each part writes check_<part>.json in the current folder.

Usage: tm_check.py ball            ripples of a ball with stiffness alone: (l-1) l (l+1) (l+2), and its energy
       tm_check.py tube            ripples of a tube held by tension, against the published formula, by numbers on a covering
       tm_check.py level <grid>    on the level film the ripples' operator is the square of the one of section 9DA
       tm_check.py size <grid>     what a ripple does to surface, electron and light, with the ripple half as large"""
import json, sys
import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
from tm_film import Bent, Ripples, Surface


class Shape:
    """A closed or repeating covering with what Bent needs of a film."""
    def __init__(self, x, T, S, A, N):
        self.x, self.T, self.S, self.A, self.R = x, T, S, A, 1.
        self.f = Surface(N, T, x[T] + S @ A, None, None)

    def flat(self, k):
        f = self.f; I, J, V = [], [], []
        for a in range(3):
            i, j = (a + 1) % 3, (a + 2) % 3; ti, tj = f.T[:, i], f.T[:, j]
            r = np.exp(1j * (self.S[:, j] - self.S[:, i]) @ self.A @ k); w = f.cot[:, a] / 2
            I += [ti, tj, ti, tj]; J += [ti, tj, tj, ti]; V += [w + 0j, w + 0j, -w * r, -w * r.conj()]
        return sp.csc_matrix((np.concatenate(V), (np.concatenate(I), np.concatenate(J))), (f.n, f.n))


def ball():
    from nk_tests import even
    from scipy.spatial import ConvexHull
    out = []
    for step in (.12, .09, .07):
        q = even(np.zeros((0, 3)), lambda x: np.ones(len(x), bool), step)
        T = ConvexHull(q).simplices.copy(); X = q[T]
        turned = np.einsum("ij,ij->i", np.cross(X[:, 1] - X[:, 0], X[:, 2] - X[:, 0]), X.sum(1)) < 0
        T[turned] = T[turned][:, [0, 2, 1]]
        s = Shape(q, T, np.zeros((len(T), 3, 3), int), np.eye(3), q)
        b = Bent(s, np.full(len(q), 2.)); r = np.sqrt(s.f.mass)
        e = la.eigvalsh(b.ripple(np.zeros(3)).toarray().real / r[:, None] / r)
        out.append({"points": len(q), "energy over 8 pi": b.energy() / 8 / np.pi,
                    "levels, least and most of each set (0, 0, 24, 120, 360)": [[float(e[l * l]), float(e[(l + 1) ** 2 - 1])] for l in range(5)]})
    return out


def tube(around=48, along=24, length=2.2):
    """A tube of radius 1 with stiffness 1 and tension one half, which stands by itself. Published: (m^2 - 1)^2 + q^2 (q^2 + 2 m^2)."""
    a = 2 * np.pi * (np.arange(around)[None] + .5 * (np.arange(along)[:, None] % 2)) / around
    z = np.repeat(np.arange(along)[:, None] * length / along, around, 1)
    x = np.stack([np.cos(a), np.sin(a), z], -1).reshape(-1, 3); T, S = [], []
    for j in range(along):
        up, over = (j + 1) % along, int(j + 1 == along)
        for i in range(around):
            p, q = i, (i + 1) % around
            # the next ring is turned by half a step, one way after an even ring and the other way after an odd one
            left = i if j % 2 == 0 else (i + 1) % around
            here, there, above = j * around + p, j * around + q, up * around + left
            T.append([here, there, above]); S.append([[0, 0, 0], [0, 0, 0], [0, 0, over]])
            nxt = up * around + (left + 1) % around
            T.append([there, nxt, above]); S.append([[0, 0, 0], [0, 0, over], [0, 0, over]])
    N = x * [1, 1, 0]
    s = Shape(x, np.array(T), np.array(S), np.diag([10., 10., length]), N)
    X = x[s.T] + s.S @ s.A
    assert (np.einsum("ij,ij->i", np.cross(X[:, 1] - X[:, 0], X[:, 2] - X[:, 0]), X.mean(1) * [1, 1, 0]) > 0).all()
    b = Bent(s, np.ones(len(x))); r = np.sqrt(s.f.mass); out = []
    for phase in (.0, .25, .5):
        k = np.array([0, 0, phase * 2 * np.pi / length])
        e = la.eigvalsh(b.ripple(k, 1., .5).toarray() / r[:, None] / r)[:14]
        want = sorted((m * m - 1) ** 2 + q * q * (q * q + 2 * m * m) for m in range(-9, 10) for n in range(-4, 5) for q in [2 * np.pi * (n + phase) / length])[:14]
        out.append({"phase": phase, "found": e.round(4).tolist(), "published": np.round(want, 4).tolist()})
    return {"points": len(x), "surface over 2 pi length": float(s.f.A.sum() / 2 / np.pi / length), "rows": out}


def level(grid):
    from tm_shake import film
    b, push = film(grid, 0.); s = b.film; r = Ripples(s, "four"); out = []
    for k in (np.zeros(3), np.array([.2, .31, -.17]) / s.R):
        Q = b.ripple(k, 1., 0., push).toarray() / r.root[:, None] / r.root; L = r.gain(k)
        out.append(float(abs(Q - L @ L).max() / abs(Q).max()))
    return {"grid": grid, "largest difference over largest entry": out}


def size(grid):
    from tm_shapes import modes
    out = {}
    for largest in (.03, .015):
        d = modes(grid, 60, "voxels", largest, 1, 6)
        O = np.array(d["level"], float)
        out[str(largest)] = [((np.array(r["up"], float) + np.array(r["down"], float) - 2 * O) / 2 / r["size"] ** 2)[[0, 1, 2, 4, 5]].tolist() for r in d["rows"]]
    a, b = (np.array(out[k]) for k in out)
    return {"grid": grid, "surface, bend, level, electron's speed squared, light's carrying: at rest per square of size": out,
            "largest change, over the largest entry of each": (abs(a - b).max(0) / abs(a).max(0)).tolist()}


if __name__ == "__main__":
    part = sys.argv[1]; result = {"ball": ball, "tube": tube, "level": level, "size": size}[part](*map(int, sys.argv[2:]))
    json.dump(result, open("check_" + "_".join(sys.argv[1:]) + ".json", "w"), indent=1)
    print(json.dumps(result, indent=1)[:3500])
