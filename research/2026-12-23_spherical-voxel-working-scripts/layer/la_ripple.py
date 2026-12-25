"""The layer in a medium with a ripple of its own, on the four-port net. Lines Q583 and Q584.

The medium is the one of Gozdz and Holyst (1996): energy per volume (lap f)^2 + (g2 f^2 - g0) (grad f)^2 + (f^2 - 1)^2 (f^2 + f0), with
g2 = 4 sqrt(1 + f0) + g0 + 0.01. Three nets, each on the smallest box that will do:
D   four ports; one voxel and one gap in a cube of side a, which change places from cube to cube. The published repeat is 2a.
P   six ports, G three ports; a cube of the published repeat, alike in all three directions.
2D  the four-port net again on the published repeat, without the change of sign (a second way).
flat  layers, one direction only.

scan <net> <g0> <f0> <repeat> <points a side>   finds the repeat of least energy, then the layer's thickness there.
flat                                            the same for flat layers, their energy alone.
touch <points a side> [g0] [f0] [net] [repeat]  Q584: how the electron's weight follows each dial.
Writes ripple_<...>.json, flat.json and touch_<...>.json into out/."""
import json, os, sys, time

import numpy as np
import scipy.fft as sf
from scipy.ndimage import map_coordinates, spline_filter
from scipy.optimize import brentq, minimize_scalar
from skimage.measure import marching_cubes

HERE = os.path.dirname(os.path.abspath(__file__))
FACE, SWING, LOSS = .8 / 1.4, 1.4, np.log(3)
SHARE = 5.1099895e-4 / 174.1


