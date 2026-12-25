"""A wave that digs its own hole in the bias (Q1604, Q1605).

Whole weight = N times the wave's level + what the changed bias costs (its slope and its bowl), each counted once.
The bowl is the textbook's, (lam/4)(phi^2 - v^2)^2, and the sea's share is left out.
First way: slide the bias downhill until wave and bias agree. Second way: the best of a three-number family of shapes.
Checks: the stretching rule (slope + 3 x bowl = what the wave has in motion) and two grids.
Units: v = 246.22 GeV is one. Grip = free weight over 174.1 GeV.
"""
import math
import sys

import numpy as np
from scipy.linalg import eigh_tridiagonal, solve_banded
from scipy.optimize import brentq, minimize

from le_lib import BIAS, LAM, ME, MT, V, save

BOX = 20.0


class Radial:
    """G sits on odd points, F on even points of one fine grid, so that no spurious levels appear."""

    def __init__(self, step):
        self.d = step / 2
        self.n = 2 * int(round(BOX / step))
        self.x = self.d * np.arange(1, self.n + 1)
        x, odd = self.x, np.arange(self.n) % 2 == 0      # index 0 is the first G point
        self.sign = np.where(odd, 1.0, -1.0)
        # E F = -m F + x d/dx (G/x);  the link between a G point and an F point next to it, made symmetric
        link = np.empty(self.n - 1)
        for i in range(self.n - 1):
            xf, xg = (x[i + 1], x[i]) if i % 2 == 0 else (x[i], x[i + 1])
            link[i] = (-1 if i % 2 == 0 else 1) * xf / xg / step
        self.link = link

    def wave(self, chi, g, near=None):
        """Lowest level above nought and the two densities on every point, each summing to its share of one wave.
        near: a level and its vector from a moment ago; then the level is followed by inverse steps, which is quick."""
        if near is None:
            level, vec = eigh_tridiagonal(g * chi * self.sign, self.link, select="v", select_range=(1e-9, 1.5 * g))
            level, raw = level[0], vec[:, 0]
        else:
            level, raw = near
            band = np.zeros((3, self.n))
            band[0, 1:] = band[2, :-1] = self.link
            for _ in range(2):
                band[1] = g * chi * self.sign - level * (1 + 1e-12) - 1e-13
                raw = solve_banded((1, 1), band, raw, check_finite=False)
                raw /= np.linalg.norm(raw)
                level = np.sum(g * chi * self.sign * raw ** 2) + 2 * np.sum(self.link * raw[1:] * raw[:-1])
        self.near = (level, raw)
        psi = raw ** 2 / (2 * self.d)                     # density in x on its own points
        x = self.x
        up = np.interp(x, x[0::2], psi[0::2] / x[0::2] ** 2) * x ** 2
        down = np.interp(x, x[1::2], psi[1::2] / x[1::2] ** 2) * x ** 2
        down[0] = down[1] * (x[0] / x[1]) ** 4
        return level, up, down

    def cost(self, chi):
        x = self.x
        edge = np.concatenate(([chi[0]], chi, [1.0]))
        rim = np.concatenate(([0.0], x, [x[-1] + self.d]))
        slope = 4 * math.pi * np.sum(0.5 * (np.diff(edge) / self.d) ** 2 * (0.5 * (rim[1:] + rim[:-1])) ** 2) * self.d
        bowl = 4 * math.pi * np.sum(x ** 2 * LAM / 4 * (chi ** 2 - 1) ** 2) * self.d
        return slope, bowl

    def settle(self, g, waves, chi, steps=6000, dt=None):
        x, d = self.x, self.d
        dt = dt or min(0.6, 25 / (waves ** 0.5 * g ** 2))     # a strong grip needs small steps downhill
        band = np.zeros((3, self.n))
        band[0, 1:] = -1 / d ** 2
        band[2, :-1] = -1 / d ** 2
        band[1] = 1 / dt + 2 / d ** 2 + 2 * LAM
        last, near = 1e9, None
        for k in range(steps):
            level, up, down = self.wave(chi, g, near)
            near = self.near if k % 200 else None        # looked up afresh now and then, so that no other level slips in
            w = x * (chi - 1)
            dens = g * waves * (up - down) / (4 * math.pi * x ** 2)
            force = -x * (LAM * chi * (chi ** 2 - 1) + dens) + 2 * LAM * w
            chi = 1 + solve_banded((1, 1), band, w / dt + force) / x
            if k % 25 == 24:
                total = waves * level + sum(self.cost(chi))
                if abs(total - last) < 1e-9 * total:
                    break
                last = total
        level, up, down = self.wave(chi, g)
        slope, bowl = self.cost(chi)
        motion = waves * (level - g * np.sum(chi * (up - down)) * d)
        return dict(level=level, slope=slope, bowl=bowl, motion=motion, total=waves * level + slope + bowl, chi=chi, rounds=k + 1)


