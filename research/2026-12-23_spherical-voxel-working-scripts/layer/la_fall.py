"""A second way for the four-port net, and what happens below the smallest cost. Lines Q579, Q581 and Q582.

The plain medium again, but at a given cost and not at a given amount; slopes by differences of the eighth order between neighboring points and
not by waves; brought to rest by letting it slide downhill (steps that shrink the energy, no mixing); and the sign change from cube to cube put
in by hand at the cube's faces. The weight is worked sheet by sheet along every normal, with the strand of section 9DI, and not from the loss
and a factor in front.

rest <edges in R> <cost> <points a side> <p> <thickness to start from>   where the medium comes to rest, and the electron's weight there.
Writes rest_<...>.json into out/."""
import json, os, sys, time

import numpy as np
from scipy.ndimage import map_coordinates, spline_filter

HERE = os.path.dirname(os.path.abspath(__file__))
from la_net import Net                                       # noqa: E402  only its starting shape and its points on the surface
from la_ripple import SHARE, SWING, amounts                  # noqa: E402
from skimage.measure import marching_cubes                   # noqa: E402

STAR = np.array([-205 / 72, 8 / 5, -1 / 5, 8 / 315, -1 / 560])


def bent(f, g):
    """The slope's slope, summed over the three directions."""
    out = 3 * STAR[0] * f
    for axis in range(3):
        for d in (1, 2, 3, 4):
            a = np.roll(f, d, axis)
            b = np.roll(f, -d, axis)
            s = [slice(None)] * 3
            s[axis] = slice(0, d)
            a[tuple(s)] *= -1
            s[axis] = slice(-d, None)
            b[tuple(s)] *= -1
            out += STAR[d] * (a + b)
    return out / g ** 2


def slide(f, g, cost, tol=2e-7, most=6000, stop=.02):
    """Downhill with a memory of the last step (a heavy ball that is stopped whenever it runs uphill)."""
    dt = .9 / (4 * 3 * 2.9 / g ** 2 / 2 + 6)
    v = np.zeros_like(f)
    for it in range(most):
        q = 1 - f * f
        F = -(-2 * bent(f, g) + 2 * f * q * q - 4 * f ** 3 * q - 4 * cost * f * q)
        if (F * v).sum() < 0:
            v[:] = 0
        v = .985 * v + dt * F
        f = f + v
        if it % 50 == 0:
            left = abs(F).max()
            if left < tol or abs(f).max() < stop:
                break
    return f, float(abs(F).max()), it


def rest(R, cost, n, p, thick):
    t = time.time()
    R, cost, n, p, thick = float(R), float(cost), int(n), float(p), float(thick)
    net = Net(R, n)
    g = net.a / n
    f, left, it = slide(net.start(thick), g, cost)
    out = {"edges in R": R, "cost": cost, "points a side": n, "start": thick, "left": left, "steps": it, "largest of the medium's number": float(abs(f).max()), "amount": float(((1 - f * f) ** 2).mean() * net.a / 1.918893)}
    if out["largest of the medium's number"] > .9:
        pad = 12
        w = net.wide(f, pad)
        v, tr, _, _ = marching_cubes(w[pad:pad + n + 1, pad:pad + n + 1, pad:pad + n + 1], 0.)
        tri = v[tr]
        area = np.linalg.norm(np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]), axis=1)
        rng = np.random.default_rng(5)
        at = tri[rng.choice(len(area), 2500, p=area / area.sum())].mean(1)
        c5 = spline_filter(w, 5)
        look = lambda x: map_coordinates(c5, (x + pad).reshape(-1, 3).T, order=5, prefilter=False).reshape(x.shape[:-1])
        e = .05
        for _ in range(3):
            nrm = np.stack([(look(at + e * d) - look(at - e * d)) / (2 * e) for d in np.eye(3)], -1)
            size = np.linalg.norm(nrm, axis=-1, keepdims=True)
            at = at - look(at)[:, None] / size ** 2 * nrm
        nrm /= size
        sheet = np.log(3) / p
        h = (np.arange(int(.95 * R / sheet)) + .5) * sheet / g
        both = 1
        for side in (1, -1):
            x = at[:, None] + side * h[None, :, None] * nrm[:, None]
            cell = np.floor(x / n)
            both = both * amounts(4 + SWING * (side * (-1.) ** cell.sum(-1) * look(x - cell * n))[:, ::-1])
        out |= {"p": p, "weight over the electron's": float(both.mean() / SHARE), "least and most over the surface, over the mean": [float(both.min() / both.mean()), float(both.max() / both.mean())]}
    out["seconds"] = round(time.time() - t, 1)
    json.dump(out, open(os.path.join(HERE, "out", "rest_%g_%g_%d_%g_%g.json" % (R, cost, n, p, thick)), "w"), indent=1)
    print(json.dumps(out), flush=True)


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
