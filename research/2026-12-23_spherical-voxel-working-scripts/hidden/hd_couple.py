"""Added after line Q951 was worked: with the whole last place held there are two grips on a voxel, one for each hand, and the recipe counts the pull
between those two like a pull from voxel to voxel. An offset between voxels leaves that inner pull alone. Here the two of a voxel are one pointer, and
only what is left between voxels can lock.

Out of step now means: any direction at each voxel, the same for both of its grips. The surroundings are then a 2 x 2 matrix S for each beat instead of
a number: S = -D^2 [(G^-1 + S)^-1]^+, G the mean over the net of (out^-1 - S)^-1. Two rotors held together turn as one of twice the inertia, so the
pull a grip needs is a quarter of what a single one needs.

hd_couple.py DEGREES       Writes out/couple_DEGREES.json."""
import json, math, os, sys, time

import numpy as np
from scipy.interpolate import CubicSpline

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "node"), HERE]
from hd_offset import RowOffset                              # noqa: E402
from nd_step import BEAT, STEEP, STEP, TIED, WAYS, WEIGHT, inside, levels, parts, pull, zone      # noqa: E402

GRID = np.geomspace(.3, 60, 22)


def net(deg, N=8, m=6):
    kw = {a: b for a, b in inside(STEP, STEEP, TIED, "plain").items() if a != "j"}
    T, k = parts(N, gap=False, **kw), zone(m)
    x = np.array([[1, 1], [1, -1]]) / 2 ** .5
    col = lambda s: np.kron(np.eye(N)[:, N - 1:], np.kron(np.eye(2), np.kron(x[:, s:s + 1], np.eye(2))))
    return RowOffset(np.einsum("kb,bij->kij", np.exp(1j * k @ WAYS.T), T), np.concatenate([col(0), col(1)], axis=1), 2, math.radians(deg))


def anyhow(net, D, S):
    """Pairing per grip with one direction for both grips of a voxel."""
    one = np.eye(4)
    for turn in range(6000):
        G = np.linalg.inv(net.inv - np.einsum("xab,cd->xacbd", S, one).reshape(len(S), 1, 8, 8)).mean(1).reshape(-1, 2, 4, 2, 4)
        G = np.einsum("xacbc->xab", G) / 4
        g = np.linalg.inv(np.linalg.inv(G) + S)
        new = -D * D * g.conj().swapaxes(1, 2)
        far = abs(new - S).max() / abs(new).max()
        S = S + .6 * (new - S)
        if far < 1e-6:
            break
    F = -D * np.einsum("xab,xba->x", G, -g.conj().swapaxes(1, 2)).real
    return 2 / math.pi * float(WEIGHT @ F) / 2, S, turn, float(far)


if __name__ == "__main__":
    deg, start = float(sys.argv[1]), time.time()
    R = net(deg)
    S, more, turns = -1j * np.einsum("x,ab->xab", GRID[0] ** 2 / (BEAT + GRID[0]), np.eye(2)), [], []
    for D in GRID:
        f, S, t, far = anyhow(R, D, S)
        more.append(R.alike(D) / 2 - f)
        turns.append((t, far))
        S = S * (GRID[1] / GRID[0]) ** 1
        print(round(D, 3), "alike less any way, a grip:", round(more[-1], 6), t, far, round(time.time() - start), "s", flush=True)
    fine = np.geomspace(GRID[0], GRID[-1], 3000)
    y = CubicSpline(np.log(GRID), more)(np.log(fine))
    R.gained = CubicSpline(np.log(fine), np.concatenate([[y[0] * fine[0] / 2], y[0] * fine[0] / 2 + np.cumsum(np.diff(fine) * (y[1:] + y[:-1]) / 2)]))
    out = {"degrees": deg, "D": GRID.tolist(), "alike less any way": more, "turns and rest of the sums": turns}
    for what, n, k in (("one family", 10, 8), ("three families", 10, 24)):
        r = {}
        first = 2 / (levels(n, k)["tie"] * R.start)
        for V in np.geomspace(.1, 4, 80):
            v = levels(n, k, V)
            if GRID[0] < v["tie"] / 2 < GRID[-1]:
                r[V] = 4 * pull(R, v, k, False) / v["first"]
        over = [V for V, p in r.items() if p >= 1]
        out[what] = {"start by a weak grip, V": first, "strongest that still locks voxel to voxel": max(over) if over else None, "largest pull over what it needs, past the start": max([p for V, p in r.items() if V >= first] or [0]), "by V": {str(round(a, 3)): b for a, b in r.items()}}
        print(what, {a: b for a, b in out[what].items() if a != "by V"}, flush=True)
    json.dump(out, open(os.path.join(HERE, "out", f"couple_{sys.argv[1]}.json"), "w"), indent=1)
