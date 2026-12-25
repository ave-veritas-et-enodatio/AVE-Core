"""The levels of hu_run.py worked a second time, by the separately written routine of section 9CI (byitself/bi_levels.py), which cuts a group of voxels into two halves.

Usage: hu_check.py <what> <folder with the outputs of hu_run.py> [part parts]
  known       the lowest levels of the tests with a given click: two voxels, the closed block of 4, one voxel with its neighbors
  searches    the lowest level for the moves at the end of every search on one voxel with its neighbors, from a new random state
  strength    the same at other strengths of the swap
  closed      the same for the searches on closed nets
  map         the closed block of 4 over the map of moves
  paths       two charges that wander at random through one voxel, with the click written anew from its words: is the pointer back, and with which sign? (added after)
The table that the routine keeps for a charge that comes to a voxel is replaced by one that moves a pointer; everything else is as it was."""
import glob, json, math, os, random, sys
import numpy as np
import scipy.sparse as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "byitself")]
import bi_levels  # noqa: E402
import hu_run  # noqa: E402
from ok_voxel import PORTS, save  # noqa: E402


def arrive(p, c, own, moves, _):
    """A charge comes to place p through the port in direction c or against it, and moves the pointer by the move of this port and of the number of charges that are there."""
    k, out = int(np.argmax(abs(PORTS @ np.array(c)))), 0
    for m in range(4):
        w = np.array([w for w in range(16) if not w >> p & 1 and bi_levels.COUNT[w] == m])
        part = sp.csr_matrix(((-1.0) ** bi_levels.COUNT[w & (1 << p) - 1] if own else np.ones(len(w)), (w | 1 << p, w)), shape=(16, 16))
        out = out + (part if moves is None else sp.kron(part, moves[k][m], format="csr"))
    return out


class Half(bi_levels.Half):
    """The same with as many ways to stand as `ways` says, voxel by voxel, in place of a count of seats."""
    ways = None

    def __init__(self, voxels, seats, between):
        super().__init__(voxels, self.ways or seats, between)


bi_levels.arrive, bi_levels.Half = arrive, Half


def level(contacts, V, moves, n=None, miss=1e-6, swap=hu_run.SWAP):
    """moves[v][k][m] for every voxel, or None for a voxel without a pointer. The routine counts ways to stand in twos, so one or three ways get one more that is never moved."""
    D = {len(m[0][0]) for m in moves if m is not None}.pop()
    seats = next(i for i in (1, 2, 3) if 2 ** i >= D)
    whole = lambda A: sp.block_diag([A, np.eye(2 ** seats - D)]).toarray() if 2 ** seats > D else np.array(A)
    moves = [None if m is None else [[whole(np.array(A)) for A in port] for port in m] for m in moves]
    Half.ways = [0 if m is None else seats for m in moves]
    group = bi_levels.Group(contacts, V, hu_run.BALANCE, swap, own=True, notch=moves, inner=[None if m is None or seats == 1 else 0.0 for m in moves], n=n)
    return group.lowest(miss=miss, most=2000, seed=11)


def numbers(moves):
    return [[np.array(A)[..., 0] + 1j * np.array(A)[..., 1] for A in port] for port in moves]


def told(folder, name, out):
    save(folder, "again_" + name, {"largest difference": max(abs(x["second way"] - x["first way"]) for x in out.values()), "each": out})


def run_known(folder, *_):
    first = json.load(open(os.path.join(folder, "levels.json"), encoding="utf-8"))
    parts, out = json.load(open(os.path.join(folder, "parts.json"), encoding="utf-8")), {}
    for name, hands in (("mirror images", (True, True)), ("both to the right", (True, False))):
        moves = [[hu_run.by_count(hu_run.click(a, h)) for a in range(4)] for h in hands]
        for n in range(1, 8):
            at = "two voxels, %s, %d charges" % (name, n)
            out[at] = {"first way": first[at]["lowest"], "second way": level(hu_run.PAIR, 2, moves, n)}
        for n in (2, 3):
            at = "block of 4, %s, %d charges" % (name, n)
            out[at] = {"first way": first[at]["lowest"], "second way": level(hu_run.block(4), 4, [moves[0]] * 2 + [moves[1]] * 2, n)}
    for name, third, minus in (("the third of a turn alone", True, False), ("the minus alone", False, True), ("both", True, True)):
        moves = [hu_run.by_count(hu_run.click(a, third=third, minus=minus)) for a in range(4)]
        out[name] = {"first way": parts[name], "second way": level(hu_run.STAR, 5, [moves] + [None] * 4)}
    told(folder, "known", out)


