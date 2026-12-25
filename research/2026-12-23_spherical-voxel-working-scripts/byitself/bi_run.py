"""Would the vacuum of section 9CH take up its two rules by itself? Levels of four vacuums: both rules, turning alone, own rule alone, plain.

Usage: bi_run.py <command> [arguments] <folder for the output>
  sum <vacuum> <store> <swap> <contacts>   the level for one voxel of the endless net, added up from all open groups with up to so many contacts, and with 5 the closed ring
                                           of six as well (Q471 to Q476). vacuum: plain, turning, own or both. For plain and turning, up and down are read along two directions
  open <system> <degrees>                  both angles opened together on all voxels, from 0 to 120 degrees, on the star or the block (Q477)
  first <system>                           one voxel after another takes up both rules, the others are plain (Q478; more than one of them added)
  signs                                    voxels that turn against the same written as signs, on open groups and on the closed ring of six; and charges that exclude, against
                                           the levels of one charge (checks, added)
  counts <system>                          is two charges for each voxel the lowest number too? (added)
  floor <vacuum> <store> <swap>            a strict floor under the endless net, from its stars (added)
  closed <cells> <vacuum> <store> <swap> <points>   another way to the endless net: closed nets, averaged over the phase that a charge picks up on its way round (added)
  named <store> <swap>                     would plain charges lie lower if up and down were read along other directions, for each pattern and each kind of voxel its own? (added)
  instep <store> <swap>                    would plain charges gain by running in step through the whole net, as in a superconductor? (added)
The star is one voxel with its four neighbors, the block the closed one of 4. Energies are in units of the plain hop.
BI_SEED in the environment picks the random states from which the levels are searched."""
import itertools, json, math, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh, minres

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "onekind"), os.path.join(HERE, "..", "notch")]
from bi_groups import SAME, add_up, table, voxels  # noqa: E402
from bi_levels import AT_REST, AXES, COUNT, Group, crossing, excluding, lib, one_charge, places  # noqa: E402
from nt_voxel import block, patterns  # noqa: E402
from scipy.optimize import minimize  # noqa: E402
from ok_voxel import KINDS, REST, for_each_voxel, save  # noqa: E402

SEED, CORES = int(os.environ.get("BI_SEED", 1)), os.cpu_count()
RULES = {"plain": {}, "turning": {"between": True}, "own": {"own": True}, "both": {"own": True, "between": True}}
SYSTEMS = {"star": ([(0, 1 + k, k) for k in range(4)], 5), "block": (block(4), 4)}


def lowest(job):
    contacts, V, M, s, more = job
    g = Group(contacts, V, M, s, **more)
    return g.lowest(1e-4, seed=SEED), g.miss


def work(jobs):
    """The lowest levels of many groups, the largest first, side by side."""
    lib()
    order = sorted(range(len(jobs)), key=lambda i: -jobs[i][1])
    with ProcessPoolExecutor(CORES) as pool:
        found = dict(zip(order, pool.map(lowest, [jobs[i] for i in order])))
    return [found[i][0] for i in range(len(jobs))], max(m for _, m in found.values())


def run_sum(vacuum, M, s, contacts, folder):
    M, s, contacts = float(M), float(s), int(contacts)
    out = {"vacuum": vacuum, "store": M, "swap": s, "both rules, endless net, exact": for_each_voxel(REST, 24, M, s)}
    for axis in (AXES if vacuum in ("plain", "turning") else (None,)):
        often = table(contacts, axis, rings=contacts == 5)
        groups = [f for shapes in often for f in shapes]
        if vacuum == "both":
            level = {f: excluding(voxels(f)[1], voxels(f)[0], M, s) for f in groups}
        else:
            found, miss = work([voxels(f)[::-1] + (M, s, dict(RULES[vacuum], axis=axis or "cube axis")) for f in groups])
            level, out["largest miss, " + str(axis)] = dict(zip(groups, found)), miss
        out[axis or "any direction"] = {"sum after groups of 0, 1, 2 ... contacts": add_up(often, level, -2 * M, axis),
                                        "groups": [{"contacts": voxels(f)[1], "how often for one voxel": n, "level": level[f]} for shapes in often for f, n in shapes.items()]}
    save(folder, "sum_%s_%g_%g_%d" % (vacuum, M, s, contacts), out)


