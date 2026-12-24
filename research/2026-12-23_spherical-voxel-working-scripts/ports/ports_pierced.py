"""Pierced spheres on larger blocks: which alternating choices are given by signs that repeat with the block (added while working Q16).
Usage: ports_pierced.py <folder holding cp_bloch.py> <path of hands_tests.py> <out json>"""
import os, sys
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ports_defs.py")).read(), "ports_defs", "exec"), globals())
srs = nets["srs"]; R10 = find_rings(srs, 10); cells = cells_srs(srs, R10); m = len(srs.edges); n = srs.n; PAIR = {(0, 1): 0, (0, 2): 1, (1, 2): 2}
def system(L):
    """rows: rings, then the pierce of each sphere; columns: contacts, then passes; everything repeats with L cells along each of the three steps"""
    sh = list(itertools.product(range(L), repeat=3)); ix = {r: i for i, r in enumerate(sh)}; w = lambda R: ix[tuple(x % L for x in R)]
    rows = []
    for ring in R10:
        for r0 in sh:
            row = np.zeros((m + 3 * n) * len(sh), np.uint8); cyc = [(s, tuple(x + y for x, y in zip(R, r0))) for s, R in ring]; K = len(cyc)
            for i in range(K):
                a, b, c = cyc[i], cyc[(i + 1) % K], cyc[(i + 2) % K]; e, R, _ = srs.edge_of(a[0], a[1], b[0], b[1]); row[e * len(sh) + w(R)] ^= 1
                pt = sorted(next(j for j, (bb, T, v) in enumerate(srs.nb[b[0]]) if (bb, tuple(x + y for x, y in zip(b[1], T))) == o) for o in (a, c))
                row[(m + 3 * b[0] + PAIR[tuple(pt)]) * len(sh) + w(b[1])] ^= 1
            rows.append(row)
    P = np.zeros((n * len(sh), (m + 3 * n) * len(sh)), np.uint8)
    for s in range(n):
        for i in range(len(sh)):
            for q in range(3): P[s * len(sh) + i, (m + 3 * s + q) * len(sh) + i] = 1
    return sh, w, np.array(rows), P
step = {part[0][0]: tuple(y - x for x, y in zip(part[0][1], part[1][1])) for part in cells.values()}
out_ = dict(step_of_each_kind={int(k): v for k, v in step.items()})
def even8(sig, R): return (sig + sum(R)) % 2                                                       # the choices that repeat with eight spheres
# block of 32
sh, w, E, P = system(2); one1 = np.ones(len(E), np.uint8)
R_, T_, piv = gf2_reduce(np.vstack([E, P])); left = T_[len(piv):]                                  # combinations of rows that vanish: conditions on (ring signs, pierce)
def ok(p): return not ((left @ np.concatenate([one1, p])) % 2).any()
def vec(f, sh): return np.array([f(s, R) for s in range(n) for R in sh], np.uint8)
c8 = {}
for sig in itertools.product((0, 1), repeat=4):
    p = vec(lambda s, R: even8(sig[s], R), sh); c8["".join(map(str, sig))] = bool(ok(p))
out_["choices repeating with eight spheres, signs repeating with 32"] = c8
allc = 0; chains = [(s, R) for s in range(n) for R in sh if R < tuple((x + y) % 2 for x, y in zip(R, step[s]))]
base = np.zeros(32, np.uint8); idx = [(s * 8 + sh.index(R), s * 8 + w(tuple(x + y for x, y in zip(R, step[s])))) for s, R in chains]
for bits in range(1 << 16):
    if bits % 7: continue
    p = base.copy()
    for q, (a, b) in enumerate(idx): p[a if (bits >> q) & 1 else b] = 1
    allc += ok(p)
out_["share of the alternating choices given by signs repeating with 32 (every seventh of 65536)"] = allc / len(range(0, 1 << 16, 7)); log(out_)
# block of 256: every alternating choice that repeats with 32 spheres
sh4, w4, E4, P4 = system(4); A4 = np.vstack([E4, P4]); R_, T_, piv = gf2_reduce(A4); left4 = T_[len(piv):]; log("block of 256 reduced, conditions", len(left4))
def lift(p2): return np.array([p2[s * 8 + sh.index(tuple(x % 2 for x in R))] for s in range(n) for R in sh4], np.uint8)
def ok4(p, r): return not ((left4 @ np.concatenate([r, p])) % 2).any()
b2 = np.zeros(32, np.uint8)
for a, b in idx: b2[a] = 1
g = []
for a, b in idx: p = np.zeros(32, np.uint8); p[[a, b]] = 1; g.append(ok4(lift(p), np.zeros(len(E4), np.uint8)))
out_["block of 256"] = dict(first_choice=bool(ok4(lift(b2), np.ones(len(E4), np.uint8))), swaps_of_one_row_of_spheres_given=int(sum(g)), swaps=len(g),
                            none_pierced=bool(ok4(np.zeros(256, np.uint8), np.ones(len(E4), np.uint8))), all_pierced=bool(ok4(np.ones(256, np.uint8), np.ones(len(E4), np.uint8))))
log(out_["block of 256"]); json.dump(out_, open(sys.argv[3], "w"), indent=1)