class Medium:
    def __init__(self, net, g0, f0, n, g2=None):
        self.net, self.g0, self.f0, self.n = net, g0, f0, n
        self.g2 = 4 * np.sqrt(1 + f0) + g0 + .01 if g2 is None else g2
        self.flip = net == "D"
        x = np.arange(n) / n
        if net == "flat":
            self.shape, self.half = (n,), (n // 2 + 1,)
            self.m = [np.arange(n // 2 + 1) * 1.]
        elif self.flip:
            self.shape = (n,) * 3
            k = np.fft.fftfreq(n, 1 / n) + .5
            self.m = [k[:, None, None], k[None, :, None], k[None, None, :]]
            self.turn = np.exp(-1j * np.pi * (x[:, None, None] + x[None, :, None] + x[None, None, :]))
        else:
            self.shape = (n,) * 3
            k = np.fft.fftfreq(n, 1 / n)
            self.m = [k[:, None, None], k[None, :, None], np.arange(n // 2 + 1)[None, None, :] * 1.]
        self.mm = sum(q ** 2 for q in self.m)

    def there(self, f):
        return sf.fftn(f * self.turn, overwrite_x=True) if self.flip else sf.rfftn(f)

    def back(self, F):
        return (sf.ifftn(F, overwrite_x=True) * self.turn.conj()).real if self.flip else sf.irfftn(F, self.shape)

    def start(self):
        X = 2 * np.pi * np.arange(self.n) / self.n
        c, s = np.cos(X), np.sin(X)
        if self.net == "flat":
            return 1.1 * c
        if self.net == "D" or self.net == "2D":
            Y = X / 2 if self.net == "D" else X
            c, s = np.cos(Y), np.sin(Y)
            m = lambda p, q, r: p[:, None, None] * q[None, :, None] * r[None, None, :]
            return 1.2 * (m(c, c, c) - m(s, s, s))
        if self.net == "P":
            return .5 * (c[:, None, None] + c[None, :, None] + c[None, None, :])
        if self.net == "G":
            m = lambda p, q: p * q
            return .8 * (s[:, None, None] * c[None, :, None] + s[None, :, None] * c[None, None, :] + s[None, None, :] * c[:, None, None])

    def slope(self, f, L):
        """The energy per volume and its slope at each point. L is the side of the box."""
        q = 2 * np.pi / L
        F = self.there(f)
        grad = [self.back(1j * q * m * F) for m in self.m]
        g2 = sum(g * g for g in grad)
        lap = self.back(-q * q * self.mm * F)
        g = self.g2 * f * f - self.g0
        v = f * f - 1
        e = lap ** 2 + g * g2 + v * v * (f * f + self.f0)
        d = -2 * g * lap - 2 * self.g2 * f * g2 + 4 * f * v * (f * f + self.f0) + 2 * f * v * v
        return float(e.mean()), 2 * q ** 4 * self.mm ** 2 * F + self.there(d)

    def settle(self, f, L, tol=1e-9, most=800, keep=7):
        q = 2 * np.pi / L
        k2 = q * q * self.mm
        P = 1 / (2 * k2 ** 2 + 6 * k2 + 5)
        xs, rs = [], []
        for it in range(most):
            e, S = self.slope(f, L)
            r = -self.back(P * S)
            left = abs(r).max()
            if left < tol:
                break
            xs.append(f), rs.append(r)
            if len(xs) > keep:
                xs.pop(0), rs.pop(0)
            if len(xs) > 1:
                D = np.array([(rs[-1] - y).ravel() for y in rs[:-1]])
                A = D @ D.T
                w = np.linalg.solve(A + 1e-13 * np.trace(A) * np.eye(len(A)), D @ rs[-1].ravel())
                step = rs[-1] - sum(wi * ((xs[-1] - x) + (rs[-1] - y)) for wi, x, y in zip(w, xs[:-1], rs[:-1]))
            else:
                step = r
            f = f + step * min(1, .3 / abs(step).max())
        return f, e, float(left), it

    def wide(self, f, pad):
        i = np.arange(-pad, self.n + pad)
        s = (-1.) ** (i // self.n) if self.flip else np.ones(len(i))
        return f[np.ix_(i % self.n, i % self.n, i % self.n)] * s[:, None, None] * s[None, :, None] * s[None, None, :]

    def normals(self, f, L, rays=4000, seed=1):
        """Points spread evenly over the middle surface, and a function that gives the medium's number along each normal: side, distances."""
        n, g, q = self.n, L / self.n, 2 * np.pi / L
        pad = n // 2
        w = self.wide(f, pad)
        v, t, _, _ = marching_cubes(w[pad:pad + n + 1, pad:pad + n + 1, pad:pad + n + 1], 0.)
        tri = v[t]
        area = np.linalg.norm(np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]), axis=1) / 2 * g * g
        rng = np.random.default_rng(seed)
        at = tri[rng.choice(len(area), rays, p=area / area.sum())]
        u = np.sort(rng.random((rays, 2)), 1)
        at = at[:, 0] * u[:, :1] + at[:, 1] * (u[:, 1:] - u[:, :1]) + at[:, 2] * (1 - u[:, 1:])
        F = self.there(f)
        c5 = spline_filter(w, 5)
        grads = [spline_filter(self.wide(self.back(1j * q * m * F), pad), 3) for m in self.m]
        look = lambda c, x, order: map_coordinates(c, (x + pad).reshape(-1, 3).T, order=order, prefilter=False).reshape(x.shape[:-1])
        for _ in range(2):
            nrm = np.stack([look(c, at, 3) for c in grads], -1)
            size = np.linalg.norm(nrm, axis=-1, keepdims=True)
            at = at - (look(c5, at, 5)[:, None] / size ** 2) * nrm / g
        nrm /= size
        return float(area.sum()), (pad - 6) * g, lambda side, h: side * look(c5, at[:, None] + side * np.asarray(h)[None, :, None] * nrm[:, None] / g, 5)

    def layer(self, f, L, fine=400, **more):
        """How thick the layer is, from face to face, and the loss on the way."""
        area, far, along = self.normals(f, L, **more)
        h = np.linspace(0, far, fine + 1)
        T, S, sides = 0, 0, []
        for side in (1, -1):
            y = along(side, h)
            hit = np.argmax(y >= FACE, axis=1)
            assert (y.max(1) >= FACE).all(), "the face is out of reach"
            i = np.arange(len(y))
            part = (FACE - y[i, hit - 1]) / (y[i, hit] - y[i, hit - 1])
            loss = 1 - np.arcsinh(SWING * np.clip(y, 0, None) / .6) / LOSS
            run = np.concatenate([np.zeros((len(y), 1)), np.cumsum((loss[:, 1:] + loss[:, :-1]) / 2 * h[1], 1)], 1)
            S = S + run[i, hit - 1] + part * h[1] * loss[i, hit - 1] / 2
            sides.append((hit - 1 + part) * h[1])
            T = T + sides[-1]
        return {"surface over side squared": area / L ** 2, "thickness, mean": float(T.mean()), "thinnest": float(T.min()), "thickest": float(T.max()), "thickest over thinnest": float(T.max() / T.min()),
                "one side, mean": float(np.mean(sides)), "one side, least and most": [float(np.min(sides)), float(np.max(sides))], "loss length, mean": float(S.mean()), "loss length, least and most": [float(S.min()), float(S.max())]}, S

    def radius(self, L):
        """Half the way from voxel to voxel."""
        return L * {"D": np.sqrt(3) / 4, "2D": np.sqrt(3) / 8, "P": .5, "G": np.sqrt(2) / 8}[self.net]

    def middle(self, L):
        """From the flat points of the boundary to the nearest voxel's middle."""
        return L * {"D": np.sqrt(3) / 4, "2D": np.sqrt(3) / 8, "P": np.sqrt(3) / 4, "G": np.sqrt(3) / 8}[self.net]

    def leak(self, f, L, sheet, deep=.95, **more):
        """The strand of section 9DI along every normal, with sheets of one thickness: the two halves' amounts next to the middle, multiplied,
        and the mean of that over the surface. The stores are followed inward to `deep` of the way to a voxel's middle."""
        _, _, along = self.normals(f, L, **more)
        n = int(deep * self.middle(L) / sheet)
        h = (np.arange(n) + .5) * sheet
        both = 1
        for side in (1, -1):
            M = 4 + SWING * along(side, h)[:, ::-1]
            both = both * amounts(M)
        return float(both.mean()), both


def amounts(M, c=.1, w=.5):
    """deep_half of ../mirror/mi_sheets.py for many strands at once: the part of the half on the sheet next to the middle."""
    a, b = 4 * c + w, w - 4 * c
    f = [np.ones(len(M)), (M[:, 0] - 4) / a]
    for i in range(1, M.shape[1]):
        f.append(((M[:, i] - 4) * f[-1] + b * f[-2]) / a)
    f = np.array(f)
    return f[-2] / np.sqrt((f[:-1] ** 2).sum(0) + (a * f[-1]) ** 2)


def best(net, g0, f0, L, n, g2=None, width=.06):
    """The box of least energy near L. If L is not between two of higher energy the box is walked downhill first."""
    M = Medium(net, float(g0), float(f0), int(n), g2)
    f = M.start()
    f, e, left, it = M.settle(f, L, 1e-6)
    keep = {"f": f}

    def energy(x):
        keep["f"], e, left, it = M.settle(keep["f"], x, 1e-8)
        return e
    a, b, c = L * (1 - width), L, L * (1 + width)
    ea, eb, ec = energy(a), energy(b), energy(c)
    for _ in range(20):
        if eb < ea and eb < ec:
            break
        if ea < ec:
            a, b, c, eb, ec = a * (1 - width), a, b, ea, eb
            ea = energy(a)
        else:
            a, b, c, ea, eb = b, c, c * (1 + width), eb, ec
            ec = energy(c)
    s = minimize_scalar(energy, bracket=(a, b, c), options=dict(xtol=1e-7))
    f, e, left, it = M.settle(keep["f"], s.x, 1e-10)
    assert abs(f).max() > .3, "nothing left but the state between"
    return M, f, float(s.x), e, left


def touch(n=24, g0=3., f0=0., net="D", L=6.28):
    """Q584: the sheet that gives the electron's weight, then one dial at a time, the net free to find its repeat again. The sheet stays."""
    t = time.time()
    M, f, L, e, left = best(net, g0, f0, L, n)
    sheet = brentq(lambda s: np.log(M.leak(f, L, s)[0] / SHARE), .04, .16, xtol=1e-5)
    w0, each = M.leak(f, L, sheet)
    lay, S = M.layer(f, L)
    R = M.radius(L)
    twice = 2 if net == "D" else 1
    out = {"net": net, "g0": g0, "f0": f0, "repeat": twice * L, "energy per volume": e, "radius": R, "faces off the middle, in radii": lay["one side, mean"] / R, "thickest over thinnest": lay["thickest over thinnest"], "sheet": float(sheet), "sheet in radii": float(sheet / R), "sheets from face to face": lay["thickness, mean"] / sheet,
           "weight over the joint's level": w0, "electron's": SHARE, "least and most over the surface, over the mean": [float(each.min() / w0), float(each.max() / w0)], "the same by the loss alone, with a factor of 1": float(np.exp(-LOSS * S / sheet).mean())}
    for name, a, b, g2 in (("g0 up 1 per cent", 1.01 * g0, f0, None), ("g0 up 1 per cent, g2 kept", 1.01 * g0, f0, M.g2), ("f0 up by 0.01", g0, f0 + .01, None), ("f0 up by 0.01, g2 kept", g0, f0 + .01, M.g2), ("g2 up 1 per cent", g0, f0, M.g2 * 1.01)):
        N, h, K, e1, left = best(net, a, b, L, n, g2)
        out[name] = {"repeat": twice * K, "energy per volume": e1, "weight changes by": N.leak(h, K, sheet)[0] / w0 - 1, "thickness changes by": N.layer(h, K)[0]["thickness, mean"] / lay["thickness, mean"] - 1}
    for name, a, b in (("g0 up 1 per cent, repeat kept", 1.01 * g0, f0), ("f0 up by 0.01, repeat kept", g0, f0 + .01)):
        N = Medium(net, a, b, n)
        h, e1, left, it = N.settle(f, L, 1e-10)
        out[name] = {"weight changes by": N.leak(h, L, sheet)[0] / w0 - 1}
    out["sheet up 1 per cent"] = M.leak(f, L, sheet * 1.01)[0] / w0 - 1
    out["seconds"] = round(time.time() - t, 1)
    json.dump(out, open(os.path.join(HERE, "out", "touch_%s%d_%g_%g.json" % ("" if net == "D" else net + "_", n, g0, f0)), "w"), indent=1)
    print(json.dumps(out, indent=1))


def flat():
    """Energies of flat layers over their repeat, for comparison."""
    out = {}
    for g0, f0 in ((3., 0.), (3.03, 0.), (3., .01)):
        M = Medium("flat", g0, f0, 64)
        s = minimize_scalar(lambda L: M.settle(M.start(), L, 1e-9)[1], bracket=(6., 7., 8.))
        out["%g, %g" % (g0, f0)] = {"repeat of least energy": float(s.x), "energy per volume": float(s.fun)}
    json.dump(out, open(os.path.join(HERE, "out", "flat.json"), "w"), indent=1)
    print(json.dumps(out))


def scan(net, g0, f0, L, n, tag=""):
    t = time.time()
    M, f, L, e, left = best(net, g0, f0, float(L), n, float(tag) if tag else None)
    twice = 2 if net == "D" else 1
    out = {"net": net, "g0": float(g0), "f0": float(f0), "g2": float(M.g2), "points a side": int(n), "repeat of least energy": twice * L, "energy per volume": e, "left": left, "largest and least of the medium's number": [float(f.max()), float(f.min())]}
    if net != "flat":
        lay, S = M.layer(f, L)
        out |= lay
        if net in ("2D", "D", "G", "P"):
            R = M.radius(L)
            out |= {"radius": R, "faces off the middle, in radii": out["one side, mean"] / R, "the same, least and most": [x / R for x in out["one side, least and most"]]}
        np.save(os.path.join("/tmp/bowork", "loss_%s_%s_%s_%s.npy" % (net, g0, f0, n)), S)
    out["seconds"] = round(time.time() - t, 1)
    json.dump(out, open(os.path.join(HERE, "out", "ripple_%s_%s_%s_%s%s.json" % (net, g0, f0, n, "_" + tag if tag else "")), "w"), indent=1)
    print(json.dumps(out), flush=True)


if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    globals()[sys.argv[1]](*[(int(x) if i == 0 else x if i == 3 else float(x)) if sys.argv[1] == "touch" else x for i, x in enumerate(sys.argv[2:])])
