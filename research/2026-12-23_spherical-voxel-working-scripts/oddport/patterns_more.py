"""Added after Q123 was worked. (1) A second way for the smaller repeats: every pattern of one odd port to a voxel in the 16-voxel doubled repeat, one by one. (2) Cubic patterns with a center in a cube of three repeats a side (216 voxels). (3) Are the smallest pattern's turns all without mirror. Usage: patterns_more.py <patterns.py> <patterns.json> <out json>"""
import sys, json, itertools, numpy as np
src = open(sys.argv[1]).read(); r = {}; exec(src[src.index("import sys, json"):src.index("found = {}")]); pt = json.load(open(sys.argv[2])); d0 = [d for d in pt["cubic_turns_only"] if d["voxels_in_its_repeat"] == 8][0]; sol = tuple(4 * i + o for i, o in enumerate(d0["odd"])); S = set(sol); keep = [R for R, t, p in OPS if set(p[list(sol)].tolist()) == S]; r["smallest_pattern_ways_kept_that_are_mirrors"] = int(sum(round(np.linalg.det(R)) < 0 for R in keep)); r["ways_kept"] = len(keep)
prim = np.array([[0, 4, 4], [4, 0, 4], [4, 4, 0]]); cls = {}; lab = np.empty(32, int); inv = np.linalg.inv(prim.astype(float))
for i, x in enumerate(A): f = np.array(x) @ inv; key = tuple(np.round((f - np.floor(f + 1e-9)) * 2).astype(int) % 2); lab[i] = cls.setdefault(key, len(cls))
assert len(cls) == 8; reps = [int(np.argmax(lab == c)) for c in range(8)]; endcls = [[int(lab[endB[4 * i + d] ]) for d in range(4)] for i in reps]; sols = []
def go(c, used, take):
    if c == 8: sols.append(tuple(take)); return
    for d in range(4):
        if endcls[c][d] not in used: go(c + 1, used | {endcls[c][d]}, take + [d])
go(0, frozenset(), []); full = [tuple(4 * i + s_[lab[i]] for i in range(32)) for s_ in sols]; best = 0; cen = 0
rep_ops = {}
for R, t, p in OPS: rep_ops.setdefault(tuple(R.ravel()), []).append(p)
for so in full:
    S = set(so); al = list(so); pg = [R for R, ps in rep_ops.items() if any(set(p[al].tolist()) == S for p in ps)]; best = max(best, len(pg)); c3 = sum(1 for R in pg if abs(np.trace(np.array(R).reshape(3, 3))) == 0 and np.linalg.det(np.array(R).reshape(3, 3)) > 0 and (np.linalg.matrix_power(np.array(R).reshape(3, 3), 3) == np.eye(3)).all() and not (np.array(R).reshape(3, 3) == np.eye(3)).all()); cen += (c3 == 8 and tuple((-np.eye(3, dtype=int)).ravel()) in pg)
r["doubled_repeat"] = dict(patterns=len(full), most_turns_kept=best, cubic_with_a_center=int(cen)); print(r, flush=True)
L = 12; A = [x for x in itertools.product(range(0, L, 2), repeat=3) if sum(x) % 4 == 0]; ia = {x: i for i, x in enumerate(A)}; ib = {tuple((np.array(x) + 1) % L): i for i, x in enumerate(A)}; nA = len(A); nb = 4 * nA; endB = np.array([ib[tuple((np.array(A[b // 4]) + D4[b % 4]) % L)] for b in range(nb)]); assert nA == 108
Ra = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]]); I3 = np.eye(3, dtype=int); T3a = [perm(Ra, np.array(x)) for x in A]; T3b = [perm(Rb, np.array(x)) for x in A]; INV = [perm(-I3, np.array(x) + 1) for x in A]; labs = {}
three = lambda p: (p[p[p]] == np.arange(nb)).all(); a0 = [p for p in T3a if three(p)]; b0 = [p for p in T3b if three(p)]; r["true_threefold_turns"] = [len(a0), len(b0)]
for a in a0[:1] if len({tuple(sorted(np.unique(together([p]), return_counts=True)[1].tolist())) for p in a0}) == 1 else a0:
    for b in b0:
        for c in INV: l_ = together([a, b, c]); labs.setdefault(l_.tobytes(), l_)
def cov(lab, cap=2000):
    grp = {}
    for b in range(nb): grp.setdefault(int(lab[b]), []).append(b)
    ok = [g for g in grp.values() if len({b // 4 for b in g}) == len(g) and len(set(endB[g])) == len(g)]; mk = [(frozenset(b // 4 for b in g), frozenset(int(endB[b]) for b in g), g) for g in ok]; out = []
    def go(left, usedB, take):
        if len(out) >= cap: return
        if not left: out.append(tuple(sorted(take))); return
        a = min(left)
        for sa, sb, g in mk:
            if a in sa and sa <= left and not (sb & usedB): go(left - sa, usedB | sb, take + g)
    go(frozenset(range(nA)), frozenset(), []); return out
pats = set()
for l_ in labs.values(): pats |= set(cov(l_))
r["cube_of_three"] = dict(different_symmetries=len(labs), patterns=len(pats), odd=[[int(b % 4) for b in p] for p in sorted(pats)[:200]], A=A); json.dump(r, open(sys.argv[3], "w"), default=int); print({k: (v if k != "cube_of_three" else {a: b for a, b in v.items() if a not in ("odd", "A")}) for k, v in r.items()})
