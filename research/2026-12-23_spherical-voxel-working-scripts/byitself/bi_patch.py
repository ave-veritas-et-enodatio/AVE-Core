"""Added: how a patch of voxels with both rules fares in the endless vacuum of plain charges, at the balance with a swap of 1.5.

Usage: bi_patch.py levels <axis> <contacts> <folder>     the levels of all groups with up to so many contacts, for every choice of the voxels in them that have both rules
       bi_patch.py grow <axis> <contacts> <folder>       round patches about a voxel, from one voxel to 147, from these levels, which it reads from the folder
axis: cube or port, the direction along which plain charges read up and down.

What a group adds is its level less what all smaller groups inside it add, as in bi_groups.py, but now it also depends on which of its voxels have both rules. What a patch costs is
the sum over all groups that touch it of what they add with the patch less what they add without. Energies are in units of the plain hop."""
import functools, itertools, json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "onekind"), os.path.join(HERE, "..", "notch")]
from bi_groups import SAME, add, all_groups, ends, joined, next_to, port  # noqa: E402
from bi_run import work  # noqa: E402
from ok_voxel import save  # noqa: E402

M, SWAP = 4.0, 1.5
NAMES = {"cube": "cube axis", "port": "port"}


@functools.lru_cache(None)
def marked(group, both, axis):
    """One name for all groups that differ by a turn or a mirror image; `both` names the voxels with both rules."""
    best = None
    for mirrored in (False, True):
        for p in SAME[axis]:
            put = lambda x: tuple(x[p[i]] for i in range(4))
            if mirrored:                                                                  # a voxel at v goes to e_0 - v, and the two kinds change places
                g = [(put(add(port(0), add(x, port(k)), -1)), p.index(k)) for x, k in group]
                m = [("second" if kind == "first" else "first", put(add(port(0), x, -1))) for kind, x in both]
            else:
                g, m = [(put(x), p.index(k)) for x, k in group], [(kind, put(x)) for kind, x in both]
            origin = min(x for x, _ in g)
            other = (tuple(sorted((add(x, origin, -1), k) for x, k in g)), tuple(sorted((kind, add(x, origin, -1)) for kind, x in m)))
            best = other if best is None else min(best, other)
    return best


def kinds(contacts, axis):
    """All groups with up to so many contacts and any choice of voxels with both rules, each named once."""
    out = set()
    for level in all_groups(contacts):
        for g in level:
            there = sorted({v for c in g for v in ends(c)})
            out |= {marked(g, both, axis) for n in range(len(there) + 1) for both in itertools.combinations(there, n)}
    return sorted(out, key=lambda x: (len(x[0]), x))


def run_levels(axis, contacts, folder):
    names, jobs = kinds(int(contacts), NAMES[axis]), []
    for group, both in names:
        number = {v: i for i, v in enumerate(sorted({v for c in group for v in ends(c)}))}
        inside = [(number[ends(c)[0]], number[ends(c)[1]], c[1]) for c in group]
        rules = [v in both for v in number]
        jobs.append((inside, len(number), M, SWAP, dict(own=rules, turns=rules, axis=NAMES[axis])))
    level, miss = work(jobs)
    save(folder, "patch_levels_%s_%s" % (axis, contacts), {"largest miss": miss, "groups": [{"group": g, "voxels with both rules": b, "level": e} for (g, b), e in zip(names, level)]})


class Vacuum:
    """The endless vacuum of plain charges with some voxels that have both rules. L: half the width of the box of voxels that can be marked."""

    def __init__(self, axis, contacts, folder, L=9):
        with open(os.path.join(folder, "patch_levels_%s_%s.json" % (axis, contacts))) as f:
            data = json.load(f)["groups"]
        name = lambda g, both: (tuple((tuple(x), k) for x, k in g), tuple((kind, tuple(x)) for kind, x in both))
        level = {name(d["group"], d["voxels with both rules"]): d["level"] for d in data}
        adds = {}

        def value(group, both):
            """What a group adds with these voxels marked. A voxel by itself lies at -2 M with the rules or without."""
            key = marked(group, both, NAMES[axis])
            if key not in adds:
                there = {v for c in key[0] for v in ends(c)}
                smaller = [g for m in range(1, len(key[0])) for g in itertools.combinations(key[0], m) if joined(g)]
                adds[key] = level[key] + 2 * M * len(there) - sum(value(g, tuple(sorted(v for v in key[1] if any(v in ends(c) for c in g)))) for g in smaller)
            return adds[key]

        self.L, self.parts = L, {}
        rows = {"first": [], "second": []}
        for size, many in enumerate(all_groups(int(contacts)), 1):
            for g in many:
                there = sorted({v for c in g for v in ends(c)})
                table = np.array([value(g, tuple(v for i, v in enumerate(there) if mask >> i & 1)) for mask in range(1 << len(there))])
                for i, (kind, x) in enumerate(there):
                    rows[kind].append((size, i, table, [(k, add(y, x, -1)) for k, y in there]))
        for kind, found in rows.items():
            near, bit = np.zeros((len(found), 5, 4), int), np.zeros((len(found), 5), int)
            near[:, :, 0], own = 2, np.array([1 << i for _, i, _, _ in found])            # slot 2 is never marked and fills the rows up
            tables = np.zeros((len(found), 32))
            for r, (_, i, table, there) in enumerate(found):
                tables[r, :len(table)] = table
                for j, (k, y) in enumerate(there):
                    if j != i:
                        near[r, j], bit[r, j] = (0 if k == "first" else 1, *y[1:]), 1 << j
            self.parts[kind] = near, bit, own, tables, np.array([size for size, *_ in found])
        self.on = np.zeros((3,) + (2 * L + 1,) * 3, int)

    def change(self, v):
        """What the vacuum's level gains if voxel v takes up both rules, with the others as they are, by the number of contacts in the groups."""
        near, bit, own, tables, size = self.parts[v[0]]
        place = np.array(v[1][1:]) + self.L
        others = (self.on[near[:, :, 0], near[:, :, 1] + place[0], near[:, :, 2] + place[1], near[:, :, 3] + place[2]] * bit).sum(1)
        r = np.arange(len(own))
        return np.bincount(size, tables[r, others | own] - tables[r, others])[1:]

    def patch(self, voxels):
        """What a patch costs, by the number of contacts in the groups."""
        cost = 0
        for kind, x in voxels:
            cost = cost + self.change((kind, x))
            self.on[(0 if kind == "first" else 1, *(np.array(x[1:]) + self.L))] = 1
        self.on[:] = 0
        return cost


def neighbors(v):
    kind, x = v
    return [("second", add(x, port(k))) if kind == "first" else ("first", add(x, port(k), -1)) for k in range(4)]


def run_grow(axis, contacts, folder):
    """Voxels up to 0, 1, 2 ... contacts from the middle one."""
    vacuum, patch, edge, out = Vacuum(axis, contacts, folder), [("first", (0, 0, 0, 0))], [("first", (0, 0, 0, 0))], {}
    for _ in range(6):
        out["%d voxels" % len(patch)] = {"contacts to plain voxels": sum(w not in patch for v in patch for w in neighbors(v)), "cost after groups of up to 1, 2 ... contacts": np.cumsum(vacuum.patch(patch)).tolist()}
        edge = sorted({w for v in edge for w in neighbors(v)} - set(patch))
        patch += edge
    save(folder, "patch_grow_%s_%s" % (axis, contacts), out)


if __name__ == "__main__":
    globals()["run_" + sys.argv[1]](*sys.argv[2:])
