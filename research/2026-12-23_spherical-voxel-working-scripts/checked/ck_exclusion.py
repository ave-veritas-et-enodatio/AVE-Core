"""Tests again, with the scripts of the steps themselves, what an independent check found on the three steps on exclusion (sections 9CG, 9CH and 9CI).

Usage: ck_exclusion.py <command> [arguments] <folder for the output>
  patch <net>              voxels with room for one charge: what one, two, three (below ten voxels) and all voxels that do not turn cost among voxels that turn. net: 6, 8, 10 or star
  limit                    the same voxels with no limit to the charges on one of them, against charges that exclude
  pair                     two charges with half a unit of their own on a voxel: the levels with and without the minus that nt_voxel.py puts on the pair
  angle <net>              the share of the excluding state on a closed net, by the turn at each crossing. net: 8 (that of section 9CG), 8b, 8c, 8d or 10
  blind                    on which small blocks charges that count plain have the same levels as charges that exclude; and voxels of both hands on the block of six
  filling                  half a turn through every ring of six against rest, for every filling, on the endless four-port net
  step <swap> <voxels>     voxels with room for four that keep their own rule and do not turn: how much of what runs in step around a tile of 1, 2 or 4 runs in step in it
  block                    the closed block of four of sections 9CH and 9CI: its levels by the signs round its short closed ways, for charges that exclude, that keep the voxel's own rule only, and that count plain
  hill <axis>              closed nets of four averaged over phases, as section 9CI has them: how much higher they lie if all voxels have opened both angles to 60 degrees. axis: port or "cube axis"
  chain                    four voxels in a row that keep their own rule: what the first and the second of the inner ones gain by turning
  four                     the closed block of four with room for four charges on a voxel, by the number of its voxels that do not turn
  way                      the same block with the best signs, as all its voxels open both turns together, for the picture of section 9CI
  misses                   how far the sum over small groups of section 9CI misses the known level, for all settings that were saved
Energies are in plain hops."""
import glob, inspect, itertools, json, math, os, sys, time
import numpy as np
import scipy.sparse as sp
from scipy.optimize import minimize
from scipy.sparse.linalg import eigsh

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.environ.get("AVE_SCRIPTS", os.path.join(HERE, ".."))
sys.path[:0] = [os.path.join(S, x) for x in ("byitself", "onekind", "notch")]
import bi_run as bi  # noqa: E402
import nt_voxel as nt  # noqa: E402

CELLS = {"6": ((3,), ((0,), (1,), (2,))), "8": ((2, 2), ((1, 0), (0, 1), (1, 1))), "8b": ((4,), ((1,), (2,), (3,))), "8c": ((4,), ((0,), (1,), (2,))), "8d": ((4,), ((1,), (1,), (2,))), "10": ((5,), ((1,), (2,), (3,))),
         "4": ((2,), ((0,), (1,), (1,))), "4b": ((2,), ((1,), (1,), (1,)))}                          # how many cells each way, and into which cell ports 1, 2 and 3 of a voxel of the first kind lead (port 0 stays in its own)


def closed(name):
    sizes, go = CELLS[name]
    cells = list(itertools.product(*[range(m) for m in sizes]))
    return [(i, len(cells) + cells.index(tuple((x + y) % m for x, y, m in zip(c, ((0,) * len(sizes),) [0] if k == 0 else go[k - 1], sizes))), k) for i, c in enumerate(cells) for k in range(4)], 2 * len(cells)


def low(H, seed=3):
    if H.shape[0] <= 1500:
        return float(np.linalg.eigvalsh(H.toarray())[0])
    rng = np.random.default_rng(seed)
    v = rng.normal(size=H.shape[0]) + (1j * rng.normal(size=H.shape[0]) if np.iscomplexobj(H.data) else 0)
    return float(eigsh(H, k=1, which="SA", v0=v, tol=1e-9, ncv=30, return_eigenvectors=False)[0])


