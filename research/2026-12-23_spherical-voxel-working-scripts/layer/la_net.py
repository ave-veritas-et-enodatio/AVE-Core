"""The layer between voxels and gaps on the four-port net, in the plain medium. Lines Q579 to Q582.

Lengths in edges 1/b, energy in u for each volume. One cube of the net holds one voxel and one gap; from one cube to the next voxel and gap change
places, so the medium's number f changes sign. A voxel's radius R, half the way from voxel to voxel, is sqrt(3)/4 of the cube. The medium is
brought to rest at a given amount of the state between, the mean of (1 - f^2)^2, and the cost that holds that amount is read off. States past the
smallest cost can be followed that way too. Steps are preconditioned and mixed from the last six (Anderson's rule); every gradient is exact on the grid.

run <edges in R> <points a side> <first amount> <last amount> <how many>   amounts as the thickness of a flat layer that holds as much, in edges.
Writes net_<R>_<n>_<first>.json into out/ and prints one line for each amount."""
import json, os, sys, time

import numpy as np
import scipy.fft as sf
from scipy.ndimage import map_coordinates, spline_filter
from skimage.measure import marching_cubes

HERE = os.path.dirname(os.path.abspath(__file__))
from la_flat import FACE, LOSS, SWING, rest                  # noqa: E402

AREA = 1.918893                                             # of the four-port surface in one cube, over the cube's side squared
PS = (1, 2, 3, 4, 5, 6)


