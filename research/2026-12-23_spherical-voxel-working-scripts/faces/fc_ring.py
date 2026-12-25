"""An explicit wall of two-ended pieces, closed into a ring and seen in a plane. Line Q555.

N pieces stand side by side. Each has two ends, A and B, a point each, with a spring between them. Springs go from A to the next A, from B to
the next B, and crossed from A to the next B and from B to the next A. All springs are at rest in the flat wall, where like points are
one step apart and the two ends of a piece a distance d. The springs on A and on B are the same. Only the weights differ: one end is
heavier. The ring is closed with all A outside; "heavy outside" gives A the larger weight, "heavy inside" gives it to B.

At rest: the two distances from the ring's middle, for the least energy; no weight enters. In motion: every small move of every point counts,
with the pull that the bent springs already have; half a quantum for each. Three moves of the ring as a whole cost nothing.

ripples alone: in the flat wall with equal weights the moves split in two kinds. The lowest branch of the kind that bends the wall is what is
called a ripple elsewhere in this folder. With a mass of sigma (1 + z M), z the distance of the weight from the middle and M = 1 over the
ring's radius, half its quanta would change by - z M times half the sum of the rates from "heavy inside" to "heavy outside".

Usage: fc_ring.py
Writes ring.json in the current folder. Lengths in steps, rates in the root of (spring on like points / average weight of an end)."""
import json, math

import numpy as np
import scipy.linalg as la

COUNTS = (40, 80, 160)
BASE = {"thickness": .5, "rung": 1., "cross": 1., "weights": 2.}
SETS = [{}] + [{key: v} for key, vs in (("thickness", (.25, 1.)), ("rung", (.25, 4.)), ("cross", (.25, 4.)), ("weights", (1.1, 10., 1836.))) for v in vs]


def springs(N, p):
    """Pairs of points (A of piece i is i, B is N + i), strengths and lengths at rest."""
    i = np.arange(N); j = (i + 1) % N; slant = math.hypot(1, p["thickness"])
    parts = [(i, j, 1., 1.), (N + i, N + j, 1., 1.), (i, N + i, p["rung"], p["thickness"]), (i, N + j, p["cross"], slant), (N + i, j, p["cross"], slant)]
    return [np.concatenate([np.broadcast_to(x[z], N) for x in parts]) for z in range(4)]


def ring(N, p):
    a, b, k, rest = springs(N, p); turn = 2 * math.pi * np.arange(N) / N; unit = np.c_[np.cos(turn), np.sin(turn)]
    at = lambda r: np.r_[r[0] * unit, r[1] * unit]
    def energy(r):
        x = at(r); return float((k * (np.linalg.norm(x[a] - x[b], axis=1) - rest) ** 2).sum() / 2)
    r0 = N / 2 / math.pi; r = np.array([r0 + p["thickness"] / 2, r0 - p["thickness"] / 2])
    for _ in range(30):                                                        # Newton on the two distances
        h = 1e-4
        g = np.array([(energy(r + h * z) - energy(r - h * z)) / 2 / h for z in np.eye(2)])
        H = np.array([[(energy(r + h * (y + z)) - energy(r + h * (y - z)) - energy(r - h * (y - z)) + energy(r - h * (y + z))) / 4 / h ** 2 for z in np.eye(2)] for y in np.eye(2)])
        step = np.linalg.solve(H, g); r = r - step
        if abs(step).max() < 1e-12:
            break
    return r, energy(r), at(r), (a, b, k, rest)


def rates(x, wall, weights):
    """Squared rates of all small moves."""
    a, b, k, rest = wall; n = len(x); d = x[a] - x[b]; l = np.linalg.norm(d, axis=1); u = d / l[:, None]; along = u[:, :, None] * u[:, None, :]
    block = (k * (1 - rest / l))[:, None, None] * (np.eye(2) - along) + k[:, None, None] * along
    H = np.zeros((n, 2, n, 2))
    for i, j, s in ((a, a, 1), (b, b, 1), (a, b, -1), (b, a, -1)):
        np.add.at(H, (i, slice(None), j, slice(None)), s * block)
    q = np.repeat(1 / np.sqrt(weights), 2)
    return la.eigvalsh(H.reshape(2 * n, 2 * n) * q[:, None] * q[None, :])


