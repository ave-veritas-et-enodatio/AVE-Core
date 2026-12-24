"""Fixed line Q19: is there a choice of one contact at each sphere of diamond whose removal leaves our net?
Usage: ports_shut.py <folder holding cp_bloch.py> <path of hands_tests.py> <out json> <largest block, spheres / 2> <part> <parts>
A complete search over choices that repeat with a block of up to 2n spheres; every block shape is tried. Nothing is stepped in time."""
import os, sys
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ports_defs.py")).read(), "ports_defs", "exec"), globals())
OUT, NMAX, PART, PARTS = sys.argv[3], *map(int, sys.argv[4:7]); dia = nets["diamond"]; srs = nets["srs"]
# diamond: A sphere at cell R has contacts t = 0..3 to the B sphere at R + D[t]
D = [T for (b, T, v) in sorted(dia.nb[0], key=lambda x: x[1])]; assert len(D) == 4
def rings(L):
    out_ = []
    for ring in find_rings(dia, L):
        c = ring if ring[0][0] == 0 else ring[1:] + ring[:1]; row = []
        for i in range(L):
            a, b = c[i], c[(i + 1) % L]
            if a[0] == 1: a, b = b, a
            row.append((a[1], D.index(tuple(y - x for x, y in zip(a[1], b[1])))))
        o = row[0][0]; out_.append([(tuple(x - y for x, y in zip(R, o)), t) for R, t in row])
    return out_
R6, R8 = rings(6), rings(8)
def shells(adj, s0, depth):
    seen = {s0}; fr = [s0]; sz = []
    for _ in range(depth):
        nx = []
        for v in fr:
            for w in adj(v):
                if w not in seen: seen.add(w); nx.append(w)
        sz.append(len(nx)); fr = nx
    return sz
def srs_adj(v): return [(b, tuple(x + y for x, y in zip(v[1], T))) for (b, T, _) in srs.nb[v[0]]]
def tens(adj, s0):
    """closed walks of ten contacts through s0 with no repeated sphere"""
    dist = {s0: 0}; fr = [s0]
    for d in range(1, 6):
        fr = [w for v in fr for w in adj(v) if w not in dist and not dist.update({w: d})]
    cnt = 0
    def go(path, st):
        nonlocal cnt
        for w in adj(path[-1]):
            if w == s0 and len(path) == 10: cnt += 1
            if len(path) < 10 and w not in st and w in dist and dist[w] <= 10 - len(path): st.add(w); path.append(w); go(path, st); path.pop(); st.discard(w)
    go([s0], {s0}); return cnt // 2
want = (shells(srs_adj, (0, (0, 0, 0)), 8), tens(srs_adj, (0, (0, 0, 0)))); found = []; kinds = {}; blocks = tried = left = 0
def shapes(n):
    for a in range(1, n + 1):
        if n % a: continue
        for d in range(1, n // a + 1):
            if (n // a) % d: continue
            f = n // a // d
            for b in range(d):
                for c in range(f):
                    for e in range(f): yield a, b, c, d, e, f                     # block steps (a,b,c), (0,d,e), (0,0,f)
job = 0
for n in range(1, NMAX + 1):
    for (a, b, c, d, e, f) in shapes(n):
        job += 1
        if job % PARTS != PART: continue
        blocks += 1
        def red(R):
            x, y, z = R; q = x // a; x -= q * a; y -= q * b; z -= q * c; q = y // d; y -= q * d; z -= q * e; return x, y, z % f
        cells_ = [(x, y, z) for x in range(a) for y in range(d) for z in range(f)]; ix = {r: i for i, r in enumerate(cells_)}
        to = [[ix[red(tuple(x + y for x, y in zip(r, t)))] for t in D] for r in cells_]
        cons = set()
        for ring in R6 + R8:
            for r in cells_: cons.add(frozenset(4 * ix[red(tuple(x + y for x, y in zip(r, R)))] + t for R, t in ring))
        cons = [q for q in cons if not any(p < q for p in cons)]; at = [[] for _ in range(4 * n)]
        for i, q in enumerate(cons):
            for x in q: at[x].append(i)
        size = [len(q) for q in cons]; choice = [-1] * n; usedB = [False] * n; kept = [0] * len(cons); hit = [0] * len(cons)
        sols = []
        def put(i, t, s):
            """sphere i loses contact t: the other three are kept"""
            bad = False
            for u in range(4):
                for q in at[4 * i + u]:
                    if u == t: hit[q] += s
                    else: kept[q] += s
                    if s > 0 and kept[q] == size[q]: bad = True
            return bad
        def go(left_):
            global tried
            if left_ == 0: sols.append(tuple(choice)); return
            best = None                                                            # the A sphere with the fewest choices left
            for i in range(n):
                if choice[i] < 0:
                    o = [t for t in range(4) if not usedB[to[i][t]]]
                    if best is None or len(o) < len(best[1]): best = (i, o)
                    if len(o) < 2: break
            i, o = best
            if left_ == n: i, o = 0, [0]                                             # the first choice may be fixed: turns of diamond carry the four contacts into one another, and every block shape is tried
            for t in o:
                tried += 1; choice[i] = t; usedB[to[i][t]] = True; bad = put(i, t, 1)
                if not bad: go(left_ - 1)
                put(i, t, -1); choice[i] = -1; usedB[to[i][t]] = False
        go(n); left += len(sols)
        for ch in sols:
            lost = {to[i][ch[i]]: i for i in range(n)}
            def adj(v):
                R = v[1]; i = ix[red(R)]
                if v[0] == 0: return [(1, tuple(x + y for x, y in zip(R, D[t]))) for t in range(4) if t != ch[i]]
                o = []
                for t in range(4):
                    A = tuple(x - y for x, y in zip(R, D[t]))
                    if ch[ix[red(A)]] != t: o.append((0, A))
                return o
            sig = tuple(sorted(set((tuple(shells(adj, (s, r), 8)), tens(adj, (s, r))) for s in (0, 1) for r in cells_)))
            kinds[str(sig)] = kinds.get(str(sig), 0) + 1
            if sig == ((tuple(want[0]), want[1]),): found.append(dict(half_block=n, steps=[[a, b, c], [0, d, e], [0, 0, f]], removed=list(ch)))
    log("half block", n, "shapes", blocks, "steps", tried, "with no ring under ten", left, "ours", len(found))
json.dump(dict(ours_shells=want[0], ours_ten_rings_at_a_sphere=want[1], six_ring_kinds=len(R6), eight_ring_kinds=len(R8), contacts=D, blocks=blocks, steps=tried, choices_with_no_ring_under_ten=left, kinds=kinds, ours_found=len(found), examples=found[:40]), open(OUT, "w"), indent=1)
