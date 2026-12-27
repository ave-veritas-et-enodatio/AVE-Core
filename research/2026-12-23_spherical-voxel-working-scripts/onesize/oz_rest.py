"""Light and a plain wave on foams that stand still (Q1463, Q1464, and the fourth power for Q2565).

For each foam, nine directions, both ways of swinging, wave numbers 0.2, 0.4 and 0.6: pace = 1 - b (ks)^2 - d (ks)^4, all measured from the foam's own top speed.
lent    b less that of the even wave itself. The even wave: every line holds what an even plane wave would put on it, less the gradient that makes it obey Gauss's
        rule. Its level is over the true one, by what the short waves lend. Only that part can a foam that changes quickly take away.

oz_rest.py kind voxels first count     writes out/rest_<kind>_<voxels>_<first>.json"""
import json
import os
import sys
import time
from multiprocessing import Pool

import oz_lib as oz                                                                                           # first: it holds numpy to one core each
import numpy as np

KS = np.array([0.2, 0.4, 0.6])


def even_wave(net, k):
    """the squares of the rates of the two even waves with twist k, by their own energy over their own store"""
    d = k / np.linalg.norm(k)
    p = np.linalg.svd(d[None])[2][1:]
    turn = net.Lvec @ k / 2
    a = (net.Lvec @ p.T) * np.sinc(turn / np.pi)[:, None]                    # what the wave puts on a line, seen from the line's middle
    E, C = net.ends(k), net.S0[:, None]
    a = a - E @ np.linalg.solve(E.conj().T @ (C * E), E.conj().T @ (C * a))
    B = net.ringed(k) @ a
    return np.linalg.eigvals(np.linalg.solve(a.conj().T @ (C * a), B.conj().T @ (net.K[:, None] * B))).real


def fit(squares):
    """squares of rates over k^2 at the three wave numbers -> top speed squared, b, d"""
    c = np.linalg.solve(np.vander(KS ** 2, 3, increasing=True), squares)
    s, t = c[1] / c[0], c[2] / c[0]                                          # pace = root of 1 + s k^2 + t k^4
    return c[0], -s / 2, -(t / 2 - s * s / 8)


def one(job):
    kind, n, seed = job
    x, side = oz.foams(kind, n, 1, seed)[0]
    net = oz.Net(x, side)
    light, plain, even = [], [], []
    for d in oz.ways(np.random.default_rng(1000 + seed), 9):
        W = np.array([net.light_waves(q * d)[0][:2] ** 2 / q ** 2 for q in KS])
        light += [fit(W[:, 0]), fit(W[:, 1])]
        plain.append(fit(np.array([net.plain_waves(q * d)[0][0] ** 2 / q ** 2 for q in KS])))
        even.append(fit(np.array([even_wave(net, q * d).mean() / q ** 2 for q in KS])))
    light, plain, even = map(np.array, (light, plain, even))
    return dict(seed=seed, light=light[:, 1].mean(), light_least=light[:, 1].min(), light_most=light[:, 1].max(), light_fourth=light[:, 2].mean(),
                light_fourth_range=[light[:, 2].min(), light[:, 2].max()], plain=plain[:, 1].mean(), plain_least=plain[:, 1].min(), plain_fourth=plain[:, 2].mean(),
                even=even[:, 1].mean(), lent=light[:, 1].mean() - even[:, 1].mean(), top_speed_squared=light[:, 0].mean(), least_wall=float(net.A.min()))


if __name__ == "__main__":
    kind, n, first, count = sys.argv[1], *map(int, sys.argv[2:5])
    t0 = time.time()
    with Pool(4) as pool:
        rows = pool.map(one, [(kind, n, s) for s in range(first, first + count)], chunksize=1)
    json.dump(rows, open(os.path.join(oz.OUT, f"rest_{kind}_{n}_{first}.json"), "w"), indent=1, default=float)
    m = lambda key: f"{np.mean([r[key] for r in rows]):.4f} +- {np.std([r[key] for r in rows]) / np.sqrt(max(count - 1, 1)):.4f}"
    v = [r["light"] for r in rows]
    print(f"{kind}, {count} foams of {n}: light b {m('light')} (foams {min(v):.4f} to {max(v):.4f}, single waves {min(r['light_least'] for r in rows):.4f} to "
          f"{max(r['light_most'] for r in rows):.4f}); even wave itself {m('even')}, lent {m('lent')}, that is {np.mean([r['lent'] for r in rows]) / np.mean(v):.2f} of it; "
          f"plain {m('plain')} (foams {min(r['plain'] for r in rows):.4f} to {max(r['plain'] for r in rows):.4f}, least single {min(r['plain_least'] for r in rows):.4f}); "
          f"fourth power light {m('light_fourth')} (single {min(r['light_fourth_range'][0] for r in rows):.4f} to {max(r['light_fourth_range'][1] for r in rows):.4f}), "
          f"plain {m('plain_fourth')}; top speed squared {m('top_speed_squared')}; {time.time() - t0:.0f} s")
