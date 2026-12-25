"""When does the trembling alone put all heavy ends on one side? Added after line Q556 gave two answers. 

A flat wall of two-ended pieces on a square grid, points and springs only, every point free to move in all three directions. Springs run in each
face from like end to like end (to the four next pieces with strength 1, to the four on the slant with strength "slant"), through the wall
(the piece itself, "rung") and crossed from an end to the unlike ends of the four next pieces ("cross"). All are at rest in the flat wall,
and the same for both kinds of end.

A rule (by hand, to second order in the difference of the weights): with weights m (1 + e_i) on the points, half the quanta change by a part
that does not depend on the arrangement, plus

    1/32 sum over pairs of waves a, b of |<a| e |b>|^2 (w_a - w_b)^2 / (w_a + w_b),

which is never less than nought. The best arrangement mixes only waves that have the same rate. J(q) below is this sum for heavy ends whose side
changes with wave number q, for each piece and for a difference of one; all on one side is q = 0, by turns the corner of the square.

rule     checks the rule on a small wall, against the sum of all rates.
map      where the least J lies, for many strengths of the springs: on one side if at q = 0.
tube     the same wall rolled into a long tube, weights 2 to 1: heavy ends outside against inside.
full     all rates of a wall of 16 by 16 pieces with weights 2 to 1 or 10 to 1, for the arrangements of fc_sort.py.

Usage: fc_ends.py rule | map <thickness in per cent of a step> | full <cross in per cent> <weights 2 or 10> |
       tube <cross in per cent> <thickness in per cent> | together
Writes ends_<arguments>.json in the current folder. Rates in the root of (spring from like end to like end / mean weight of an end)."""
import glob, json, math, sys

import numpy as np
import scipy.linalg as la

from fc_sort import arrangements


def bonds(d, rung, cross, slant=.5):
    """For each kind of spring: which end, which end, how many steps along x and y, strength, direction."""
    out = [(0, 1, 0, 0, rung, (0, 0, -1))]
    for x, y in ((1, 0), (0, 1)):
        out += [(e, e, x, y, 1., (x, y, 0)) for e in (0, 1)] + [(0, 1, x, y, cross, (x, y, -d)), (1, 0, x, y, cross, (x, y, d))]
    for x, y in ((1, 1), (1, -1)):
        out += [(e, e, x, y, slant, (x, y, 0)) for e in (0, 1)]
    return [(a, b, x, y, k, np.array(u) / np.linalg.norm(u)) for a, b, x, y, k, u in out]


def springs(kx, ky, wall):
    """The spring matrix for a wave (kx, ky): 6 by 6, three moves of A and three of B."""
    H = np.zeros(np.shape(kx) + (6, 6), complex)
    for a, b, x, y, k, u in wall:
        v = np.zeros(np.shape(kx) + (6,), complex); v[..., 3 * a:3 * a + 3] -= u; v[..., 3 * b:3 * b + 3] += np.exp(1j * (kx * x + ky * y))[..., None] * u
        H += k * np.einsum("...i,...j->...ij", v.conj(), v)
    return H


def pull(wall, m=24):
    """J(q) on the grid of m by m wave numbers."""
    k = 2 * math.pi * np.arange(m) / m; kx, ky = np.meshgrid(k, k, indexing="ij")
    e, v = np.linalg.eigh(springs(kx, ky, wall)); w = np.sqrt(np.clip(e, 0, None)); side = np.repeat([1., -1.], 3); J = np.zeros((m, m))
    for x in range(m):
        for y in range(m):
            v2, w2 = np.roll(v, (-x, -y), (0, 1)), np.roll(w, (-x, -y), (0, 1))
            mix = abs(np.einsum("...ia,i,...ib->...ab", v.conj(), side, v2)) ** 2; s = w[..., :, None] + w2[..., None, :]
            J[x, y] = np.sum(mix * (w[..., :, None] - w2[..., None, :]) ** 2 / np.where(s > 1e-9, s, 1)) / 32 / m ** 2
    return J


