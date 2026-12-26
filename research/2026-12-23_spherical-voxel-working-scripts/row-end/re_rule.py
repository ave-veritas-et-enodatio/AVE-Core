"""Does a whole foam lie lower with exclusion, if every voxel on a row has a whole unit (Q2094 to Q2097, section 10 of the test note)?

Usage: re_rule.py <pairs|star|free <kelvin|seed> <alike|area> [starts]>
  pairs  loops of four moves over two walls that share a voxel: line on wall i, on wall j, off i, off j. Units and contacts in full, for every
         two walls of every voxel, on Kelvin's foam and twenty foams without order (Q2094, Q2097)
  star   the same loops against all states of one voxel with its neighbors in full: three walls on one side, and 4, 6 and 8 all round
  free   ends that move freely on a whole foam, at the price where the electron is light: with exclusion, all ring signs plus or any other
         pattern of them, and without exclusion, where each seam carries a quarter turn whose hand is free (Q2095, Q2096). Added after: the
         highest price at which some pattern without exclusion breaks up, that is, makes pairs without end
Steps are 1 on the mean, energies in steps (free) or in prices of a unit (pairs).
"""
import sys
import time

import numpy as np
from scipy.optimize import minimize_scalar

import re_common as re
import te_common as te
from re_both import Net, rolling

CONTACTS = (0., .35, .7135, 1.)
PRICE = 3.                                              # of an end, in prices of a unit


def loop(cosine, J, E=PRICE, U=1.):
    """Line on wall i, on wall j, off i, off j, starting from the empty vacuum; cosine is that of the angle between the outward normals of
    the shared voxel b at i and j. What the four moves leave, divided by the levels passed through (moves of strength 1, plain rule)."""
    ni, nj = np.array([0., 0., 1.]), np.array([np.sqrt(max(0., 1 - cosine ** 2)), 0., cosine])
    one3, one9 = np.eye(3), np.eye(9)
    ab, bc = rolling(-ni), rolling(nj)                  # from a to b, from b to c
    pair = 2 * E + 2 * U
    start = np.linalg.solve(pair * one9 + J * ab, np.kron(ni, -ni))                             # a, b: arrows out of wall i
    three = np.linalg.solve((2 * E + 3 * U) * np.eye(27) + J * (np.kron(ab, one3) + np.kron(one3, bc)), np.kron(start, nj))
    left = np.tensordot(ni, three.reshape(3, 9), 1)     # a gives its unit back
    return float(np.kron(-nj, nj) @ np.linalg.solve(pair * one9 + J * bc, left))


def pairs():
    out = dict(price_of_an_end=PRICE, contacts=CONTACTS)
    shape = {}
    for J in CONTACTS:                                  # only the cosine and its third power can come in
        c = np.linspace(-1, 1, 21)
        v = np.array([loop(x, J) for x in c])
        fit = np.linalg.lstsq(np.stack([c, c ** 3], 1), v, rcond=None)[0]
        shape[J] = fit
        print("contact %.4f: loop = %.6f cos %+.6f cos^3, missed by at most %.1e; without contacts by hand %.6f" % (
            J, *fit, np.abs(fit[0] * c + fit[1] * c ** 3 - v).max(), 1 / ((2 * PRICE + 2) ** 2 * (2 * PRICE + 3))))
    out["shape"] = {str(J): fit for J, fit in shape.items()}
    rows = []
    for which in ["kelvin"] + list(range(20)):
        f = re.foam(which)
        W = re.Walls(f)
        for by_area in (False, True):
            for J in CONTACTS:
                total, size, voxels_minus, worst = 0., 0., 0, -np.inf
                for v in range(f.n):
                    nu = np.array([re.straight(w[1]) for w in W.of[v]])
                    t2 = np.array([w[2] for w in W.of[v]]) / f.area.mean() if by_area else np.ones(len(nu))          # strength squared
                    c = nu @ nu.T
                    a = (shape[J][0] * c + shape[J][1] * c ** 3) * np.outer(t2, t2)
                    i, j = np.triu_indices(len(nu), 1)
                    total += a[i, j].sum()
                    size += np.abs(a[i, j]).sum()
                    voxels_minus += a[i, j].sum() < 0
                    worst = max(worst, a[i, j].sum())
                rows.append(dict(foam=which, voxels=f.n, by_area=by_area, J=J, sum_per_voxel=total / f.n, sizes_per_voxel=size / f.n, voxels_for_exclusion=int(voxels_minus),
                                 port_minus_plain_per_voxel=4 * total / f.n, best_over_port=size / -total))
    out["foams"] = rows
    for by_area in (False, True):
        for J in CONTACTS:
            r = [x for x in rows if x["by_area"] == by_area and x["J"] == J]
            print("by area" if by_area else "alike  ", "contact %.4f:" % J, "port minus plain a voxel %.3e (Kelvin), %.3e to %.3e;" % (r[0]["port_minus_plain_per_voxel"], *(lambda x: (min(x), max(x)))([y["port_minus_plain_per_voxel"] for y in r[1:]])),
                  "voxels for exclusion %d of %d;" % (sum(x["voxels_for_exclusion"] for x in r), sum(x["voxels"] for x in r)),
                  "a sign for every two walls gains %.2f to %.2f times as much as the port rule" % (min(x["best_over_port"] for x in r), max(x["best_over_port"] for x in r)))
    re.save("rule_pairs.json", out)