def run_open(system, degrees, folder):
    """Both seats of all voxels turn by the same angle. A voxel with one contact needs only the second seat: its turns about that contact go to and fro and play no part."""
    M, s, degrees, (contacts, V) = 4.0, 1.5, float(degrees), SYSTEMS[system]
    many = [sum(v in c[:2] for c in contacts) > 1 for v in range(V)]
    out = {"degrees": degrees, "both rules": lowest_both(contacts, V, M, s)}
    for axis in AXES:
        g = Group(contacts, V, M, s, notch=[degrees if m else None for m in many], inner=degrees, axis=axis, threads=CORES)
        out[axis] = {"level": g.lowest(seed=SEED, still=1e-3), "miss": g.miss, "steps": g.steps}
    save(folder, "open_%s_%g" % (system, degrees), out)


def lowest_both(contacts, V, M, s):
    """Charges that exclude, on the star or with the best pattern of half turns through the rings of the block."""
    return min(float(np.linalg.eigvalsh(one_charge(contacts, V, u, M, s))[:2 * V].sum()) for u in patterns(contacts, V))


def run_first(system, folder):
    """Voxels with both rules among plain ones, every choice of them. The rule on a voxel is put in directly. The turning is written as signs on the star, which has no closed
    ring, and done by the seats themselves on the block. On the star the middle voxel is number 0."""
    M, s, (contacts, V) = 4.0, 1.5, SYSTEMS[system]
    choices, out = [c for n in range(V + 1) for c in itertools.combinations(range(V), n)], {"both rules": lowest_both(contacts, V, M, s)}
    turning = (lambda c: {"turns": [v in c for v in range(V)]}) if system == "star" else (lambda c: {"notch": [120.0 if v in c else None for v in range(V)]})
    for axis in AXES:
        jobs = [(contacts, V, M, s, dict(own=[v in c for v in range(V)], axis=axis, **turning(c))) for c in choices]
        level, miss = work(jobs)
        out[axis] = {"largest miss": miss, "level by voxels with both rules": {" ".join(map(str, c)) or "none": e for c, e in zip(choices, level)}}
    save(folder, "first_" + system, out)


def run_signs(folder):
    """Added: the long runs write what the turning does as signs. Here are the same levels with the seats themselves: on open groups of five voxels of which some turn, and on the
    closed ring of six with a few charges, where the seats take the better of no and half a turn through the ring."""
    rng, out = np.random.default_rng(478), {}
    ring, half = voxels(sorted(table(5, "port", rings=True)[5])[0])[::-1], [-1, 1, 1, 1, 1, 1]
    found, _ = work([(*ring, 4.0, 1.5, dict(RULES[vacuum], axis="port", phase=phase)) for vacuum in ("both", "turning") for phase in (None, half)])
    out["ring of six, 12 charges, half a turn through the ring less rest"] = {"both rules": found[1] - found[0], "turning alone": found[3] - found[2]}
    every = [voxels(f)[::-1] for shapes in table(5, None, rings=True) for f in shapes if len(f) != 5]
    found, _ = work([(*g, 4.0, 1.5, RULES["both"]) for g in every])
    out["both rules on all groups of up to four contacts and on the ring of six, largest difference from the levels of one charge"] = max(abs(e - excluding(*g, 4.0, 1.5)) for e, g in zip(found, every))
    groups = [g for g in table(4, "port")[3]]
    for i in range(12):
        contacts, V = voxels(groups[rng.integers(len(groups))])[::-1]
        turns, own = rng.integers(2, size=V).astype(bool).tolist(), rng.integers(2, size=V).astype(bool).tolist()
        both = dict(own=own, axis="port", n=6, threads=CORES)
        out["open group %d" % i] = {"contacts": contacts, "turning": turns, "own rule": own, "seats": Group(contacts, V, 4.0, 1.5, notch=[120.0 if t else None for t in turns], **both).lowest(1e-6),
                                    "signs": Group(contacts, V, 4.0, 1.5, turns=turns, **both).lowest(1e-6)}
    for n in (2, 3, 4):
        for own in (True, False):
            more = dict(own=own, axis="port", n=n, threads=CORES)
            out["ring of six, %d charges, %s" % (n, "own rule" if own else "no own rule")] = {
                "seats": Group(*ring, 4.0, 1.5, notch=120.0, **more).lowest(1e-6), "signs, ring at rest": Group(*ring, 4.0, 1.5, between=True, **more).lowest(1e-6),
                "signs, half a turn through the ring": Group(*ring, 4.0, 1.5, between=True, phase=half, **more).lowest(1e-6)}
    save(folder, "signs", out)


