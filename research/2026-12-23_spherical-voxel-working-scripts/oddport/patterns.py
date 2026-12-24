"""Fixed lines Q121 and Q123: patterns of one odd port to a voxel that are cubic, within a cube of two repeats a side (64 voxels). Usage: patterns.py <out json>
A pattern is one chosen contact at every voxel. Each candidate symmetry is set by two threefold turns and, for a center, one inversion; the contacts it carries into each other go together."""
import sys, json, itertools, numpy as np
from collections import Counter
D4 = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]); L = 8; A = [x for x in itertools.product(range(0, L, 2), repeat=3) if sum(x) % 4 == 0]; ia = {x: i for i, x in enumerate(A)}; ib = {tuple((np.array(x) + 1) % L): i for i, x in enumerate(A)}; nb = 4 * len(A); assert len(A) == 32
rots = [np.array([[sg[i] * (p[i] == j) for j in range(3)] for i in range(3)]) for p in itertools.permutations(range(3)) for sg in itertools.product((1, -1), repeat=3)]; dset = {tuple(d): i for i, d in enumerate(D4)}; endB = np.array([ib[tuple((np.array(A[b // 4]) + D4[b % 4]) % L)] for b in range(nb)])
def perm(R, t):
    """Where each contact goes under x -> R x + t; None if it does not carry the net into itself."""
    keep = tuple(R @ D4[0]) in dset; out = np.empty(nb, int)
    for b in range(nb):
        x = np.array(A[b // 4]); y = x + D4[b % 4]; x2, y2 = (R @ x + t) % L, (R @ y + t) % L; a, d = (tuple(x2), R @ D4[b % 4]) if keep else (tuple(y2), -(R @ D4[b % 4]))
        if a not in ia: return None
        out[b] = 4 * ia[a] + dset[tuple(d)]
    return out
OPS = []
for R in rots:
    keep = tuple(R @ D4[0]) in dset
    for x in A: t = np.array(x) + (0 if keep else 1); p = perm(R, t); assert p is not None; OPS.append((R, t, p))
print("ways the net goes into itself", len(OPS), flush=True); T3a = [p for R, t, p in OPS if (R == np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]])).all()]; Rb = np.array([[0, 0, -1], [-1, 0, 0], [0, 1, 0]]); T3b = [p for R, t, p in OPS if (R == Rb).all()]; INV = [p for R, t, p in OPS if (R == -np.eye(3, dtype=int)).all()]; assert len(T3a) == len(T3b) == len(INV) == 32
def together(gens):
    lab = np.arange(nb)
    while True:
        new = lab.copy()
        for g in gens: m = np.minimum(new, new[g]); np.minimum.at(m, g, m.copy()); new = m
        if (new == lab).all(): return lab
        lab = new
def covers(lab):
    """All ways to choose whole groups of contacts so that every voxel has exactly one."""
    grp = {}
    for b in range(nb): grp.setdefault(int(lab[b]), []).append(b)
    ok = [g for g in grp.values() if len({b // 4 for b in g}) == len(g) and len(set(endB[g])) == len(g)]; sols = []
    def go(left, take):
        if not left: sols.append(tuple(sorted(take))); return
        a = min(left)
        for g in ok:
            sa = {b // 4 for b in g}
            if a in sa and sa <= left and not ({int(endB[b]) for b in g} & {int(endB[b]) for b in take}): go(left - sa, take + g)
    go(frozenset(range(32)), []); return sols
def sym(sol):
    S = set(sol); keep = [(R, t) for R, t, p in OPS if set(p[list(sol)].tolist()) == S]; pg = {tuple(R.ravel()) for R, t in keep}; tr = [tuple(int(c) for c in t) for R, t in keep if (R == np.eye(3, dtype=int)).all()]; return len(pg), tuple((-np.eye(3, dtype=int)).ravel()) in pg, tr
def canon(sol): return min(tuple(sorted(p[list(sol)].tolist())) for R, t, p in OPS)
found = {}
for centered in (False, True):
    seen = set(); tried = 0; labs = set()
    for a in T3a[:]:
        for b in T3b:
            for c in (INV if centered else [None]):
                lab = together([a, b] + ([c] if centered else [])); key = lab.tobytes(); tried += 1
                if key in labs: continue
                labs.add(key); seen |= set(covers(lab))
    print("centered" if centered else "any", "symmetries tried", tried, "different", len(labs), "patterns", len(seen), flush=True); kinds = {}
    for sol in seen:
        c = canon(sol)
        if c not in kinds: pg, inv, tr = sym(sol); kinds[c] = dict(turns_kept=pg, center=inv, voxels_in_its_repeat=64 // len(tr), shifts=tr, share_of_directions=sorted(Counter(b % 4 for b in sol).values()), odd=[int(b % 4) for b in sorted(sol)], times_found=0)
        kinds[c]["times_found"] += 1
    found["with_a_center" if centered else "cubic_turns_only"] = sorted(kinds.values(), key=lambda d: (d["voxels_in_its_repeat"], -d["turns_kept"]))
json.dump(dict(A=A, **found), open(sys.argv[1], "w"), indent=0)
for k, v in found.items(): print(k, len(v), [(d["voxels_in_its_repeat"], d["turns_kept"], d["center"], d["share_of_directions"], d["times_found"]) for d in v][:20])