def run_searches(folder, part=0, parts=1):
    out = {}
    for f in sorted(glob.glob(os.path.join(folder, "search_*.json")))[int(part)::int(parts)]:
        d = json.load(open(f, encoding="utf-8"))
        out[os.path.basename(f)[7:-5].replace("_", " ")] = {"first way": d["level"], "second way": level(hu_run.STAR, 5, [numbers(d["moves"])] + [None] * 4, d["charges"])}
    told(folder, "searches_%s_%s" % (part, parts), out)


def run_strength(folder, *_):
    out = {}
    for f in sorted(glob.glob(os.path.join(folder, "strength_*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        out["swap %s seed %d" % (d["swap"], d["seed"])] = {"first way": d["level"], "second way": level(hu_run.STAR, 5, [numbers(d["moves"])] + [None] * 4, 10, swap=d["swap"])}
    told(folder, "strength", out)


def run_closed(folder, part=0, parts=1):
    out = {}
    for f in sorted(glob.glob(os.path.join(folder, "closed_*.json")))[int(part)::int(parts)]:
        net, family = os.path.basename(f).split("_")[1:3]
        if net == "six":                                                                            # too large for this routine
            continue
        contacts, V = (hu_run.PAIR, 2) if net == "pair" else (hu_run.block(4), 4)
        for s in json.load(open(f, encoding="utf-8"))["starts"]:
            out["%s %s %d" % (net, family, s["seed"])] = {"first way": s["level"], "second way": level(contacts, V, [numbers(m) for m in s["moves"]])}
    told(folder, "closed_%s_%s" % (part, parts), out)


def run_map(folder, part=0, parts=1):
    contacts, out = hu_run.block(4), {}
    first = {k: v for f in glob.glob(os.path.join(folder, "map_*.json")) for k, v in json.load(open(f, encoding="utf-8")).items()}
    for p in hu_run.points()[int(part)::int(parts)]:
        moves = [hu_run.by_count(hu_run.dials(a, *p)) for a in range(4)]
        out["%d %d %d" % p] = {"first way": first["%d %d %d" % p], "second way": level(contacts, 4, [moves] * 4, miss=1e-4)}
    told(folder, "map_%s_%s" % (part, parts), out)


def run_paths(folder, *_):
    """One charge at a time is on the voxel. Whenever both are outside and hold the same two ports as in the beginning, the pointer is looked at."""
    corner = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]

    def turned(v, about):                                                                           # by a third of a turn, right-handed seen from outside, about a line through the middle
        k = [x / math.sqrt(3) for x in about]
        along, across = sum(a * b for a, b in zip(k, v)), [k[1] * v[2] - k[2] * v[1], k[2] * v[0] - k[0] * v[2], k[0] * v[1] - k[1] * v[0]]
        return tuple(round(-v[i] / 2 + across[i] * math.sqrt(3) / 2 + k[i] * along * 1.5) for i in range(3))

    to = [[corner.index(turned(v, a)) for v in corner] for a in corner]
    draw, out = random.Random(9), {}
    for name, third, minus in (("the whole click", True, True), ("the third of a turn alone", True, False), ("the minus alone", False, True)):
        tally = {"changed places": {"plus": 0, "minus": 0}, "where they began": {"plus": 0, "minus": 0}, "pointer not back": 0}
        for _ in range(4000):
            at, first = draw.sample(range(4), 2), draw.randrange(4)
            begin, pointer, sign = list(at), first, 1
            for _ in range(30):
                who = draw.randrange(2)
                for port, odd in ((at[who], True), (draw.choice([k for k in range(4) if k != at[1 - who]]), False)):    # in by its port, out by a free one
                    if minus and pointer == port:
                        sign = -sign
                    if third:
                        pointer = to[port][pointer] if odd else to[port].index(pointer)
                    at[who] = port
                if sorted(at) == sorted(begin):
                    tally["pointer not back"] += pointer != first
                    tally["where they began" if at == begin else "changed places"]["minus" if sign < 0 else "plus"] += 1
        out[name] = tally
    save(folder, "paths", out)


if __name__ == "__main__":
    {"known": run_known, "searches": run_searches, "strength": run_strength, "closed": run_closed, "map": run_map, "paths": run_paths}[sys.argv[1]](*sys.argv[2:])