def whole(n, wall):
    """The spring matrix of n by n pieces closed on themselves; A of piece i is i, B is n n + i."""
    H = np.zeros((2 * n * n, 3, 2 * n * n, 3)); x, y = (v.ravel() for v in np.meshgrid(np.arange(n), np.arange(n), indexing="ij"))
    for a, b, sx, sy, k, u in wall:
        i = a * n * n + x * n + y; j = b * n * n + (x + sx) % n * n + (y + sy) % n; block = k * np.outer(u, u)
        for p, q, s in ((i, i, 1), (j, j, 1), (i, j, -1), (j, i, -1)):
            np.add.at(H, (p, slice(None), q, slice(None)), s * block)
    return H.reshape(6 * n * n, 6 * n * n)


def half(H, weights):
    q = np.repeat(1 / np.sqrt(weights), 3); return float(np.sqrt(np.clip(la.eigvalsh(H * q[:, None] * q), 0, None)).sum() / 2)


def rule(n=6):
    wall = bonds(.5, 1., .5); H = whole(n, wall); rng = np.random.default_rng(0); s = rng.permutation(np.repeat([1., -1.], n * n // 2)); out = {}
    e, v = la.eigh(H); w = np.sqrt(np.clip(e, 0, None)); size = w[:, None] + w[None, :]
    own = (v ** 2 @ w).reshape(-1, 3).sum(1)
    for eta in (.02, .05):
        for name, x in (("at random", s), ("all on one side", np.ones(n * n))):
            eps = eta * np.r_[x, -x]; mix = (v.T * np.repeat(eps, 3)) @ v
            told = 3 / 16 * float(eps ** 2 @ own) + float((mix ** 2 * (w[:, None] - w[None, :]) ** 2 / np.where(size > 1e-9, size, 1)).sum()) / 32
            out["%s, difference %.2f" % (name, eta)] = {"by the rule": told / eta ** 2, "from all rates": (half(H, 1 + eps) + half(H, 1 - eps) - 2 * half(H, np.ones(2 * n * n))) / 2 / eta ** 2}
    return out


def chart(d, m=16):
    out = []
    for rung in (.1, .3, 1., 3., 10.):
        for cross in (.03, .1, .2, .3, .4, .5, .6, .8, 1., 1.5, 3.):
            J = pull(bonds(d / 100, rung, cross), m); at = np.unravel_index(J.argmin(), J.shape); flat = np.delete(J.ravel(), 0)
            out.append({"thickness": d / 100, "rung": rung, "cross": cross, "J on one side": J[0, 0], "J by turns": J[m // 2, m // 2], "J at random": J.mean(), "J next to one side": float(min(J[1, 0], J[1, 1])),
                        "least": J.min(), "least at": [int(z) for z in at], "all on one side is best": bool(J[0, 0] <= J.min() + 1e-12)})
    return out


def full(cross, weights, d=.5, rung=1.):
    H = whole(16, bonds(d, rung, cross / 100)); heavy, light = 2 * weights / (1 + weights), 2 / (1 + weights)
    return {"cross": cross / 100, "weights": weights, "rows": {k: half(H, np.r_[np.where(s > 0, heavy, light), np.where(s > 0, light, heavy)]) / 256 for k, s in arrangements().items()}}


def tube(cross, thick=50, long=48):
    """The same wall rolled into a long tube of N pieces round, once with all heavy ends outside and once inside. Its three measures (the
    distances of A and B from the axis, the step along it) are those of least energy; no weight enters. All waves, for each piece."""
    d = thick / 100; wall = bonds(d, 1., cross / 100); out = {"cross": cross / 100, "thickness": d, "rows": {}}
    rest = [np.linalg.norm([x, y, d if a != b else 0]) for a, b, x, y, k, u in wall]
    for N in (40, 80, 160):
        turn = 2 * math.pi / N; put = lambda e, x, y, r: np.array([r[e] * math.cos(turn * x), r[e] * math.sin(turn * x), r[2] * y])
        energy = lambda r: sum(k / 2 * (np.linalg.norm(put(b, x, y, r) - put(a, 0, 0, r)) - l) ** 2 for (a, b, x, y, k, u), l in zip(wall, rest))
        r = np.array([N / 2 / math.pi + d / 2, N / 2 / math.pi - d / 2, 1.]); I = np.eye(3); h = 1e-4
        for _ in range(20):
            g = np.array([(energy(r + h * z) - energy(r - h * z)) / 2 / h for z in I])
            G = np.array([[(energy(r + h * (y + z)) - energy(r + h * (y - z)) - energy(r - h * (y - z)) + energy(r - h * (y + z))) / 4 / h ** 2 for z in I] for y in I])
            step = np.linalg.solve(G, g); r = r - step
            if abs(step).max() < 1e-11: break
        kx, ky = np.meshgrid(turn * np.arange(N), 2 * math.pi * (np.arange(long) + .5) / long, indexing="ij"); H = np.zeros(kx.shape + (6, 6), complex)
        for (a, b, x, y, k, u), l in zip(wall, rest):
            v = put(b, x, y, r) - put(a, 0, 0, r); size = np.linalg.norm(v); v = v / size; along = np.outer(v, v); B = k * ((1 - l / size) * (I - along) + along)
            c, s = math.cos(turn * x), math.sin(turn * x); D = np.zeros(kx.shape + (3, 6), complex)
            D[..., :, 3 * a:3 * a + 3] -= I; D[..., :, 3 * b:3 * b + 3] += np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]]) * np.exp(1j * (kx * x + ky * y))[..., None, None]
            H += np.einsum("...ia,ij,...jb->...ab", D.conj(), B, D)
        quanta = {}
        for name, m in (("heavy outside", (4 / 3, 2 / 3)), ("heavy inside", (2 / 3, 4 / 3))):
            q = np.repeat(1 / np.sqrt(m), 3); e = np.linalg.eigvalsh(H * q[:, None] * q); assert e.min() > -1e-9, e.min()
            quanta[name] = float(np.sqrt(np.clip(e, 0, None)).sum() / 2 / kx.size)
        F = springs(kx, ky, wall); bend = np.zeros((6, 3)); bend[2, 0] = bend[5, 0] = bend[0, 1] = bend[1, 2] = 1 / math.sqrt(2); bend[3, 1] = bend[4, 2] = -1 / math.sqrt(2)
        ripples = float(np.sqrt(np.clip(np.linalg.eigvalsh(bend.T @ F @ bend)[..., 0], 0, None)).sum() / 2 / kx.size); M = 2 / (r[0] + r[1]); gap = quanta["heavy outside"] - quanta["heavy inside"]
        out["rows"][str(N)] = {"distances from the axis, step along it": r.tolist(), "half quanta": quanta, "ripples alone, half quanta": ripples, "outside less inside, times radius": gap / M, "over ripples alone with lambda = z": -gap / M / (d / 6) / ripples}
    return out