def run_counts(system, folder):
    """Added: at the balance, is the level lowest with two charges for each voxel?"""
    contacts, V = SYSTEMS[system]
    numbers, out = range(2 * V - 3, 2 * V + 4), {}
    for vacuum in ("plain", "turning", "own"):
        for axis in AXES if vacuum != "own" else ("cube axis",):
            rules = dict(RULES[vacuum]) if system == "star" or vacuum != "turning" else {"notch": 120.0}
            out["%s, %s" % (vacuum, axis)] = dict(zip(numbers, work([(contacts, V, 4.0, 1.5, dict(rules, axis=axis, n=n)) for n in numbers])[0]))
    save(folder, "counts_" + system, out)


KIND = np.array([KINDS[COUNT[w & 3], COUNT[w >> 2]] for w in range(16)])                    # of the 16 ways to fill a voxel: 0 at rest, 1 one charge off, 2 two off alike, 3 one swapped, 4 both, 5 two swapped


def run_floor(vacuum, M, s, folder):
    """Added: a strict floor under the endless net, by the way of section 9CH. The net is the mean of all its stars, half of them about each kind of voxel, with the full store on
    the middle voxel and a quarter of it on each neighbor. Any energy that is given to a kind of state on the middle voxel and taken off the four neighbors in quarters adds up to
    nothing over the net. So for every choice of these energies the net lies above the lowest level of such a star, taken over all numbers of charges."""
    M, s, (contacts, V) = float(M), float(s), SYSTEMS["star"]
    exact, out = for_each_voxel(REST, 24, M, s), {"vacuum": vacuum, "store": M, "swap": s}

    def star(given, n, axis, **more):
        given = np.concatenate([[0], given])[KIND]
        g = Group(contacts, V, M, s, axis=axis, n=n, threads=CORES, stores=[M * AT_REST + given] + [(M * AT_REST - given) / 4] * 4, **RULES[vacuum])
        e = g.lowest(seed=SEED, **more)
        if "state" not in more:
            return e
        more_often = np.bincount(KIND, g.filled(0), 6) - sum(np.bincount(KIND, g.filled(v), 6) for v in range(1, 5)) / 4
        return -e, -more_often[1:]

    for axis in AXES:
        found = minimize(lambda g: star(g, 10, axis, state=True), np.array([4, 4, 4, 3, 3.0]), jac=True, method="BFGS", options={"maxiter": 16, "gtol": 2e-3})
        by_number = {n: star(found.x, n, axis) for n in range(21)}
        out[axis] = {"energies given to the kinds of states": found.x.tolist(), "by number of charges on the star": by_number, "floor for one voxel": min(by_number.values()) / 2,
                     "above both rules by at least": min(by_number.values()) / 2 - exact}
    save(folder, "floor_%s_%g_%g" % (vacuum, M, s), out)


def closed_nets(cells, axis):
    """The closed nets of 2 or 3 cells: which ports lead from a cell to the same cell next door. Gives one of every sort and how often this sort comes up, all sorts taken as equally likely."""
    every = {frozenset(map(frozenset, (p[:2], *([p[2:]] if cells == 2 else [p[2:3], p[3:]])))) for p in itertools.permutations(range(4))}
    sort = lambda net: min(sorted(sorted(p[k] for k in ports) for ports in net) for p in SAME[axis])
    sorts = [sort(net) for net in every]
    return [(net, sorts.count(net) / len(sorts)) for net in sorted(set(map(repr, sorts))) for net in [json.loads(net)]]


def half_of_phases(points):
    """Phases for the four ports on a grid; the other half are their mirror images and give the same levels."""
    return [np.exp(1j * np.array([0, *q])) for q in (2 * math.pi * (np.array(j) + 0.5) / points for j in itertools.product(range(points), repeat=3)) if q[0] < math.pi]


