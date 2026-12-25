"""A plus or a minus on every closed ring of voxels that no crossing can change (Q488).

Usage: lo_rings.py <command> <folder for the output>
  play    200,000 random crossings on a closed piece of our net with 128 voxels, in whole numbers; then a control in which pointers also move by themselves
  table   the signs for each pair of ports, at an even and at an odd count
  example one ring of six, before and after a charge crosses one of its contacts, for the picture
  block   the closed block of 4 with one place for a charge on each voxel: whole matrices, with an energy drawn at random for every way in which pointers and charges can stand

A table gives a sign to a voxel from the port at which its pointer stands and from whether it holds an even or an odd number of charges. For a set of ports the table is
wanted that turns over at a crossing by a port of the set and stays at a crossing by any other port. It is built from the clicks alone, nothing is put in."""
import itertools, json, os, sys, time
import numpy as np
from lo_medium import CLICK, CORNERS, LEFT, block, functools, sp

GOES = [[int(np.argmax(np.abs(M[:, s]))) for s in range(4)] for M in CLICK]                         # where a pointer goes at a click by port a when the count becomes odd
BACK = [[g.index(s) for s in range(4)] for g in GOES]                                               # and when it becomes even


def table(ports):
    """The table for a set of ports, as table[odd][place], or None if there is none."""
    sign = {(0, 0): 1}
    todo = [(0, 0)]
    while todo:
        odd, s = todo.pop()
        for a in range(4):
            new = (1, GOES[a][s]) if not odd else (0, BACK[a][s])
            v = sign[odd, s] * (-1 if a in ports else 1)
            if new not in sign:
                sign[new] = v
                todo.append(new)
            elif sign[new] != v:
                return None
    return [[sign[odd, s] for s in range(4)] for odd in (0, 1)]


def net(L):
    """A closed piece of our net with L x L x L cells of two voxels: contacts (A, B, port), A voxels first."""
    at = {c: i for i, c in enumerate(itertools.product(range(L), repeat=3))}
    N, out = len(at), []
    for c, i in at.items():
        out.append((i, N + i, 0))
        for a in range(1, 4):
            e = list(c)
            e[a - 1] = (e[a - 1] - 1) % L
            out.append((i, N + at[tuple(e)], a))
    return 2 * N, out


def rings(V, contacts, length):
    """All closed rings of so many voxels, each voxel once: as lists of (voxel, the two ports it uses)."""
    near = {v: [] for v in range(V)}
    for i, (a, b, k) in enumerate(contacts):
        near[a].append((k, b, i))
        near[b].append((k, a, i))
    out = {}

    def go(path, used):
        v = path[-1][0]
        for k, o, i in near[v]:
            if i in used:
                continue
            if o == path[0][0] and len(path) == length:
                full = path + [(o, k)]
                key = frozenset(used | {i})
                if key not in out:
                    out[key] = [(full[j][0], frozenset((full[j][1] if j else full[-1][1], full[j + 1][1]))) for j in range(length)]
            elif len(path) < length and o > path[0][0] and all(o != q for q, _ in path):
                go(path + [(o, k)], used | {i})
    for v in range(V):
        go([(v, None)], frozenset())
    return list(out.values())


