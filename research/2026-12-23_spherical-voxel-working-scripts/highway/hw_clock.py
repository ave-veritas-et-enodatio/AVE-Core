"""Q1206: energy that is kept only up to whole turns of a clock.

The published walk of ticks that gives each half its law (Bialynicki-Birula 1994; D'Ariano and Perinotti 2014): on the body-centered net, in one tick, a wave exp(i k x) turns by w with
    cos w = cx cy cz - h sx sy sz,   c = cos(k_i/sqrt3), s = sin(k_i/sqrt3), h = +1 or -1 the hand.
Light on the same clock is the pair of halves of Bisio, D'Ariano and Perinotti: beat 2 w(k/2).
Out of nothing: a half with k1, an antihalf with k2 and one light quantum with -(k1+k2). With a clock the beats need only add to a whole turn, 2 pi a tick.
Counted: the share of all choices of k1, k2 whose beats add to more than a whole turn. Since the sum starts at 0 and goes past 2 pi without a gap, choices that hit it exactly are then there.
Nothing is stepped in time.
"""
import json, os
import numpy as np
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
rng = np.random.default_rng(1206)
ALPHA = 1 / 137.035999


def w(x, h):                                                                                      # x = k/sqrt3
    c, s = np.cos(x).prod(-1), np.sin(x).prod(-1); return np.arccos(np.clip(c - h * s, -1, 1))


G = np.array([[a, b, 0] for a in (1, -1) for b in (1, -1)] + [[a, 0, b] for a in (1, -1) for b in (1, -1)] + [[0, a, b] for a in (1, -1) for b in (1, -1)]) * np.pi   # the twelve shortest repeats in x


def fold(x):                                                                                      # back into the first zone, |x_i| + |x_j| <= pi
    for _ in range(4):
        x = x - 2 * np.pi * np.round(x / (2 * np.pi)); d = (x[:, None] * G[None]).sum(-1) - (G ** 2).sum(-1) / 2; j = d.argmax(1); far = d[np.arange(len(x)), j] > 1e-12
        x = np.where(far[:, None], x - G[j], x)
    return x


if __name__ == "__main__":
    n = 400000; a, b = [fold(rng.uniform(-np.pi, np.pi, (n, 3))) for _ in range(2)]; c = fold(-(a + b)); out = {}
    assert (np.abs(a)[:, :2].sum(1) <= np.pi + 1e-9).all()
    g = rng.uniform(-np.pi, np.pi, (2000, 3)); out["law of long waves: w over |k|"] = [float(x) for x in np.percentile(w(1e-3 * g / np.linalg.norm(g, axis=1)[:, None], 1) / (1e-3 * np.sqrt(3)), [0, 100])]
    out["quickest beat of a half, turns a tick"] = float(max(w(a, 1).max(), w(a, -1).max()) / (2 * np.pi)); out["quickest beat of light by its pair law"] = float(max(2 * w(c / 2, h).max() for h in (1, -1)) / (2 * np.pi))
    for name, h1, h2, hl in (("both of one hand", 1, 1, 1), ("hand and other hand", 1, -1, 1), ("both of the other hand", -1, -1, 1)):
        tot = w(a, h1) + w(b, h2) + 2 * w(c / 2, hl); out["share past a whole turn, " + name] = float((tot > 2 * np.pi).mean())
        sharp = np.abs(tot - 2 * np.pi) < .05; out["share within 0.05 of a whole turn, " + name] = float(sharp.mean())
    # how many quanta a whole turn has to cost, if each one more brings one more factor 1/137
    for d, nm in ((5e-28, "5e-28"), (3.5e-29, "3.5e-29"), (1.616255e-35, "Planck")):
        c0 = 2.99792458e8; tick = d / c0; turn = 2 * np.pi * 1.054571817e-34 / tick; made = turn / d ** 3 * 4.35e17 / tick                                                # J per m^3 if every voxel made one whole turn's worth of energy each tick since the start
        light = 4.2e-14                                                                           # J per m^3, the whole of the microwave background: a dark sky allows no more
        out["quanta to a whole turn, voxels %s m" % nm] = {"rate allowed for each voxel and tick, log10": float(np.log10(light / made)), "powers of 1/137": float(np.log10(made / light) / np.log10(1 / ALPHA))}
    json.dump(out, open(os.path.join(OUT, "clock.json"), "w"), indent=1); print(json.dumps(out, indent=1))