def run_closed(cells, vacuum, M, s, points, folder):
    """Added: another way to the endless net. On a closed net a charge comes back to where it started, which it would not in the endless net. If it picks up a phase on every way
    round, and the level is averaged over all phases, such ways drop out. For charges that exclude everywhere this gives the endless net exactly (standard: averaging over
    twisted boundaries); for others it leaves ways of several charges at once."""
    cells, M, s, points = int(cells), float(M), float(s), int(points)
    phases = half_of_phases(points)
    out = {"vacuum": vacuum, "store": M, "swap": s, "cells": cells, "phases": 2 * len(phases), "both rules, endless net, exact": for_each_voxel(REST, 24, M, s)}
    for axis in (AXES if vacuum in ("plain", "turning") else (None,)):
        nets, jobs = closed_nets(cells, axis), []
        for net, _ in nets:
            contacts = [(i, cells + (i + j) % cells, k) for i in range(cells) for j, ports in enumerate(net) for k in ports]
            jobs += [(contacts, 2 * cells, M, s, dict(RULES[vacuum], axis=axis or "cube axis", phase=[u[k] for _, _, k in contacts])) for u in phases]
        level, miss = work(jobs)
        level = np.array(level).reshape(len(nets), -1) / (2 * cells)
        mean = float(level.mean(1) @ [w for _, w in nets])
        out[axis or "any direction"] = {"nets": nets, "largest miss": miss, "mean for each net": level.mean(1).tolist(), "from, to": [level.min(), level.max()], "mean": mean,
                                        "above both rules by": mean - out["both rules, endless net, exact"]}
    save(folder, "closed_%d_%s_%g_%g_%d" % (cells, vacuum, M, s, points), out)


def run_named(M, s, folder):
    """Added: for plain charges it matters what counts as one place. Here up and down are read along any direction, one for each pattern on each kind of voxel. The best four are
    searched on the closed net of one cell, two voxels joined by all four ports, averaged over phases, from many starts; then the best ones are worked on the nets of two cells."""
    M, s, rng = float(M), float(s), np.random.default_rng(SEED)
    states = [w for w in range(256) if COUNT[w & 15] + COUNT[w >> 4] == 4]
    number = {w: i for i, w in enumerate(states)}
    hop = np.zeros((4, 4, 70, 70))                                                        # a charge goes from place q of the second voxel to place p of the first
    for (p, q), w in itertools.product(itertools.product(range(4), repeat=2), states):
        if w >> 4 + q & 1 and not w >> p & 1:
            hop[p, q, number[w ^ 1 << 4 + q ^ 1 << p], number[w]] = 1
    rest = np.diag([M * (AT_REST[w & 15] + AT_REST[w >> 4]) for w in states])
    moves = np.einsum("nk,kpq->npq", half_of_phases(4), [crossing(k, s) for k in range(4)])

    def level(angles):
        d = [[math.sin(a) * math.cos(b), math.sin(a) * math.sin(b), math.cos(a)] for a, b in np.reshape(angles, (4, 2))]
        H = np.einsum("npq,pqij->nij", places(d[0], d[1]).conj().T @ moves @ places(d[2], d[3]), hop)
        return float(np.linalg.eigvalsh(rest + H + H.conj().transpose(0, 2, 1))[:, 0].mean()) / 2, d

    exact, found = for_each_voxel(REST, 24, M, s), []
    for _ in range(12):
        r = minimize(lambda x: level(x)[0], np.ravel([(math.acos(rng.uniform(-1, 1)), rng.uniform(0, 2 * math.pi)) for _ in range(4)]), method="BFGS", options={"gtol": 1e-4})
        found.append(level(r.x))
    found.sort(key=lambda x: x[0])
    apart = [found[0]] + [b for a, b in zip(found, found[1:]) if b[0] - a[0] > 1e-5]
    angle = {name: [math.acos(d[2] / np.linalg.norm(d)), math.atan2(d[1], d[0])] * 4 for name, d in AXES.items()}
    out = {"store": M, "swap": s, "both rules, endless net, exact": exact, "one cell, above both rules by": {name: level(x)[0] - exact for name, x in angle.items()},
           "one cell, levels found from 12 starts, above both rules by": [e - exact for e, _ in found]}
    best = [d for _, d in apart[:3]]
    tries, jobs = {"best %d" % (i + 1): d for i, d in enumerate(best)}, []
    for name, d in tries.items():
        for net in ([[0, 1], [2, 3]], [[0, 2], [1, 3]], [[0, 3], [1, 2]]):
            contacts = [(i, 2 + (i + j) % 2, k) for i in range(2) for j, ports in enumerate(net) for k in ports]
            jobs += [(contacts, 4, M, s, dict(axis=[d[:2]] * 2 + [d[2:]] * 2, phase=[u[k] for _, _, k in contacts])) for u in half_of_phases(4)]
    level2, miss = work(jobs)
    out["two cells"] = {name: {"directions": d, "above both rules by": float(x) / 4 - exact} for (name, d), x in zip(tries.items(), np.reshape(level2, (len(tries), -1)).mean(1))}
    save(folder, "named_%g_%g" % (M, s), out)