def at_home(V, contacts, ring):
    """Whether a ring closes in the endless net as well, and not only by going round the closed piece. Two voxels must have one contact at most."""
    port = {(a, b): k for a, b, k in contacts} | {(b, a): k for a, b, k in contacts}
    on = [v for v, _ in ring]
    return not sum((1 if v < V // 2 else -1) * CORNERS[port[v, on[(i + 1) % len(on)]]] for i, v in enumerate(on)).any()


def run_play(folder):
    rng = np.random.default_rng(20261225)
    out = {"which sets of ports have a table": {"".join(map(str, S)): table(S) is not None for r in range(5) for S in itertools.combinations(range(4), r)}}
    pair = {frozenset(S): np.array(table(S)) for S in itertools.combinations(range(4), 2)}
    V, contacts = net(4)
    ring = rings(V, contacts, 6)
    assert all(at_home(V, contacts, r) for r in ring)
    through = [[] for _ in range(V)]
    for r, vs in enumerate(ring):
        for v, _ in vs:
            through[v].append(r)
    count, place = rng.integers(0, 5, V), rng.integers(0, 4, V)
    tables = np.array([[pair[p] for _, p in vs] for vs in ring])                                    # ring, step, odd, place
    where = np.array([[v for v, _ in vs] for vs in ring])
    step = np.arange(6)

    def signs(which):
        w = where[which]
        return tables[np.asarray(which)[:, None], step, count[w] % 2, place[w]].prod(1)
    first = signs(range(len(ring)))
    crossings, changed, tried, kinds = 0, 0, 0, set()
    while crossings < 200000:
        tried += 1
        a, b, k = contacts[rng.integers(len(contacts))]
        here, there = (a, b) if rng.random() < .5 else (b, a)
        if not count[here] or count[there] == 4:
            continue
        for v, new in ((here, count[here] - 1), (there, count[there] + 1)):
            place[v] = (GOES if new % 2 else BACK)[k][place[v]]
            count[v] = new
        crossings += 1
        near = through[here] + through[there]
        changed += int((signs(near) != first[near]).sum())
    out |= {"voxels": V, "rings of six": len(ring), "rings of six through one voxel": len(through[0]), "crossings": crossings, "times a ring's sign was found changed": changed,
            "all rings at the end as at the start": bool((signs(range(len(ring))) == first).all()), "rings with a minus": int((first < 0).sum())}
    drifts = {}
    for n in range(1, 401):                                                                         # the control: a pointer also moves by itself
        v = rng.integers(V)
        place[v] = (place[v] + rng.integers(1, 4)) % 4
        if n in (1, 10, 100, 400):
            drifts[n] = int((signs(range(len(ring))) != first).sum())
    out["rings changed after so many moves of a pointer by itself"] = drifts
    return out


def run_table(folder):
    return {"ports %d and %d" % (a + 1, b + 1): dict(zip(("even", "odd"), table((a, b)))) for a, b in itertools.combinations(range(4), 2)}


def run_example(folder):
    """One ring with pointers and charges drawn at random, and what one crossing does to its six signs."""
    rng, (V, contacts) = np.random.default_rng(4), net(4)
    ring = next(r for r in rings(V, contacts, 6) if at_home(V, contacts, r))
    count, place = rng.integers(0, 5, V), rng.integers(0, 4, V)
    signs = lambda: [table(p)[count[v] % 2][place[v]] for v, p in ring]
    state = lambda: [{"voxel": int(v), "ports of the ring": sorted(int(k) for k in p), "pointer at": int(place[v]), "charges": int(count[v]), "sign": s} for (v, p), s in zip(ring, signs())]
    moments = [state()]
    on = [v for v, _ in ring]
    for along in (True, False):                                                                     # first over a contact of the ring, then over a contact that leads away from it
        some = [(a, b, k) if way else (b, a, k) for a, b, k in contacts for way in (0, 1)]
        here, there, k = next(c for c in some if (c[0] in on) and (c[1] in on) == along and count[c[0]] and count[c[1]] < 4 and (not along or k_in_ring(ring, c)))
        for v, new in ((here, count[here] - 1), (there, count[there] + 1)):
            place[v] = (GOES if new % 2 else BACK)[k][place[v]]
            count[v] = new
        moments.append({"from": int(here), "to": int(there), "port": int(k), "over a contact of the ring": along})
        moments.append(state())
    assert np.prod([m["sign"] for m in moments[0]]) == np.prod([m["sign"] for m in moments[2]]) == np.prod([m["sign"] for m in moments[4]])
    return {"moments": moments}


def k_in_ring(ring, c):
    return all(c[2] in p for v, p in ring if v in c[:2])


def run_block(folder):
    contacts, V = block(4), 4
    pair = {frozenset(S): table(S) for S in itertools.combinations(range(4), 2)}
    ring = rings(V, contacts, 2) + rings(V, contacts, 4)
    rng, D = np.random.default_rng(7), 4 ** 4
    place = np.array(list(itertools.product(range(4), repeat=V)))
    out = {"rings of two and of four": [len(rings(V, contacts, m)) for m in (2, 4)]}
    for n in (1, 2, 3):
        occ = [sum(1 << v for v in c) for c in itertools.combinations(range(V), n)]
        at = {o: i for i, o in enumerate(occ)}

        def pointers(ms):
            return functools.reduce(sp.kron, [sp.csr_matrix(ms[v]) if v in ms else sp.identity(4, format="csr") for v in range(V)]).tocsr()
        hops, wild = sp.csr_matrix((len(occ) * D,) * 2), sp.csr_matrix((len(occ) * D,) * 2)
        for j, k, a in contacts:
            T = sp.lil_matrix((len(occ),) * 2)
            for o in occ:
                if o >> k & 1 and not o >> j & 1:
                    T[at[o ^ 1 << j ^ 1 << k], at[o]] = -1
            part = sp.kron(T.tocsr(), pointers({j: CLICK[a], k: CLICK[a].T}), format="csr")
            hops = hops + part + part.T
            part = part.tocoo()
            part = sp.csr_matrix((part.data * rng.normal(size=part.nnz), (part.row, part.col)), shape=part.shape)
            wild = wild + part + part.T
        sign = np.ones((len(ring), len(occ) * D))
        for r, vs in enumerate(ring):
            for v, p in vs:
                T = np.array(pair[p])
                sign[r] *= np.concatenate([T[o >> v & 1][place[:, v]] for o in occ])
        change = lambda H: max(abs(sp.diags(s) @ H - H @ sp.diags(s)).max() for s in sign)
        left = [[sp.block_diag([pointers({v: LEFT[x][o >> v & 1]}) for o in occ], format="csr") for x in range(3)] for v in range(V)]
        drift = -0.1 * sum(sp.kron(sp.identity(len(occ)), pointers({v: np.ones((4, 4)) - np.eye(4)}), format="csr") for v in range(V))
        H = hops + sp.diags(rng.normal(size=len(occ) * D))
        kinds, which = np.unique(sign, axis=1, return_inverse=True)
        which = np.ravel(which)
        full, mean, lowest = H.toarray(), 0, []
        for c in range(kinds.shape[1]):
            idx = np.flatnonzero(which == c)
            e, x = np.linalg.eigh(full[np.ix_(idx, idx)])
            lowest.append(e[0])
            for vs in left:
                for m in vs:                                                                        # a turn that gives minus done twice; i times it is what points
                    mean = max(mean, np.abs(np.einsum("mi,mi->i", x, m[idx][:, idx] @ x)).max())
        # i times a left-over half is a matrix with zeros on the diagonal of every real state, so ask also for all matrix elements inside a set of rings' signs
        inside = max(abs(m[np.flatnonzero(which == c)][:, np.flatnonzero(which == c)]).max() for c in range(kinds.shape[1]) for vs in left for m in vs)
        out[f"{n} charges"] = {"states": len(occ) * D, "sets of signs": int(kinds.shape[1]), "change of a sign under H, an energy at random for every way to stand": float(change(H)),
                               "the same with a strength at random for every single crossing": float(change(wild + sp.diags(rng.normal(size=len(occ) * D)))),
                               "largest mean of a left-over half": float(mean), "largest matrix element of a left-over half between states of the same signs": float(inside),
                               "change of a sign with a drift of 0.1": float(change(H + drift)), "lowest level of each set of signs, smallest and largest": [float(min(lowest)), float(max(lowest))]}
    return out


if __name__ == "__main__":
    start, folder = time.time(), sys.argv[-1]
    out = {"play": run_play, "table": run_table, "example": run_example, "block": run_block}[sys.argv[1]](folder)
    os.makedirs(folder, exist_ok=True)
    json.dump(out, open(os.path.join(folder, sys.argv[1] + ".json"), "w"), indent=1)
    print(json.dumps(out, indent=1), "%.0f s" % (time.time() - start))