def together():
    rows = sum((json.load(open(n)) for n in sorted(glob.glob("ends_map_*.json"))), []); out = {"rule": json.load(open("ends_rule.json")), "walls": len(rows), "best on one side": sum(r["all on one side is best"] for r in rows), "last cross spring for which one side is best": {}}
    for r in rows:
        key = "thickness %s, rung %s" % (r["thickness"], r["rung"]); best = out["last cross spring for which one side is best"]
        best.setdefault(key, 0.)
        if r["all on one side is best"]: best[key] = max(best[key], r["cross"])
    for n in sorted(glob.glob("ends_full_*.json")):
        r = json.load(open(n)); top = r["rows"]["all on one side"]; rest = {k: v - top for k, v in r["rows"].items() if k != "all on one side"}; low = min(rest, key=rest.get)
        out[n[5:-5]] = {"all on one side": top, "next best, over it": [low, rest[low]], "by turns, over it": rest["by turns"], "at random, over it": float(np.mean([v for k, v in rest.items() if "random" in k]))}
    for n in sorted(glob.glob("ends_tube_*.json")):
        r = json.load(open(n)); out[n[5:-5]] = [x["over ripples alone with lambda = z"] for x in r["rows"].values()]
    json.dump(out, open("ends_together.json", "w"), indent=1); print(json.dumps(out, indent=1))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "together":
        together()
    else:
        r = {"rule": rule, "map": chart, "full": full, "tube": tube}[a[0]](*map(int, a[1:])); json.dump(r, open("ends_" + "_".join(a) + ".json", "w"), indent=1)
        if a[0] != "map": print(json.dumps(r, indent=1))