def start(grid, size=0.7):
    return 1 - 1.0 / (1 + np.exp((grid.x - size) / 0.25))


def report(res, g, waves, grid):
    chi = res["chi"]
    half = np.interp(0.5, chi, grid.x) if chi[0] < 0.5 else 0.0
    return {"whole weight, GeV": res["total"] * V, "the same over the free weight": res["total"] / (waves * g),
            "trapped rate over the free one": res["level"] / g, "hole's share of the whole": (res["slope"] + res["bowl"]) / res["total"],
            "bias at the middle": float(chi[0]), "radius at half the bias, 1e-19 m": float(half) / V * 1.973269804e-16 / 1e-19,
            "stretching rule, slope + 3 bowl over motion": (res["slope"] + 3 * res["bowl"]) / res["motion"], "rounds": res["rounds"]}


def family(grid, g, waves, guess):
    """Best of the shapes 1 - A / (1 + exp((x - R)/w))."""
    def total(p):
        depth, size, soft = p[0], abs(p[1]), abs(p[2]) + 0.02
        chi = 1 - depth / (1 + np.exp(np.clip((grid.x - size) / soft, -200, 200)))
        level = grid.wave(chi, g)[0]
        return waves * level + sum(grid.cost(chi))
    best = minimize(total, guess, method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-7, maxiter=250))
    return best.fun, best.x


if __name__ == "__main__":
    waves = int(sys.argv[1])
    grips = {1: [4, 4.5, 5, 6, 7, 8, 10, 14], 2: [3, 3.5, 4, 5, 6, 8, 12], 6: [2.25, 2.75, 3, 3.5, 4, 6, 10]}[waves]
    grid, fine = Radial(0.02), Radial(0.01)
    rows, chi = {}, start(grid)
    totals = []
    for y in reversed(grips):
        g = y / math.sqrt(2)
        res = grid.settle(g, waves, chi)
        chi = res["chi"]
        rows[str(y)] = report(res, g, waves, grid)
        totals.append((y, res["total"] / (waves * g), res["chi"]))
    # the grip from which on the whole is lighter than the free waves
    totals.sort(key=lambda t: t[0])
    pair = [(a, b) for a, b in zip(totals, totals[1:]) if a[1] > 1 >= b[1]]
    out = {"waves that share the hole": waves, "by grip": dict(sorted(rows.items(), key=lambda kv: float(kv[0])))}
    if pair:
        (y0, _, _), (y1, _, seed) = pair[0]
        ratio = lambda y, gr, s: gr.settle(y / math.sqrt(2), waves, s)["total"] / (waves * y / math.sqrt(2)) - 1
        edge = brentq(lambda y: ratio(y, grid, seed), y0, y1, xtol=1e-3)
        res = grid.settle(edge / math.sqrt(2), waves, seed)
        fine_seed = np.interp(fine.x, grid.x, res["chi"])
        res_f = fine.settle(edge / math.sqrt(2), waves, fine_seed)
        shape, at = family(grid, edge / math.sqrt(2), waves, [1.0, 0.8, 0.3])
        out["least grip that gains"] = {"grip": edge, "free weight of one wave, GeV": edge * BIAS, **report(res, edge / math.sqrt(2), waves, grid),
                                        "whole weight on a grid twice as fine, over this one": res_f["total"] / res["total"],
                                        "whole weight, best of a three-number family, over this one": shape / res["total"], "that family's numbers": list(map(float, at)),
                                        "whole over the bias's level": res["total"] * V / BIAS, "whole over the electron's weight": res["total"] * V / ME,
                                        "least grip over the top quark's, over the electron's": [edge / (MT / BIAS), edge / (ME / BIAS)]}
    save("hole_%d" % waves, out)