def star():
    """One voxel and its neighbors, which do not touch each other: the port rule's lowest level less the plain rule's, in full and by loops."""
    t = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
    corner = np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1]]) / np.sqrt(2)                           # sixty degrees between any two
    shapes = {"3 on one side": corner, "4 all round": t, "6 all round": np.r_[np.eye(3), -np.eye(3)], "8 all round": np.r_[t, -t]}
    out = []
    for name, ways in shapes.items():
        net = Net(1 + len(ways), [(0, 1 + a, w) for a, w in enumerate(ways)])
        cosines = (ways @ ways.T)[np.triu_indices(len(ways), 1)]
        moving = {r: net.moving(net.rule(r)) for r in ("plain", "port")}
        for J in (0., .7135):
            for g in (.1, .3, 1.):
                still = net.still(PRICE, 1., J)
                full = {r: float(net.lowest(still - g * moving[r], tol=0)[0][0]) for r in moving}
                loops = 4 * g ** 4 * sum(loop(c, J) for c in cosines)
                out.append(dict(walls=name, J=J, g=g, in_full=full["port"] - full["plain"], by_loops=loops))
                print("%-14s contact %.4f moves %.1f: port minus plain %+.3e in full, %+.3e by loops" % (name, J, g, out[-1]["in_full"], loops), flush=True)
    re.save("rule_star.json", out)