def run_patch(net):
    if net == "star":
        contacts = [(0, 1 + k, k) for k in range(4)]
        return {"charges %d" % n: {"the voxel in the middle turns": low(nt.rate(contacts, [.5] * 5, n)), "it does not": low(nt.rate(contacts, [0] + [.5] * 4, n))} for n in range(1, 5)}
    contacts, V = closed(net)
    n, out = V // 2, {}
    base = low(nt.rate(contacts, [.5] * V, n))
    joined = lambda s: sum(a in s and b in s for a, b, _ in contacts)
    cost = lambda s: low(nt.rate(contacts, [0 if v in s else .5 for v in range(V)], n)) - base
    out = {"voxels": V, "charges": n, "all turn": base, "one does not": cost((0,)), "none turns": cost(tuple(range(V)))}
    pairs = {s: cost(s) for s in itertools.combinations(range(V), 2)} if V < 10 else {s: cost(s) for s in [(0, v) for v in range(1, V)]}
    out["two that touch do not, least and most"] = [f(e for s, e in pairs.items() if joined(s)) for f in (min, max)]
    apart = [e for s, e in pairs.items() if not joined(s)]
    out["two that do not touch, least and most"] = [min(apart), max(apart)]
    if V < 10:
        three = [cost(s) for s in itertools.combinations(range(V), 3) if joined(s) >= 2]
        out["three in a row do not, least and most"] = [min(three), max(three)]
    return out


def run_limit():
    out = {}
    for net, charges in (("4", (2, 3, 4)), ("6", (2, 3, 4, 5, 6))):
        contacts, V = closed(net)
        for n in charges:
            other = nt.excluding(contacts, V, n)
            out["%d voxels, %d charges" % (V, n)] = {"no limit, with the notch": nt.many(contacts, V, n, .5), "charges that exclude": float(min(v[0] for v in other.values())), "no limit, plain": -4.0 * n}
    return out


def run_pair():
    """The first routine is that of section 9CG with one sign named, the one that taking the down charge off a pair gets."""
    text, out = inspect.getsource(nt.own_rate), {}
    assert text.count("1, -1") == 1
    contacts = nt.block(4)
    for sign in (-1, 1):
        room = dict(vars(nt))
        exec(text.replace("1, -1", "1, %d" % sign), room)
        levels = room["own_rate"](contacts, 4, 50.0)
        for n in (2, 3, 4):
            e, other = np.linalg.eigvalsh(levels[n].toarray()), nt.excluding(contacts, 4, n, 50.0)
            out["%d charges, %s the minus" % (n, "with" if sign < 0 else "without")] = {"largest difference from charges that exclude, signs that multiply to plus": float(abs(e - other[1]).max()), "to minus": float(abs(e - other[-1]).max())}
    return out


