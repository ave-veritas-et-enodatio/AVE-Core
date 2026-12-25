"""How hard do the voxels' steps hold a pattern in its place? A chain of balls joined by springs over a wavy ground, at rest. The pattern: over its length the chain slips by one wave of the ground.
Energy: half of (the stretch of each spring) squared, plus (1 - cos of each ball's place)/w^2. In the smooth limit the pattern is w balls wide. The holding is the step in energy between a pattern that sits
on a ball and one that sits between two. Exact to rounding (Newton's method at rest); nothing moves in time.  Prints and writes chain.json"""
import json, math
import numpy as np
from scipy.linalg import solve_banded


def rest(width, on_a_ball, half=60):
    """The chain at rest with the pattern's middle on a ball or between two. Extended precision for the sums."""
    n = np.arange(-half, half + 1) if on_a_ball else np.arange(-half, half) + 0.5
    u = 4 * np.arctan(np.exp(n / width))
    v = 1 / width ** 2
    for _ in range(60):
        left, right = np.concatenate([[0.0], u[:-1]]), np.concatenate([u[1:], [2 * math.pi]])
        pull = left + right - 2 * u - v * np.sin(u)
        if on_a_ball:
            pull[half] = math.pi - u[half]                    # held on top; by symmetry nothing pulls there
        bands = np.zeros((3, len(u)))
        bands[0, 1:], bands[2, :-1], bands[1] = 1, 1, -2 - v * np.cos(u)
        if on_a_ball:
            bands[1, half], bands[0, half + 1], bands[2, half - 1] = -1, 0, 0
        change = solve_banded((1, 1), bands, -pull)
        u = u + change
        if np.abs(change).max() < 1e-15:
            break
    if on_a_ball:
        left, right = np.concatenate([[0.0], u[:-1]]), np.concatenate([u[1:], [2 * math.pi]])
        assert abs((left + right - 2 * u - v * np.sin(u))[half]) < 1e-12
    long = u.astype(np.longdouble)
    whole = np.concatenate([[np.longdouble(0)], long, [2 * np.longdouble(np.pi)]])
    return (np.diff(whole) ** 2 / 2).sum() + (2 * np.sin(long / 2) ** 2).sum() * np.longdouble(v)


if __name__ == "__main__":
    out = {"rows": []}
    print(" width   energy        holds with     as a share      e^(-pi^2 w)   share over that")
    for width in (0.6, 0.8, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0):
        ball, between = rest(width, True), rest(width, False)
        share = float(abs(ball - between) / between)
        out["rows"].append(dict(width=width, energy=float(between), holds=float(ball - between), share=share, ratio=share / math.exp(-math.pi ** 2 * width)))
        print("%5.2f  %12.8f  %13.4e  %13.4e  %13.4e  %9.2f" % (width, between, ball - between, share, math.exp(-math.pi ** 2 * width), out["rows"][-1]["ratio"]))
    rows = {r["width"]: r for r in out["rows"]}
    out["slope, share"] = (math.log(rows[3.0]["share"]) - math.log(rows[1.0]["share"])) / 2
    out["slope, energy"] = (math.log(rows[3.0]["holds"]) - math.log(rows[1.0]["holds"])) / 2
    out["asked"] = -math.pi ** 2
    print("fall for each ball of width, between 1 and 3: e^%.3f as a share, e^%.3f as an energy; -pi^2 = %.3f; off by %.1f and %.1f per cent" % (
        out["slope, share"], out["slope, energy"], -math.pi ** 2, 100 * (out["slope, share"] / -math.pi ** 2 - 1), 100 * (out["slope, energy"] / -math.pi ** 2 - 1)))
    out["wide"] = {}
    for name, size in (("electron", 386.15927e-15), ("proton", 0.8409e-15)):
        for grain in (5e-28, 3.5e-29):
            wide = size / grain
            out["wide"]["%s %g" % (name, grain)] = dict(voxels=wide, ten_to=-math.pi ** 2 * wide / math.log(10))
            print("%-8s at a spacing of %g m: %.2e voxels wide, held by ten to the minus %.1e" % (name, grain, wide, math.pi ** 2 * wide / math.log(10)))
    json.dump(out, open("chain.json", "w"), indent=1)