class Ends:
    """Ends that move freely over the walls of a foam, repeated without end. Steps plain, pairs half-turned, both with the strength of the
    wall. Levels are averaged over eight waves (a quarter wave to either side in each direction of the box), so that two walls between the
    same two voxels of the small box are told apart."""

    def __init__(self, f, by_area, mesh=2):
        self.n, self.f = f.n, f
        self.t = f.area / f.area.mean() if by_area else np.ones(f.nw)
        self.turn = np.array([np.tensordot(re.straight(w), re.SIGMA, 1) for w in f.way])        # sigma along the way from i to j
        self.i, self.j = np.array(f.ends).T
        g = (np.arange(mesh) + .5) / mesh - .5
        self.waves = 2 * np.pi / f.side * np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3)
        self.phase = np.exp(-1j * self.waves @ f.way.T)

    def tables(self, sign, phase):
        """The sum over walls of sign * strength from i to j, as steps and as pairs."""
        n, x = self.n, sign * self.t * phase
        step, pair = np.zeros((n, n), complex), np.zeros((n, n, 2, 2), complex)
        np.add.at(step, (self.j, self.i), x)
        np.add.at(pair, (self.j, self.i), x[:, None, None] * self.turn)
        return step, pair.transpose(0, 2, 1, 3).reshape(2 * n, 2 * n)

    def exclusion(self, E, u, waves=None):
        """Level of the vacuum with ring signs u (one for every wall). Waves k and -k have the same levels."""
        phases = self.phase[: len(self.phase) // 2] if waves is None else np.exp(-1j * waves @ self.f.way.T)
        total = 0.
        for ph in phases:
            step, pair = self.tables(u, ph)
            q = E * np.eye(2 * self.n) - np.kron(step + step.conj().T, np.eye(2)) + pair - pair.conj().T
            total += np.linalg.svd(q, compute_uv=False).sum()
        return 2 * self.n * E - total / len(phases)

    def nones(self, E, s, ph):
        """The table without exclusion. s: which way each wall points. A step along it counts i, against it -i, for either end; so in the
        half of the table that stands for missing opposite ends the steps have the other sign. The pairs are i times the half turn."""
        step, pair = self.tables(1j * s, ph)
        S, P, one = np.kron(step + step.conj().T, np.eye(2)), pair - pair.conj().T, E * np.eye(2 * self.n)
        return np.block([[one - S, P], [-P, one + S]])

    def none(self, E, s, waves=None):
        """Level of the vacuum without exclusion; nan if it does not hold. Waves k and -k have opposite levels."""
        phases = self.phase[: len(self.phase) // 2] if waves is None else np.exp(-1j * waves @ self.f.way.T)
        turn = np.repeat([1., -1.], 2 * self.n)
        total = 0.
        for ph in phases:
            try:
                low = np.linalg.cholesky(self.nones(E, s, ph))
            except np.linalg.LinAlgError:
                return np.nan
            total += np.abs(np.linalg.eigvalsh(low.conj().T @ (turn[:, None] * low))).sum() / 2
        return total / len(phases) - 2 * self.n * E

    def breaks_up(self, s):
        """The price below which the vacuum without exclusion and with heads and tails s does not hold."""
        return -min(float(np.linalg.eigvalsh(self.nones(0., s, ph))[0]) for ph in self.phase[: len(self.phase) // 2])

    def lower(self, level, x, rng, rounds=100):
        """Turns single signs, walls in a random order, whenever that lowers the level, until a whole round gains nothing."""
        now = level(x)
        for _ in range(rounds):
            before = now
            for a in rng.permutation(len(x)):
                x[a] *= -1
                new = level(x)
                if np.isfinite(new) and (not np.isfinite(now) or new < now - 1e-10):
                    now = new
                else:
                    x[a] *= -1
            if np.isfinite(now) and before - now < 1e-9:
                break
        return now, x


def light_price(ends):
    """The price at which the lowest level at rest comes to nought, with all ring signs plus."""
    step, pair = ends.tables(np.ones(len(ends.t)), np.ones(len(ends.t)))
    S, P = np.kron(step + step.conj().T, np.eye(2)), pair - pair.conj().T
    size = lambda E: np.linalg.svd(E * np.eye(2 * ends.n) - S + P, compute_uv=False)[-1]
    grid = np.arange(8., 25., .1)
    E0 = grid[int(np.argmin([size(E) for E in grid]))]
    return float(minimize_scalar(size, bounds=(E0 - .15, E0 + .15), method="bounded", options=dict(xatol=1e-8)).x)


def free(which, strengths, starts=20):
    clock = time.time()
    f = te.Foam(*te.kelvin(2)) if which == "kelvin" else re.foam(which)                 # sixteen voxels in both
    by_area = strengths == "area"
    ends = Ends(f, by_area)
    E = light_price(ends)
    rng = np.random.default_rng([77, 0 if which == "kelvin" else int(which) + 1, by_area])
    chance = lambda: rng.choice((-1., 1.), f.nw)
    ones = np.ones(f.nw)
    ring = lambda u: float(np.mean([np.prod(u[f.d1.indices[f.d1.indptr[a]:f.d1.indptr[a + 1]]]) for a in range(f.ns)]))         # mean sign round a seam
    plus = ends.exclusion(E, ones) / f.n
    signs = sorted(((lambda r: (r[0] / f.n, ring(r[1])))(ends.lower(lambda x: ends.exclusion(E, x), chance(), rng)) for _ in range(starts)))
    random = np.array([ends.exclusion(E, chance()) for _ in range(starts)]) / f.n
    hands, best, at = [], np.inf, None
    for _ in range(starts):
        level, s = ends.lower(lambda x: ends.none(E, x), chance(), rng)
        hands.append(level / f.n)
        if level < best:
            best, at = level, s.copy()
    to_one_side = [np.sign(f.way @ re.straight(rng.normal(size=3))) for _ in range(20)]
    one_side = np.array([ends.none(E, s) / f.n for s in to_one_side])
    climbs = [-ends.lower(lambda x: -ends.breaks_up(x), s.copy(), rng, rounds=3)[0] for s in to_one_side[:3]]
    fine = Ends(f, by_area, 4)
    out = dict(foam=which, by_area=by_area, voxels=f.n, walls=f.nw, price=E, second_order=-2 * float((ends.t ** 2).sum()) / E / f.n, exclusion_all_plus=plus,
               exclusion_other_signs=[x for x, _ in signs], ring_signs_of_these=[r for _, r in signs], exclusion_random_signs=random,
               without_exclusion=np.sort(hands), without_exclusion_heads_to_one_side=np.sort(one_side), exclusion_minus_none=plus - best / f.n,
               on_a_finer_mesh=(fine.exclusion(E, ones) - fine.none(E, at)) / f.n, breaks_up_at_lowest=ends.breaks_up(at), breaks_up_at_most=max(climbs))
    out["at other prices"] = [dict(above=d, exclusion=ends.exclusion(E + d, ones) / f.n, none=ends.none(E + d, at) / f.n) for d in (1., 2., 4., 8., 16.)]
    print(which, strengths, "price %.3f" % E, "| exclusion, all plus %.4f; from 20 patterns %.4f to %.4f, the lowest with ring signs %.3f; by chance %.4f to %.4f" % (
        plus, signs[0][0], signs[-1][0], signs[0][1], random.min(), random.max()), "| without %.4f to %.4f, heads to one side %.4f" % (min(hands), max(hands), np.nanmin(one_side)),
        "| exclusion minus none %+.4f, finer mesh %+.4f" % (out["exclusion_minus_none"], out["on_a_finer_mesh"]), "| without it breaks up from %.3f there, from %.3f at most" % (out["breaks_up_at_lowest"], out["breaks_up_at_most"]),
        "| at higher prices", [(x["above"], round(x["exclusion"] - x["none"], 4)) for x in out["at other prices"]], "%.0f s" % (time.time() - clock), flush=True)
    re.save("rule_free_%s_%s.json" % (which, strengths), out)


if __name__ == "__main__":
    if sys.argv[1] in ("pairs", "star"):
        {"pairs": pairs, "star": star}[sys.argv[1]]()
    else:
        free(sys.argv[2], sys.argv[3], *(int(a) for a in sys.argv[4:5]))
