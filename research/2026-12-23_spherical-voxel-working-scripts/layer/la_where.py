"""Where the layer is thick and where it is thin. Lines Q581 and Q583, and the sheets' own dials for Q582 and Q584.

In the cube with a voxel at its corner the boundary's flat points lie at (1/4, 1/4, 1/4) of the side, half way between a voxel's middle and the
nearest gap's, and its most bent points at (0, 0, 1/2). By symmetry the normals there run along (1, 1, 1) and (0, 0, 1).

plain <edges in R> <points a side> <amount> <p>    the plain medium at rest at that amount.
ripple <points a side>                             the published medium at g0 = 3, f0 = 0, at its own repeat.
Thickness and nepers follow how bent the boundary is at each of 2,500 points: `rank` is Spearman's number between the two.
Writes where_<...>.json into out/."""
import json, os, sys

import numpy as np
from scipy.ndimage import map_coordinates, spline_filter
from scipy.stats import spearmanr
from skimage.measure import marching_cubes

HERE = os.path.dirname(os.path.abspath(__file__))
from la_net import Net                                       # noqa: E402
from la_ripple import FACE, LOSS, SWING, best                # noqa: E402


def look_up(net, f, side, reach):
    """Thickness, loss and bend at points spread over the middle surface, and at the two special points."""
    n, g = net.n, side / net.n
    pad = n // 2 + 6
    w = net.wide(f, pad)
    c5 = spline_filter(w, 5)
    look = lambda x: map_coordinates(c5, (x + pad).reshape(-1, 3).T, order=5, prefilter=False).reshape(x.shape[:-1])
    v, t, _, _ = marching_cubes(w[pad:pad + n + 1, pad:pad + n + 1, pad:pad + n + 1], 0.)
    tri = v[t]
    area = np.linalg.norm(np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]), axis=1)
    rng = np.random.default_rng(3)
    at = np.concatenate([[[n / 4] * 3, [0, 0, n / 2]], tri[rng.choice(len(area), 2500, p=area / area.sum())].mean(1)])
    e, I = .5, np.eye(3)

    def parts(x):
        c = look(x)
        up, dn = [np.stack([look(x + s * e * d) for d in I], -1) for s in (1, -1)]
        up2, dn2 = [np.stack([look(x + 2 * s * e * d) for d in I], -1) for s in (1, -1)]
        G = (8 * (up - dn) - (up2 - dn2)) / (12 * e)
        H = np.zeros(x.shape[:-1] + (3, 3))
        for i in range(3):
            H[..., i, i] = (-up2[..., i] - dn2[..., i] + 16 * (up[..., i] + dn[..., i]) - 30 * c) / (12 * e * e)
            for j in range(i):
                H[..., i, j] = H[..., j, i] = (look(x + e * (I[i] + I[j])) + look(x - e * (I[i] + I[j])) - look(x + e * (I[i] - I[j])) - look(x - e * (I[i] - I[j]))) / (4 * e * e)
        return c, G, H
    for _ in range(3):
        c, G, H = parts(at)
        size2 = (G * G).sum(-1, keepdims=True)
        at = at - c[:, None] / size2 * G
    c, G, H = parts(at)
    # the product of a level surface's two bends: -|bordered matrix of slopes| / |G|^4
    B = np.zeros(at.shape[:1] + (4, 4))
    B[:, :3, :3], B[:, :3, 3], B[:, 3, :3] = H, G, G
    K = -np.linalg.det(B) / (G * G).sum(-1) ** 2 / g ** 2
    nrm = G / np.linalg.norm(G, axis=-1, keepdims=True)
    h = np.linspace(0, reach, 801)
    T, S = 0, 0
    for s in (1, -1):
        y = s * look(at[:, None] + s * h[None, :, None] * nrm[:, None] / g)
        hit = np.argmax(y >= FACE, axis=1)
        assert (y.max(1) >= FACE).all()
        i = np.arange(len(y))
        part = (FACE - y[i, hit - 1]) / (y[i, hit] - y[i, hit - 1])
        loss = 1 - np.arcsinh(SWING * np.clip(y, 0, None) / .6) / LOSS
        run = np.concatenate([np.zeros((len(y), 1)), np.cumsum((loss[:, 1:] + loss[:, :-1]) / 2 * h[1], 1)], 1)
        S = S + run[i, hit - 1] + part * h[1] * loss[i, hit - 1] / 2
        T = T + (hit - 1 + part) * h[1]
    return at, nrm, K, T, S


def tell(net, f, side, reach, R, unit):
    at, nrm, K, T, S = look_up(net, f, side, reach)
    k = -K * R ** 2
    leak = np.exp(-S / unit)                                # unit: the length on which a loss of one neper falls in the middle of the layer
    order = np.argsort(k[2:]) + 2
    tenth = len(order) // 10
    return {"flat point: bend times R^2, thickness over the mean, leak over the mean": [float(k[0]), float(T[0] / T[2:].mean()), float(leak[0] / leak[2:].mean())],
            "most bent point: the same": [float(k[1]), float(T[1] / T[2:].mean()), float(leak[1] / leak[2:].mean())], "bend times R^2, mean, least and most": [float(k[2:].mean()), float(k[2:].min()), float(k[2:].max())],
            "rank of thickness with bend": float(spearmanr(k[2:], T[2:])[0]), "thickest over thinnest": float(T.max() / T.min()), "share of the leak through the flattest tenth": float(leak[order[:tenth]].sum() / leak[2:].sum()), "through the most bent tenth": float(leak[order[-tenth:]].sum() / leak[2:].sum()),
            "leak over that of an even layer": float(leak[2:].mean() / np.exp(-S[2:].mean() / unit)), "nepers, mean": float(S[2:].mean() / unit)}


def plain(R, n, amount, p):
    R, n, amount, p = float(R), int(n), float(amount), float(p)
    net = Net(R, n)
    f, cost, left, it = net.settle(net.start(amount), amount * 1.918893 / net.a)
    return {"cost": cost, "left": left} | tell(net, f, net.a, .5 * net.a, R, 1 / p)


def ripple(n):
    M, f, L, e, left = best("D", 3., 0., 6.28, int(n))
    sheet = json.load(open(os.path.join(HERE, "out", "touch_24_3_0.json")))["sheet"]
    return {"side": L, "left": left} | tell(M, f, L, .4 * L, L * np.sqrt(3) / 4, sheet / LOSS)


if __name__ == "__main__":
    r = globals()[sys.argv[1]](*sys.argv[2:])
    json.dump(r, open(os.path.join(HERE, "out", "where_" + "_".join(sys.argv[1:]) + ".json"), "w"), indent=1)
    print(sys.argv[1:], json.dumps(r, indent=1))