def flat(N, p, weights):
    """The flat wall's rates at the N wave numbers of the ring: all four at each, and those of the kind that bends the wall."""
    out, bending = [], []
    d = p["thickness"]; slant = math.hypot(1, d); c, s = 1 / slant, d / slant
    for q in 2 * math.pi * np.arange(N) / N:
        e = np.exp(1j * q); H = np.zeros((4, 4), complex)                    # A along, A out, B along, B out
        for i, j, k, u, ph in ((0, 0, 1., (1, 0), e), (1, 1, 1., (1, 0), e), (0, 1, p["rung"], (0, 1), 1), (0, 1, p["cross"], (c, -s), e), (1, 0, p["cross"], (c, s), e)):
            v = np.zeros(4, complex); v[2 * i:2 * i + 2] -= u; v[2 * j:2 * j + 2] += np.array(u) * ph; H += k * np.outer(v.conj(), v)
        w = np.repeat(1 / np.sqrt(weights), 2); out.append(la.eigvalsh(H * w[:, None] * w))
        bend = np.array([[1, 0, -1, 0], [0, 1, 0, 1]]).T / math.sqrt(2); bending.append(la.eigvalsh(bend.T @ H @ bend)[0])
    return np.sqrt(np.clip(out, 0, None)), np.sqrt(np.clip(bending, 0, None))


def one(change):
    p = dict(BASE, **change); heavy, light = 2 * p["weights"] / (1 + p["weights"]), 2 / (1 + p["weights"]); z = p["thickness"] / 2 * (heavy - light) / 2
    out = {"wall": p, "weight off the middle by": z, "rows": {}}
    for N in COUNTS:
        r, energy, x, wall = ring(N, p); half = {}
        for name, w in (("heavy outside", (heavy, light)), ("heavy inside", (light, heavy)), ("alike", (1., 1.))):
            e = rates(x, wall, np.repeat(w, N)); assert e[3] > 1e-9 and abs(e[:3]).max() < 1e-7, e[:5]
            half[name] = float(np.sqrt(e[3:]).sum() / 2)
        four, ripple = flat(N, p, np.array([heavy, light])); M = 2 / (r[0] + r[1]); alone = float(ripple.sum() / 2)
        gap = half["heavy outside"] - half["heavy inside"]
        out["rows"][str(N)] = {"distances from the ring's middle": r.tolist(), "energy at rest": energy, "half quanta": half, "flat wall, half quanta": float(four.sum() / 2), "outside less inside": gap,
                               "the same times radius for each piece": gap / M / N, "ripples alone, half quanta": alone, "over ripples alone with lambda = z": gap / (-z * M * alone),
                               "share of all half quanta that ripples have": alone / float(four.sum() / 2)}
    v = [abs(out["rows"][str(N)]["the same times radius for each piece"]) for N in COUNTS]
    out["in proportion to the bend, largest departure from the longest ring"] = max(abs(x / v[-1] - 1) for x in v)
    return out


if __name__ == "__main__":
    result = [one(s) for s in SETS]
    json.dump(result, open("ring.json", "w"), indent=1)
    for r in result:
        x = r["rows"]["160"]
        print(r["wall"], "z %.4f" % r["weight off the middle by"], "over ripples alone", [round(r["rows"][str(N)]["over ripples alone with lambda = z"], 4) for N in COUNTS],
              "off proportion %.4f" % r["in proportion to the bend, largest departure from the longest ring"], "ripples' share %.3f" % x["share of all half quanta that ripples have"])