# Tiles that fill the net: how many voxels, contacts inside a tile, contacts from a tile to the next ones, as (voxel of the first kind, voxel of the second, port). "one voxel" is a pair without a contact inside.
TILES = {"one voxel": (2, [], [(0, 1, k) for k in range(4)]), "two voxels": (2, [(0, 1, 0)], [(0, 1, 1), (0, 1, 2), (0, 1, 3)]),
         "four voxels": (4, [(0, 1, 0), (2, 1, 1), (2, 3, 0)], [(0, 3, 1), (0, 1, 2), (0, 1, 3), (2, 3, 2), (2, 3, 3)])}


class Tile:
    """A tile of plain charges. Inside everything is exact; between tiles only what runs in step counts (standard: mean field of clusters)."""

    def __init__(self, name, axis, M, s):
        self.V, inner, self.outer = TILES[name]
        read = places(AXES[axis], AXES[axis])
        self.T, self.n, w = [read.conj().T @ crossing(k, s) @ read for k in range(4)], 4 * self.V, np.arange(16 ** self.V)
        self.many = sum(COUNT[w >> 4 * v & 15] for v in range(self.V))
        self.take = [sp.csr_matrix((np.ones(len(w) // 2), (w[w >> a & 1 == 1] ^ 1 << a, w[w >> a & 1 == 1])), shape=(len(w),) * 2) for a in range(self.n)]
        H = sp.diags(M * sum(AT_REST[w >> 4 * v & 15] for v in range(self.V))).tocsr().astype(complex)
        for i, j, k in inner:
            part = sum(self.take[4 * i + p].T @ sum(self.T[k][p, q] * self.take[4 * j + q] for q in range(4)) for p in range(4))
            H = H + part + part.conj().T
        self.H = H

    def joined(self, phases):
        """What runs in step in the tiles, as a list over all places, drives the tiles around by this table."""
        C = np.zeros((self.n, self.n), complex)
        for i, j, k in self.outer:
            C[4 * i:4 * i + 4, 4 * j:4 * j + 4] += phases[k] * self.T[k]
        return C + C.conj().T

    def answer(self):
        """What runs in step in a tile alone if it is driven weakly, a table over all places, by first order; written as minus r r+."""
        half = np.flatnonzero(self.many == 2 * self.V)
        e, x = eigsh(self.H[half][:, half], k=1, which="SA", tol=1e-11, v0=np.ones(len(half)))
        found, x = np.zeros((self.n, self.n), complex), sp.csc_matrix((x[:, 0], (half, np.zeros(len(half), int))), shape=(len(self.many), 1))
        for off, ways in ((1, [d.T for d in self.take]), (-1, self.take)):
            rows = np.flatnonzero(self.many == 2 * self.V + off)
            A, kicked = self.H[rows][:, rows] - e[0] * sp.identity(len(rows)), np.array([(d @ x)[rows].toarray()[:, 0] for d in ways])
            moved = np.array([minres(A, b, rtol=1e-10)[0] for b in kicked])
            part = kicked.conj() @ moved.T
            found += part if off == 1 else part.T
        return e[0] / self.V, np.linalg.cholesky((found + found.conj().T) / 2)

    def settle(self, phases, step, fades, most=300):
        """Lets a tile and what drives it settle together, with the phases from tile to tile; gives the level for one voxel, a strict ceiling for the endless net.
        fades: what little runs in step dies out by itself, so there is no need to follow it to the end."""
        old, v = 0.0, np.ones(self.H.shape[0], complex)
        for _ in range(most):
            drive = self.joined(phases) @ step
            F = self.H + sum(f * d.T + np.conj(f) * d for f, d in zip(drive, self.take))
            v = np.linalg.eigh(F.toarray())[1][:, 0] if len(v) < 300 else eigsh(F, k=1, which="SA", v0=v, tol=1e-8)[1][:, 0]
            new = np.array([np.vdot(v, d @ v) for d in self.take])
            level = (np.vdot(v, self.H @ v).real + np.vdot(new, self.joined(phases) @ new).real) / self.V
            if abs(level - old) < 1e-7 or (fades and abs(new).max() < .03):
                break
            old, step = level, (step + new) / 2
            pull = [sum(new[4 * i:4 * i + 4].conj() @ self.T[k] @ new[4 * j:4 * j + 4] for i, j, l in self.outer if l == k) for k in range(4)]
            phases = [-np.conj(z) / abs(z) if k and abs(z) > 1e-12 else 1 for k, z in enumerate(pull)]
        return float(level)


def in_step(job):
    name, axis, M, s = job
    tile = Tile(name, axis, M, s)
    alone, r = tile.answer()
    turn = lambda q: np.exp(1j * np.array([0, *q]))
    strongest = lambda q: np.linalg.eigvalsh(-r.conj().T @ tile.joined(turn(q)) @ r)[-1]
    grid = np.array(list(itertools.product(range(8), repeat=3))) * math.pi / 4
    size = np.array([strongest(q) for q in grid])
    begin = [*grid[np.argsort(-size)[:3]], *(math.pi * np.array(q) for q in ((1, 1, 1), (1, 0, 0), (0, 1, 0), (0, 0, 1)))]
    tries = sorted((minimize(lambda q: -strongest(q), q, method="Nelder-Mead", options={"xatol": 1e-4, "fatol": 1e-9}) for q in begin), key=lambda x: x.fun)
    best, starts, rng = -tries[0].fun, [], np.random.default_rng(SEED)
    chance = lambda: rng.normal(size=(tile.n, 2)) @ (1, 1j)
    for x in tries if tile.V == 2 else tries[:1]:
        if -x.fun > max(1, .98 * best):
            u = r @ np.linalg.eigh(-r.conj().T @ tile.joined(turn(x.x)) @ r)[1][:, -1]
            starts.append((x.x, .3 * u / abs(u).max() + .1 * chance()))
    starts += [(rng.uniform(0, 2 * math.pi, 3), .3 * chance()) for _ in range(8 if tile.V == 2 else 2)]                  # and from far away, in case it sets in with a jump
    return {"strongest answer": best, "level of a tile alone, for one voxel": alone, "gain by running in step, for one voxel": alone - min([alone] + [tile.settle(turn(q), step, best < 1) for q, step in starts])}


def run_instep(M, s, folder):
    """Added: groups and small closed nets could miss what plain charges would gain by running in step through the whole net. The net is filled with tiles of one, two or four voxels.
    The strongest answer, over all phases from tile to tile, says how much runs in step in a tile for each unit that runs in step around it. Above 1 it keeps itself going, and the
    level falls. What is left out between the tiles favors running in step (standard), so the answer falls as the tiles grow."""
    M, s = float(M), float(s)
    jobs = [(name, axis, M, s) for name in reversed(TILES) for axis in AXES]
    with ProcessPoolExecutor(CORES) as pool:
        found = list(pool.map(in_step, jobs))
    save(folder, "instep_%g_%g" % (M, s), {"store": M, "swap": s, "both rules, endless net, exact": for_each_voxel(REST, 24, M, s), **{"%s, %s" % j[:2]: x for j, x in zip(jobs, found)}})


if __name__ == "__main__":
    globals()["run_" + sys.argv[1]](*sys.argv[2:])