class Net:
    def __init__(self, R, n):
        self.R, self.n, self.a = R, n, R * 4 / np.sqrt(3)
        x = np.arange(n) / n
        self.turn = np.exp(-1j * np.pi * (x[:, None, None] + x[None, :, None] + x[None, None, :]))
        k = 2 * np.pi * (np.fft.fftfreq(n, 1 / n) + .5) / self.a
        self.k = k
        self.kk = k[:, None, None] ** 2 + k[None, :, None] ** 2 + k[None, None, :] ** 2

    def there(self, f):
        return sf.fftn(f * self.turn, overwrite_x=True)

    def back(self, F):
        return (sf.ifftn(F, overwrite_x=True) * self.turn.conj()).real

    def start(self, thick):
        """A flat layer's course laid along the wave that has the net's shape."""
        X = np.pi * np.arange(self.n) / self.n
        c, s = np.cos(X), np.sin(X)
        m = lambda p, q, r: p[:, None, None] * q[None, :, None] * r[None, None, :]
        N = m(c, c, c) - m(s, s, s)
        g = np.sqrt((m(s, c, c) + m(c, s, s)) ** 2 + (m(c, s, c) + m(s, c, s)) ** 2 + (m(c, c, s) + m(s, s, c)) ** 2) * np.pi / self.a
        d = np.clip(N / np.maximum(g, 1e-9), -40, 40)
        return np.sign(d) * rest(abs(d), 4 * np.exp(-1 - thick))

    def settle(self, f, amount, tol=1e-9, most=600, c=4., keep=6):
        """At rest with the mean of (1 - f^2)^2 held at `amount`. Returns the state, the cost, and what is left over."""
        P = 1 / (2 * self.kk + c)
        xs, rs = [], []
        for it in range(most):
            q = 1 - f * f
            F = self.there(f)
            free = self.back(P * (2 * self.kk * F + self.there(2 * f * q * q - 4 * f ** 3 * q)))
            h = 4 * f * q
            push = self.back(P * self.there(h.copy()))
            cost = ((h * free).mean() - (amount - (q * q).mean())) / (h * push).mean()
            r = -(free - cost * push)
            left = abs(r).max()
            if left < tol:
                break
            xs.append(f)
            rs.append(r)
            if len(xs) > keep:
                xs.pop(0), rs.pop(0)
            if len(xs) > 1:
                D = np.array([(rs[-1] - y).ravel() for y in rs[:-1]])
                A = D @ D.T
                w = np.linalg.solve(A + 1e-12 * np.trace(A) * np.eye(len(A)), D @ rs[-1].ravel())
                f = xs[-1] + rs[-1] - sum(wi * ((xs[-1] - x) + (rs[-1] - y)) for wi, x, y in zip(w, xs[:-1], rs[:-1]))
            else:
                f = f + r
        return f, float(cost), float(left), it

    def energy(self, f):
        """Mean energy without the cost's part, and the amount."""
        F = self.there(f)
        grad = float((abs(F) ** 2 * self.kk).sum() / self.n ** 6)
        q = 1 - f * f
        return grad + float((f * f * q * q).mean()), float((q * q).mean())

    def wide(self, f, pad):
        """The state on the cube and `pad` points round it, with its change of sign from cube to cube."""
        i = np.arange(-pad, self.n + pad)
        s = (-1.) ** (i // self.n)
        return f[np.ix_(i % self.n, i % self.n, i % self.n)] * s[:, None, None] * s[None, :, None] * s[None, None, :]

    def leak(self, f, rays=2500, seed=1, step=.05):
        """Along the normals of the middle surface: how thick the layer is and what the wave loses on its way through."""
        F = self.there(f)
        pad = 10
        g = self.a / self.n
        w = self.wide(f, pad)
        v, t, _, _ = marching_cubes(w[pad:pad + self.n + 1, pad:pad + self.n + 1, pad:pad + self.n + 1], 0.)
        tri = v[t]
        area = np.linalg.norm(np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]), axis=1) / 2 * g * g
        rng = np.random.default_rng(seed)
        at = tri[rng.choice(len(area), rays, p=area / area.sum())]
        u = np.sort(rng.random((rays, 2)), 1)
        at = at[:, 0] * u[:, :1] + at[:, 1] * (u[:, 1:] - u[:, :1]) + at[:, 2] * (1 - u[:, 1:])
        grads = [spline_filter(self.wide(self.back(1j * k * F), pad), 3) for k in (self.k[:, None, None], self.k[None, :, None], self.k[None, None, :])]
        look = lambda c, x, order: map_coordinates(c, (x + pad).reshape(-1, 3).T, order=order, prefilter=False).reshape(x.shape[:-1])
        c5 = spline_filter(w, 5)
        nrm = np.stack([look(c, at, 3) for c in grads], -1)
        size = np.linalg.norm(nrm, axis=-1, keepdims=True)
        at = at - (look(c5, at, 5)[:, None] / size ** 2) * nrm / g             # onto the surface itself
        nrm /= size
        L, T = np.zeros(rays), np.zeros(rays)
        m = min(int(1.02 * self.a * .5 / step), int(pad * g / step) + 200)
        for side in (1, -1):
            h = np.arange(m + 1) * step
            x = at[:, None] + side * h[None, :, None] * nrm[:, None] / g
            # inside the wide cube only; beyond it the state is folded back with its sign
            cell = np.floor(x / self.n)
            s = (-1.) ** cell.sum(-1)
            y = side * s * look(c5, x - cell * self.n, 5)
            hit = np.argmax(y >= FACE, axis=1)
            assert (y.max(1) >= FACE).all()
            i = np.arange(rays)
            part = (FACE - y[i, hit - 1]) / (y[i, hit] - y[i, hit - 1])
            loss = 1 - np.arcsinh(SWING * np.clip(y, 0, None) / .6) / LOSS
            run = np.concatenate([np.zeros((rays, 1)), np.cumsum((loss[:, 1:] + loss[:, :-1]) / 2 * step, 1)], 1)
            L += run[i, hit - 1] + part * step * loss[i, hit - 1] / 2          # the loss ends at nought at the face
            T += (hit - 1 + part) * step
        return {"surface over side squared": float(area.sum() / self.a ** 2), "nepers an edge's worth, mean": float(L.mean()), "least": float(L.min()), "most": float(L.max()),
                "thickness in edges, mean": float(T.mean()), "thinnest": float(T.min()), "thickest": float(T.max()), "mean of exp(-p L)": {str(p): float(np.exp(-p * L).mean()) for p in PS},
                "error of that mean": {str(p): float(np.exp(-p * L).std() / np.sqrt(rays)) for p in PS}}


def run(R, n, first, last, many):
    net = Net(float(R), int(n))
    out, f = [], None
    for thick in np.linspace(float(first), float(last), int(many)):
        t = time.time()
        amount = thick * AREA / net.a
        f = net.start(thick) if f is None else f
        f, cost, left, it = net.settle(f, amount)
        e, v = net.energy(f)
        row = {"amount, as a flat layer's thickness in edges": float(thick), "cost": cost, "left": left, "steps": it, "energy": e, "amount": v} | (net.leak(f) if left < 1e-6 else {})
        out.append(row)
        print("%5.2f cost %.6f left %.0e steps %d  E %.7f" % (thick, cost, left, it, e), {k: round(v, 4) for k, v in row.items() if k.startswith(("nep", "thi", "surf"))}, "%.0f s" % (time.time() - t), flush=True)
        json.dump({"edges in R": float(R), "points a side": int(n), "side in edges": net.a, "rows": out}, open(os.path.join(HERE, "out", "net_%s_%s_%s.json" % (R, n, first)), "w"), indent=1)


if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    globals()[sys.argv[1]](*sys.argv[2:])