def run_angle(net):
    contacts, V = closed(net)
    exact = nt.lowest(nt.rate(contacts, [.5] * V, V // 2), wide=14 if V == 8 else 40)                          # on ten voxels 30 states share the lowest level
    assert exact["all found"], exact
    share = {d: nt.share_in(exact["states"], nt.rate(contacts, [.5] * V, V // 2, degrees=d))["share"] for d in ((85, 90, 100, 110, 120, 130, 140, 150, 155, 160, 165) if V == 8 else (90, 100, 140, 150))}
    return {"voxels": V, "lowest level at 120 degrees": exact["level"], "states that have it": exact["how often"], "share of these states by angle": share}


def run_blind():
    out = {}
    for name, (contacts, V) in {"block of 4 of section 9CG": (nt.block(4), 4), "the other block of 4": closed("4b"), "block of 6 of section 9CG": (nt.block(6), 6)}.items():
        for n in range(1, V):
            half = nt.excluding(contacts, V, n)
            plain = {1: [], -1: []}
            for u in nt.patterns(contacts, V):
                places = list(itertools.combinations(range(V), n))
                number, H = {frozenset(c): i for i, c in enumerate(places)}, np.zeros((len(places),) * 2)
                for (a, b, _), sign in zip(contacts, u):
                    for i, c in enumerate(places):
                        if b in c and a not in c:
                            j = number[frozenset(c) - {b} | {a}]
                            H[i, j] -= sign
                            H[j, i] -= sign
                plain[int(round(u.prod()))] += np.linalg.eigvalsh(H).tolist()
            every = np.linalg.eigvalsh(nt.rate(contacts, [.5] * V, n).toarray())
            far = lambda x, y: float(abs(np.sort(x) - np.sort(y)).max())
            out["%s, %d charges" % (name, n)] = {"plain charges with the same signs from charges that exclude, over the better pairing of the halves": min(max(far(plain[q], half[q * r]) for q in (1, -1)) for r in (1, -1)),
                                                 "charges on voxels that turn from charges that exclude, signs that multiply to plus": far(every, half[1]), "to minus": far(every, half[-1])}
    contacts, V = nt.block(6), 6
    for hands in ([1, -1, 1, 1, 1, 1], [1, -1, 1, -1, 1, 1], [1, 1, 1, -1, -1, -1]):
        for n in (1, 2, 3):
            e, half = np.linalg.eigvalsh(nt.rate(contacts, [.5] * V, n, hands=hands).toarray()), nt.excluding(contacts, V, n)
            out["block of 6, hands %s, %d charges" % (hands, n)] = {"largest difference from charges that exclude, the better half": min(float(abs(e - v).max()) for v in half.values())}
    return out


def run_filling():
    shares = tuple(x / 20 for x in range(1, 11))
    half, _ = nt.all_half()
    a, b = nt.fuller(np.ones((4, 2, 2, 2)), 12, shares), nt.fuller(half, 12, shares)
    return {"energy for each voxel with half a turn through every ring of six, less that at rest, by charges for each voxel": {x: b[x] - a[x] for x in shares}}


class OwnTile(bi.Tile):
    """A tile as in section 9CI whose charges count minus if they change places on one voxel."""

    def __init__(self, name, s, M=4.0):
        super().__init__(name, "cube axis", M, s)
        w = np.arange(16 ** self.V)
        self.take = [d @ sp.diags((-1.0) ** bi.COUNT[w >> 4 * (a // 4) & (1 << a % 4) - 1]) for a, d in enumerate(self.take)]
        H = sp.diags(M * sum(bi.AT_REST[w >> 4 * v & 15] for v in range(self.V))).tocsr().astype(complex)
        for i, j, k in bi.TILES[name][1]:
            part = sum(self.take[4 * i + p].T @ sum(self.T[k][p, q] * self.take[4 * j + q] for q in range(4)) for p in range(4))
            H = H + part + part.conj().T
        self.H = H


def run_step(swap, voxels):
    name = {"1": "one voxel", "2": "two voxels", "4": "four voxels"}[voxels]
    tile = OwnTile(name, float(swap))
    alone, r = tile.answer()
    turn = lambda q: np.exp(1j * np.array([0, *q]))
    strongest = lambda q: np.linalg.eigvalsh(-r.conj().T @ tile.joined(turn(q)) @ r)[-1]
    grid = np.array(list(itertools.product(range(8), repeat=3))) * math.pi / 4
    begin = grid[np.argsort([-strongest(q) for q in grid])[:4]]
    best = max(-minimize(lambda q: -strongest(q), q, method="Nelder-Mead", options={"xatol": 1e-4, "fatol": 1e-9}).fun for q in begin)
    out = {"swap": float(swap), "voxels in a tile": int(voxels), "what runs in step in the tile for each unit around it, strongest": best, "level of the tile alone, for one voxel": alone}
    if voxels == "1":
        rng = np.random.default_rng(1)
        out["lowest level if every voxel runs in step on its own, for one voxel"] = min(tile.settle(turn(rng.uniform(0, 2 * math.pi, 3)), .3 * rng.normal(size=(tile.n, 2)) @ (1, 1j), False) for _ in range(12))
    return out


def run_block():
    contacts, V, M, s = nt.block(4), 4, 4.0, 1.5
    double = [[i for i, c in enumerate(contacts) if c[:2] == (a, b)] for a in (0, 1) for b in (2, 3)]
    signs = list(nt.patterns(contacts, V))
    def sort(u):
        twice = tuple(int(u[i] * u[j]) for i, j in double)
        return twice, int(np.prod([u[d[0]] for d in double]))                       # half a turn (-1) or none through each pair of contacts, and round the ring of four voxels
    def group(**more):
        return bi.Group(contacts, V, M, s, threads=4, **more)
    out = {"charges that exclude": {}, "charges that keep the voxel's own rule only": {}}
    for u in signs:
        name = str(sort(u))
        e = float(np.linalg.eigvalsh(bi.one_charge(contacts, V, u, M, s))[:8].sum())
        out["charges that exclude"][name] = min(e, out["charges that exclude"].get(name, 0))
        f = group(own=True, phase=u).lowest()
        out["charges that keep the voxel's own rule only"][name] = min(f, out["charges that keep the voxel's own rule only"].get(name, 0))
    for way, d in {"x": (1, 0, 0), "z": (0, 0, 1), "a port": (1, 1, 1)}.items():
        axis = [(d, d)] * V
        plain = {}
        for u in signs:
            plain[sort(u)] = min(plain.get(sort(u), 0), group(axis=axis, phase=u).lowest())
        best = min(plain, key=plain.get)
        first = {v: min(group(axis=axis, phase=u, own=[w == v for w in range(V)], notch=[120.0 if w == v else None for w in range(V)]).lowest() for u in signs) for v in (0, 2)}
        opened = {g: min(group(axis=axis, phase=u, notch=g, inner=g).lowest(still=1e-3) for u in ([u for u in signs if sort(u) == best][0], np.ones(8))) for g in (60.0,)}
        out["charges that count plain, up and down along " + way] = {"signs alike": plain[sort(np.ones(8))], "best signs": plain[best], "half turns of the best": str(best), "first voxel with both rules, best signs": first, "all opened to 60 degrees": opened[60.0]}
        print(way, out["charges that count plain, up and down along " + way], flush=True)
    return out


def run_hill(axis):
    """Closed nets of four voxels, averaged over the phase that a charge picks up on its way round, as in section 9CI, with every voxel opened to 60 degrees."""
    V, phases, out = 4, bi.half_of_phases(4), {}
    for net, share in bi.closed_nets(2, axis):
        contacts = [(i, 2 + (i + j) % 2, k) for i in range(2) for j, ports in enumerate(net) for k in ports]
        rows = []
        for u in phases:
            more = dict(axis=axis, phase=[u[k] for _, _, k in contacts], threads=4)
            rows.append((bi.Group(contacts, V, 4.0, 1.5, **more).lowest() / V, bi.Group(contacts, V, 4.0, 1.5, notch=60.0, inner=60.0, **more).lowest(still=1e-3) / V))
        plain, opened = np.mean(rows, axis=0)
        out[str(net)] = {"share of this net": share, "phases": 2 * len(phases), "plain, for one voxel": plain, "all opened to 60 degrees": opened, "climb for one voxel": opened - plain}
        print(net, out[str(net)], flush=True)
    return out


def run_chain():
    """Four voxels in a row, which have no closed way: what the first and the second of the two inner voxels gain by turning. An end voxel's turns play no part."""
    out = {}
    for last in (0, 2):
        contacts = [(0, 2, 0), (1, 2, 1), (1, 3, last)]
        level = {name: bi.Group(contacts, 4, 4.0, 1.5, own=True, turns=[False, b, c, False]).lowest(1e-6) for name, b, c in (("none", 0, 0), ("one", 1, 0), ("the other", 0, 1), ("both", 1, 1))}
        out["ports 0, 1, %d" % last] = dict(level, **{"the first gains": level["none"] - level["one"], "the second gains": level["one"] - level["both"]})
    return out


def run_four():
    """The closed block of four with room for four charges on a voxel, which keep their own rule: its level by the number of voxels that do not turn."""
    contacts, level = nt.block(4), {}
    for still in ((), (0,), (0, 1), (0, 2), (0, 1, 2), (0, 1, 2, 3)):
        level[" ".join(map(str, still)) or "none"] = bi.Group(contacts, 4, 4.0, 1.5, own=True, notch=[None if v in still else 120.0 for v in range(4)], threads=4).lowest()
    down = [level["none"], level["0"], min(level["0 1"], level["0 2"]), level["0 1 2"], level["0 1 2 3"]]
    return {"level by the voxels that do not turn": level, "what each further one costs, the best pair": np.diff(down).tolist()}


def run_way():
    """The closed block of four with plain charges at their best signs, up and down along x, as all its voxels open both turns together. At every angle the better of two choices of signs: the best for plain charges, or all alike."""
    contacts, V, d, level = nt.block(4), 4, (1, 0, 0), {}
    more = dict(axis=[(d, d)] * V, threads=4)
    signs = list(nt.patterns(contacts, V))
    best = min(signs, key=lambda u: bi.Group(contacts, V, 4.0, 1.5, phase=u, **more).lowest(1e-4))
    level[0] = bi.Group(contacts, V, 4.0, 1.5, phase=best, **more).lowest()
    for g in (20, 40, 60, 80, 100, 120):
        level[g] = min(bi.Group(contacts, V, 4.0, 1.5, notch=float(g), inner=float(g), phase=u, **more).lowest(still=1e-3) for u in (best, np.ones(8)))
        print(g, level[g], flush=True)
    return {"level by degrees": level}


def run_misses():
    out = {}
    for f in sorted(glob.glob(os.path.join(S, "byitself", "sum_both_*.json"))):
        d = json.load(open(f))
        exact = d["both rules, endless net, exact"]
        total = d["any direction"]["sum after groups of 0, 1, 2 ... contacts"]
        out[os.path.basename(f)[9:-5]] = {"known": exact, "sum": total[-1], "miss": total[-1] - exact}
    return out


if __name__ == "__main__":
    start, command, args, folder = time.time(), sys.argv[1], sys.argv[2:-1], sys.argv[-1]
    out = globals()["run_" + command](*args)
    out["seconds"] = round(time.time() - start, 1)
    json.dump(out, open(os.path.join(folder, "_".join([command] + args) + ".json"), "w"), indent=1)
    print(command, *args, json.dumps(out)[:1500], flush=True)
