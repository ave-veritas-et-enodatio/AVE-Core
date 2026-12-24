"""The parts of the step on linking that need no film: which rules let light be, arrivals of new voxels, the two speeds, the arithmetic.
Usage: ln_net.py rules|light|hop|parted|grow|gain|speeds|counts|table [number]"""
import sys, json, math, itertools, numpy as np, scipy.sparse as sp
from collections import defaultdict
PI = math.pi; E4 = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(3)


def diamond(n):
    """A closed block of n by n by n cubic repeats of the four-port net: 8 n^3 voxels. Contacts run from kind A to kind B through port i. Rings: the closed walks of six voxels, as signed contacts."""
    fcc = [(0, 0, 0), (0, 2, 2), (2, 0, 2), (2, 2, 0)]; A = [tuple(4 * np.array(c) + f) for c in itertools.product(range(n), repeat=3) for f in fcc]; ia = {a: k for k, a in enumerate(A)}; L = 4 * n; port = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]; ib = {tuple((np.array(a) + 1) % L): k for k, a in enumerate(A)}; con = []
    for a in A:
        for i, p in enumerate(port): con.append((ia[a], len(A) + ib[tuple((np.array(a) + p) % L)], i))
    num = {(c[0], c[2]): k for k, c in enumerate(con)}; rings = []
    for a in A:
        for left in range(4):                                                    # the ring round the gap neck whose axis is port "left": it uses the other three
            i, j, k = [x for x in range(4) if x != left]; r = []; at = np.array(a)
            for go, back in ((i, j), (k, i), (j, k)): r.append((num[(ia[tuple(at % L)], go)], 1)); at = at + port[go] - np.array(port[back]); r.append((num[(ia[tuple(at % L)], back)], -1))
            assert tuple(at % L) == a; key = frozenset(c for c, _ in r); rings.append((key, r))
    seen = {}
    for k, r in rings: seen.setdefault(k, r)
    return 2 * len(A), con, list(seen.values())


def rules():
    """Q400 and Q401 on closed blocks of 8 and 64 voxels, and the levels of one handle."""
    out = {}
    for n in (1, 2):
        nv, con, rg = diamond(n); M = np.zeros((len(con), len(rg)), int)
        for r, ring in enumerate(rg):
            for c, s in ring: M[c, r] += s
        # M[c, r]: net crossings of the loop round contact c with the loop that runs along ring r
        ang = np.arange(0, 720) * PI / 360; ok = [k for k, th in enumerate(ang) if np.abs(np.exp(2j * th * M) - 1).max() < 1e-9]; rng = np.random.default_rng(400); bad = 0; tried = 0
        for _ in range(400):
            x, y = rng.integers(-3, 4, len(con)), rng.integers(-3, 4, len(rg)); G = x @ M; E = -(M @ y); q = int(x @ M @ y)     # x loops round contacts, y loops along rings: lines through ring necks G, through contacts E, twists q
            for c in range(len(con)): x[c] += 1; bad += (int(x @ M @ y) - q - E[c]) % 2 != 0; x[c] -= 1; tried += 1
            for r in range(len(rg)): y[r] += 1; bad += (int(x @ M @ y) - q - G[r]) % 2 != 0; y[r] -= 1; tried += 1
            # the same pattern laid with other loops has the same twists
            v = rng.integers(nv); x2 = x.copy()
            for c, (a, b, _) in enumerate(con): x2[c] += int(a == v) - int(b == v)
            assert np.array_equal(x2 @ M, G) and int(x2 @ M @ y) == q
        out["%d voxels" % nv] = {"contacts": len(con), "rings": len(rg), "contacts per ring": sorted(set(len(r) for r in rg)), "rings per contact": sorted(set(np.abs(M).sum(1).tolist())), "angles in degrees, of 720 tried, at which every pair of loops can be at rest": [float(np.degrees(ang[k])) for k in ok], "moves tried on random patterns": tried, "moves for which the relabelling fails": int(bad)}
    return out


def handle(th, stE, stG, Ka, Kb, L):
    """One handle: a loop round a voxel neck and one round the gap neck that it crosses. States: whole numbers of lines through each."""
    e = np.arange(-L, L + 1); n = len(e); E, G = np.meshgrid(e, e, indexing="ij"); idx = np.arange(n * n).reshape(n, n); H = np.diag((stE[:, None] + stG[None, :]).ravel()).astype(complex)
    for i in range(n):
        for j in range(n):
            if j + 1 < n: H[idx[i, j + 1], idx[i, j]] += -Ka * np.exp(1j * th * e[i])           # one more loop round the voxel neck: one more line through the gap neck
            if i > 0: H[idx[i - 1, j], idx[i, j]] += -Kb * np.exp(1j * th * e[j])
    return H + (H - np.diag(np.diag(H))).conj().T


def light(L=9):
    """Q401: the levels of one handle under the two rules, with any stores, and what an angle in between costs."""
    rng = np.random.default_rng(401); e = np.arange(-L, L + 1); worst = 0.; rows = []
    for _ in range(12):
        a, b, ka, kb = rng.uniform(.05, 1), rng.uniform(.05, 1), rng.uniform(.3, 3), rng.uniform(.3, 3); sE = a * e ** 2 / 2 + rng.uniform(-.3, .3, len(e)); sG = b * e ** 2 / 2 + rng.uniform(-.3, .3, len(e)); w0 = np.linalg.eigvalsh(handle(0, sE, sG, ka, kb, L)); w1 = np.linalg.eigvalsh(handle(PI, sE, sG, ka, kb, L)); worst = max(worst, np.abs(w0 - w1).max())
    s = .02 * e ** 2 / 2
    for deg in (0, 30, 60, 90, 120, 150, 180): rows.append([deg, float(np.linalg.eigvalsh(handle(math.radians(deg), s, s, 1., 1., L))[0])])
    return {"states": int(len(e) ** 2), "settings tried": 12, "largest difference between the two rules, over all levels": float(worst), "lowest level against the angle per line, both closing strengths 1, stores 0.02": rows}


def hop(draws=200, n=12):
    """Q408: does a hop of first order in the wavenumber join the two lowest turning states of an end? n directions of the line at the end; a full turn counts minus."""
    rng = np.random.default_rng(408); S = np.zeros((n, n)); [S.__setitem__(((j + 1) % n, j), -1. if j == n - 1 else 1.) for j in range(n)]; P = lambda k: np.linalg.matrix_power(S, k); R = P(n // 6); half = P(n // 2); d = np.array([[math.cos(PI * m / 3), math.sin(PI * m / 3)] for m in range(6)]); res = {}
    turn = lambda T, m: np.linalg.matrix_power(R, m) @ T @ np.linalg.matrix_power(R, m).T
    for kind in ("reads the same when time runs backward", "the line's direction reverses with time"):
        big = []; other = []
        for _ in range(draws):
            T = rng.normal(size=(n, n)); O = rng.normal(size=(n, n))
            if kind[0] == "t": T = T + 1j * rng.normal(size=(n, n)); O = O + 1j * rng.normal(size=(n, n)); T = (T + half @ T.conj() @ half.T) / 2; O = (O + half @ O.conj() @ half.T) / 2
            T = (T + turn(T, 3).conj().T) / 2; O = sum(turn(O, m) for m in range(6)) / 6; O = (O + O.conj().T) / 2; hops_ = [turn(T, m) for m in range(6)]; assert all(np.allclose(hops_[m], hops_[(m + 3) % 6].conj().T) for m in range(6)); H0 = O + sum(hops_); H0 = H0 + 40 * (2 * np.eye(n) - S - S.T); assert np.allclose(H0, H0.conj().T)
            w, U = np.linalg.eigh(H0); low = U[:, :2]; assert abs(w[1] - w[0]) < 1e-9 and w[2] - w[1] > .5; first = [sum(1j * d[m][x] * hops_[m] for m in range(6)) for x in range(2)]; big.append(max(np.abs(low.conj().T @ F @ low).max() for F in first))
            t = np.linalg.eigvals(np.linalg.lstsq(low, R @ low, rcond=None)[0]); other.append(np.sort(np.angle(t)) * 180 / PI)
        res[kind] = dict(draws=draws, **{"largest first-order link of the two lowest": float(max(big)), "smallest": float(min(big)), "typical": float(np.median(big)), "a sixth of a turn gives the two lowest a phase of, in degrees": np.round(np.mean(other, 0), 6).tolist()})
    return res


def parted(N=12):
    """Q407: one neck with one line through it. State k: k loops have been added to that line, which puts k full twists in it (kept round a closed tally of N).
    The loop move counts as the rule says; a full turn of all that lies beyond the neck is a motion and has no sign of its own. The swap is read from ln_film.py: it is the rule's sign, and no loop changes it."""
    R = np.zeros((N, N), complex); [R.__setitem__(((k + 1) % N, k), 1) for k in range(N)]; rows = []
    for name, sign in (("plain", 1), ("sign", -1)):
        w, U = np.linalg.eig(sign * R)
        for deg in (0, 60, 120, 180):
            u = U[:, int(np.argmin(np.abs(w - np.exp(1j * math.radians(deg)))))]; turn = complex(u.conj() @ R @ u / (u.conj() @ u)); assert np.allclose(R @ u, turn * u); rows.append([name, deg / 360, sign, round(turn.real, 12), round(turn.imag, 12)])
    return {"columns": ["rule", "fluxoids parked in the neck", "swap", "full turn, real part", "full turn, the part out of line"], "rows": rows}


# ---- arrivals ----
class Skin:
    """A closed surface built from voxel walls and tubes, for any four-port net. Each wall is a truncated tetrahedron with its four small faces open and a middle point on each large face. Points: (voxel, i, j) on the rim of port i nearest port j; (voxel, 'm', k) in the middle of the face away from port k."""
    order = None
    def __init__(s):
        s.round, s.nv, s.tube = {}, 0, {}                                           # round[point] = neighbors counterclockwise as seen from outside; tube[(voxel, port)] = (voxel, port, map of rim points)
        if Skin.order is None:
            pos = {(i, j): 2 * E4[i] + E4[j] for i in range(4) for j in range(4) if i != j}; mid = {k: -1.2 * E4[k] for k in range(4)}; O = {}
            for (i, j), x in pos.items():
                k, l = [a for a in range(4) if a not in (i, j)]; nb = {("e", j, i): pos[(j, i)], ("m", k): mid[k], ("m", l): mid[l], ("r", i, k): pos[(i, k)], ("r", i, l): pos[(i, l)], ("t",): x + E4[i]}; n = x / np.linalg.norm(x); u = np.cross(n, E4[i]); u /= np.linalg.norm(u); v = np.cross(n, u); O[(i, j)] = sorted(nb, key=lambda q: math.atan2((nb[q] - x) @ v, (nb[q] - x) @ u))
            for k in range(4):
                n = -E4[k]; pts = [(i, j) for i in range(4) for j in range(4) if i != j and k not in (i, j)]; u = np.cross(n, E4[(k + 1) % 4]); u /= np.linalg.norm(u); v = np.cross(n, u); O[("m", k)] = sorted(pts, key=lambda q: math.atan2((pos[q] - mid[k]) @ v, (pos[q] - mid[k]) @ u))
            Skin.order = O; Skin.rim = {i: sorted((j for j in range(4) if j != i), key=lambda j: math.atan2((E4[j] - E4[i]) @ np.cross(E4[i], s.any(i)), (E4[j] - E4[i]) @ s.any(i))) for i in range(4)}     # rim points of port i, counterclockwise as seen from outside
    @staticmethod
    def any(i): u = np.cross(E4[i], [.3, .5, .81]); return u / np.linalg.norm(u)
    def voxel(s): s.nv += 1; return s.nv - 1
    def join(s, v, i, w, k, twist):
        """Joins port i of voxel v to port k of voxel w by a tube; the rims run opposite ways round, and twist says which points face each other."""
        a, b = Skin.rim[i], Skin.rim[k]; m = {a[x]: b[(twist - x) % 3] for x in range(3)}; s.tube[(v, i)] = (w, k, m); s.tube[(w, k)] = (v, i, {y: x for x, y in m.items()})
    def cut(s, v, i): w, k, _ = s.tube.pop((v, i)); s.tube.pop((w, k)); return w, k
    def nbrs(s, p):
        v, i, j = p
        if i == "m": return [(v, a, b) for a, b in Skin.order[("m", j)]]
        out = []
        for q in Skin.order[(i, j)]:
            if q[0] == "e": out.append((v, q[1], q[2]))
            elif q[0] == "r": out.append((v, q[1], q[2]))
            elif q[0] == "m": out.append((v, "m", q[1]))
            else: w, k, m = s.tube[(v, i)]; out.append((w, k, m[j]))
        return out
    def check(s):
        """Every edge has two sides, and the whole is one closed surface: returns its number of handles."""
        pts = [(v, i, j) for v in range(s.nv) for i in range(4) for j in range(4) if i != j] + [(v, "m", k) for v in range(s.nv) for k in range(4)]; nb = {p: s.nbrs(p) for p in pts}; E = 0; nxt = {}
        for p in pts:
            for a, q in enumerate(nb[p]): assert p in nb[q]; E += 1; nxt[(q, p)] = (p, nb[p][a - 1])          # face on the left of the step from q to p
        faces = 0; seen = set()
        for h in nxt:
            if h in seen: continue
            faces += 1; g = h
            while g not in seen: seen.add(g); g = nxt[g]
        chi = len(pts) - E // 2 + faces; assert chi % 2 == 0; return 1 - chi // 2


def way(s, a, goal, bar):
    prev = {a: None}; st = [a]
    for u in st:
        if goal(u): break
        for v in s.nbrs(u):
            if v not in prev and not bar(u, v): prev[v] = u; st.append(v)
    else: raise RuntimeError("no way")
    out = [u]
    while prev[out[-1]] is not None: out.append(prev[out[-1]])
    return out[::-1]


def strip(s, path, first=None, last=None, closed=False):
    """As carry() in ln_film.py: edges laid, edges crossed by the strip's left side."""
    p, d = defaultdict(int), defaultdict(int); und = lambda u, v: (u, v) if str(u) < str(v) else (v, u); n = len(path)
    def swing(v, a, b):                                                          # spokes strictly between a and b, counterclockwise from a
        o = s.nbrs(v); i = (o.index(a) + 1) % len(o)
        while o[i] != b: d[und(v, o[i])] ^= 1; i = (i + 1) % len(o)
    if not closed:
        o = s.nbrs(path[0]); k = o.index(path[1])
        while k != first: k = (k + 1) % len(o); d[und(path[0], o[k])] ^= 1
        o = s.nbrs(path[-1]); i = (last + 1) % len(o)
        while o[i] != path[-2]: d[und(path[-1], o[i])] ^= 1; i = (i + 1) % len(o)
    for k in range(n if closed else n - 1):
        u, v = path[k], path[(k + 1) % n]; p[und(u, v)] ^= 1
        if closed or k < n - 2: swing(v, path[(k + 2) % n], u)
    return p, d


def signs(s, rng):
    """All pairs of hops and loops on a net, read off its skin alone. Returns the counts of the tests."""
    seat = {v: ((v, "m", int(rng.integers(4))), int(rng.integers(6))) for v in range(s.nv)}; con = sorted({min((k, t[:2]), (t[:2], k)) for k, t in s.tube.items()}); ops, tag = [], []
    for (v, i), (w, k) in con:
        a, b = seat[v], seat[w]; ok = lambda x, y: x[0] == y[0] or (x[:2], y[:2]) in (((v, i), (w, k)),); q = way(s, a[0], lambda z: z == b[0], lambda x, y: not ok(x, y)); ops.append(strip(s, q, a[1], b[1])); tag.append(("hop", v, w))
    for (v, i), _ in con: ops.append(strip(s, [(v, i, j) for j in Skin.rim[i]], closed=True)); tag.append(("neck",))
    # rings: one for each contact outside a tree that spans the net
    tree, st = {0: None}, [0]
    adj = defaultdict(list); [(adj[a[0]].append((a, b)), adj[b[0]].append((b, a))) for a, b in con]
    for v in st:
        for a, b in adj[v]:
            if b[0] not in tree: tree[b[0]] = (a, b); st.append(b[0])
    intree = {min(x, x[::-1]) for x in tree.values() if x}; middles = {x[0] for x in seat.values()}
    for a, b in con:
        if (a, b) in intree or (b, a) in intree: continue
        up = lambda v: [] if tree[v] is None else [tree[v]] + up(tree[v][0][0]); x, y = up(a[0]), up(b[0])
        while x and y and x[-1] == y[-1]: x.pop(); y.pop()
        walk = [(a, b)] + [(q, p) for p, q in y] + x[::-1]; pts = []                                            # contacts in order, each as (port left, port entered)
        for h, (p, q) in enumerate(walk):
            p2 = walk[(h + 1) % len(walk)][0]; m = s.tube[p][2]; j = Skin.rim[p[1]][0]
            if not pts: pts = [(p[0], p[1], j)]; start = pts[0]
            z = pts[-1]; assert z[:2] == p; pts.append((q[0], q[1], m[z[2]])); goal = (lambda t, e=p2: t[:2] == e) if h + 1 < len(walk) else (lambda t: t == start); pts += way(s, pts[-1], goal, lambda c, d: c[0] != d[0] or d in middles)[1:]
        assert pts[-1] == pts[0]; pts.pop()
        if len(set(pts)) < len(pts): continue
        ops.append(strip(s, pts, closed=True)); tag.append(("ring",))
    idx = {}; P, D = [[], []], [[], []]
    for r, (p, d) in enumerate(ops):
        for src, M in ((p, P), (d, D)):
            for k, x in src.items():
                if x % 2: M[0].append(r); M[1].append(idx.setdefault(k, len(idx)))
    P, D = (sp.csr_matrix((np.ones(len(M[0]), int), (M[0], M[1])), (len(ops), len(idx))) for M in (P, D)); C = np.asarray((D @ P.T).todense()); C = (C + C.T) % 2; h = [k for k, t in enumerate(tag) if t[0] == "hop"]; lo = [k for k, t in enumerate(tag) if t[0] != "hop"]; H = C[np.ix_(h, h)].copy(); np.fill_diagonal(H, 0); sh = np.array([[len({tag[a][1], tag[a][2]} & {tag[b][1], tag[b][2]}) for b in h] for a in h]); np.fill_diagonal(sh, 9); same = np.array([[tag[a][1] == tag[b][1] or tag[a][2] == tag[b][2] for b in h] for a in h]); plus = tot = 0
    for v in range(s.nv):
        at = [r for r, k in enumerate(h) if v in tag[k][1:]]
        for x, y, z in itertools.combinations(at, 3): tot += 1; plus += (H[x, y] + H[y, z] + H[x, z]) % 2 == 0
    return dict(voxels=s.nv, contacts=len(con), handles=s.check(), rings=sum(t[0] == "ring" for t in tag), **{"hop pairs that both enter or both leave a shared voxel and count opposite by order, of all such": [int(((sh == 1) & same & (H == 1)).sum() // 2), int(((sh == 1) & same).sum() // 2)], "hop pairs that share none and count opposite": int(((sh == 0) & (H == 1)).sum() // 2), "loop pairs that count opposite": int(C[np.ix_(lo, lo)].sum() // 2), "loop and hop pairs that count opposite": int(C[np.ix_(lo, h)].sum()), "swaps tried": tot, "swaps that count plus": int(plus)})


def drawn(s, walk, track):
    """The strip of a closed walk of contacts on the skin. Every line passes a contact at the same rim point, so lines that go the same way run side by side."""
    pts = []
    for h, (p, q) in enumerate(walk):
        nxt = walk[(h + 1) % len(walk)][0]; pts += [(*p, track[p]), (*q, track[q])]; pts += way(s, pts[-1], lambda t, e=(*nxt, track[nxt]): t == e, lambda c, d: c[0] != d[0] or d[1] == "m")[1:-1]
    out = [x for k, x in enumerate(pts) if x != pts[k - 1]]; k = 0
    while k < len(out) and len(out) > 2:                                         # steps straight back on themselves carry nothing
        if out[k - 1] == out[(k + 1) % len(out)]: a, b = sorted((k, (k + 1) % len(out)), reverse=True); del out[a]; del out[b]; k = max(0, k - 2)
        else: k += 1
    return strip(s, out, closed=True)


def grow(arrive=128, lines=200):
    """Q409: a block of 64 voxels, grown by new voxels that each cut two contacts and join the four loose ends."""
    rng = np.random.default_rng(409); nv, con, _ = diamond(2); s = Skin(); [s.voxel() for _ in range(nv)]; track, chain = {}, {}
    for a, b, i in con: s.join(a, i, b, i, int(rng.integers(3))); track[(a, i)] = j = Skin.rim[i][0]; track[(b, i)] = s.tube[(a, i)][2][j]; chain[((a, i), (b, i))] = [((a, i), (b, i))]
    old = list(chain); adj = defaultdict(list); [(adj[a[0]].append((a, b)), adj[b[0]].append((b, a))) for a, b in old]; tree, st = {0: None}, [0]
    for v in st:
        for a, b in adj[v]:
            if b[0] not in tree: tree[b[0]] = (a, b); st.append(b[0])
    up = lambda v: [] if tree[v] is None else [tree[v]] + up(tree[v][0][0]); intree = {frozenset(x) for x in tree.values() if x}; free = [c for c in old if frozenset(c) not in intree]
    def round_(steps):                                                           # a closed walk from steps out of voxel 0 and back along the tree, without steps straight back
        o = []
        for x in steps:
            if o and o[-1] == x[::-1]: o.pop()
            else: o.append(x)
        while len(o) > 1 and o[0] == o[-1][::-1]: o = o[1:-1]
        return o
    rings = [round_(up(a[0])[::-1] + [(a, b)] + [x[::-1] for x in up(b[0])]) for a, b in free]; many = []
    while len(many) < lines:
        v, w = 0, []
        for _ in range(int(rng.integers(8, 40))): x = adj[v][int(rng.integers(4))]; w.append(x); v = x[1][0]
        w = round_(w + [x[::-1] for x in up(v)])
        if len(w) > 3: many.append(w)
    def twist_sign(walks):                                                       # the sign of each line when every neck loop and every ring is at rest
        R, S = [drawn(s, w, track) for w in walks[0]], [drawn(s, w, track) for w in walks[1]]; hit = lambda A, B: sum(1 for k, v in A[1].items() if v % 2 and B[0].get(k, 0) % 2) % 2; X = np.array([[hit(a, b) for b in R] for a in R]); assert np.array_equal(X, X.T) and not X.diagonal().any(); out = []
        for w, g in zip(many, S): c = defaultdict(int); [c.__setitem__(frozenset(x), c[frozenset(x)] + 1) for x in w]; y = np.array([c[frozenset(f)] % 2 for f in free]); out.append((int(np.triu(np.outer(y, y) * X, 1).sum()) + sum(int(y[r]) * hit(g, R[r]) for r in range(len(R)))) % 2)
        return np.array(out)
    before = twist_sign((rings, many)); start = signs(s, rng); done = 0; ind = lambda: sorted({min((k, t[:2]), (t[:2], k)) for k, t in s.tube.items()})
    while done < arrive:
        cs = ind(); x, y = (cs[int(k)] for k in rng.choice(len(cs), 2, replace=False)); four = [x[0], x[1], y[0], y[1]]
        if len({f[0] for f in four}) < 4: continue
        s.cut(*x[0]); s.cut(*y[0]); v = s.voxel(); pp = [int(p) for p in rng.permutation(4)]
        for p, f in zip(pp, four): s.join(v, p, f[0], f[1], int(rng.integers(3))); track[(v, p)] = s.tube[f][2][track[f]]
        for (a, b), p, q in ((x, pp[0], pp[1]), (y, pp[2], pp[3])):
            for c in chain:
                for h, z in enumerate(chain[c]):
                    if z == (a, b): chain[c][h:h + 1] = [(a, (v, p)), ((v, q), b)]; break
                    if z == (b, a): chain[c][h:h + 1] = [(b, (v, q)), ((v, p), a)]; break
        done += 1
    long = lambda w: [z for x in w for z in (chain[x] if x in chain else [q[::-1] for q in chain[x[::-1]][::-1]])]; after = twist_sign(([long(w) for w in rings], [long(w) for w in many])); return {"start": start, "grown": signs(s, rng), "arrivals": done, "old lines drawn at random": lines, "of these with a minus before": int(before.sum()), "whose sign is the same after": int((before == after).sum()), "contacts passed by the longest, before and after": [max(map(len, many)), max(len(long(w)) for w in many)]}


def gain():
    """Q410: four places joined in pairs, a new voxel that can arrive between them and leave again, two ends told apart only by their lines. Every move gains."""
    pairs = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]; st = [(n, a, b) for n in range(4) for a in range(5) for b in range(5) if a != b and (n == 3 or 4 not in (a, b))]; ix = {x: k for k, x in enumerate(st)}; N = len(st); swap = np.zeros((N, N)); [swap.__setitem__((ix[(n, b, a)], ix[(n, a, b)]), 1) for n, a, b in st]; rows = []; t = 1.
    for w_ in (.01, .03, .1, .3, 1, 3, 10):
        for push in (0, .5, .9, .99):
            D = 1. * 5; w = w_ * D; H = np.zeros((N, N))
            for (n, a, b), k in ix.items():
                H[k, k] += D * (1 - push) if n == 3 else 0
                if n < 3 : H[ix[(3, a, b)], k] -= w; H[k, ix[(3, a, b)]] -= w                        # arrive, leave
                for who in (0, 1):
                    z = (a, b)[who]; to = [q for pr in pairs[n] for q in pr if z in pr and q != z] if n < 3 else ([4] if z < 4 else range(4))
                    for q in to:
                        x = (n, q, b) if who == 0 else (n, a, q)
                        if x in ix: H[ix[x], k] -= t
            assert np.allclose(H, H.T); e, U = np.linalg.eigh(H); ev = np.linalg.eigvalsh(H + 1e3 * (np.eye(N) - swap)); od = np.linalg.eigvalsh(H + 1e3 * (np.eye(N) + swap)); rows.append([w_, push, float(e[0]), float(od[0] - ev[0]), float(U[:, 0] @ swap @ U[:, 0]), bool((U[:, 0] > 1e-12).all() or (U[:, 0] < -1e-12).all())])
    return {"states": N, "columns": ["arrival strength over the cost of a voxel", "push over that cost", "lowest level", "odd above even by", "sign of the lowest under a swap", "no change of sign anywhere in it"], "rows": rows, "smallest gap": min(r[3] for r in rows), "all lowest are even": all(abs(r[4] - 1) < 1e-9 for r in rows), "all of one sign": all(r[5] for r in rows)}


def speeds():
    """Q411: light's speed on the four-port net, an end's top speed, and the ring's closing strength when the hop alone makes it."""
    # light: store u for each line through a contact, closing strength K for each ring; small ripples. Rates from the ring matrix at wavenumber k
    A = [E4[0] - E4[i] for i in (1, 2, 3)]
    def rate(k):
        # contact variables at one wave vector: contact i from A at x to B at x + e_i, phase at its middle
        rows = []
        for left in range(4):
            i, j, l = [x for x in range(4) if x != left]; at = np.zeros(3); r = np.zeros(4, complex)
            for go, back in ((i, j), (l, i), (j, l)): r[go] += np.exp(1j * k @ (at + E4[go] / 2)); at = at + E4[go] - E4[back]; r[back] -= np.exp(1j * k @ (at + E4[back] / 2))
            assert np.linalg.norm(at) < 1e-12; rows.append(r)
        C = np.array(rows); return np.sqrt(np.clip(np.linalg.eigvalsh(C.conj().T @ C), 0, None))             # rate over the root of 2 u K, in 1 over Planck's constant over two pi
    sp_ = []
    for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 2, 3]): d = np.array(d) / np.linalg.norm(d); w = rate(.02 * d) / .02; sp_.append((w * math.sqrt(2)).tolist())
    # an end's band: levels plus and minus the size of f
    f = lambda k: np.exp(1j * k @ E4.T).sum(-1); g = np.array(list(itertools.product(np.linspace(0, 2 * PI, 41)[:-1], repeat=3))) @ (np.linalg.inv(np.array(A)).T); best = 0.
    rng = np.random.default_rng(411); near = [np.array([math.sqrt(3) * PI / 2, y, 0]) for y in np.linspace(-1.5, 1.5, 61)]; h = 1e-5
    pts = np.concatenate([g, np.array(near) + rng.normal(scale=1e-3, size=(61, 3)), rng.uniform(-4, 4, (200000, 3))]); F = f(pts); grad = np.stack([(np.abs(f(pts + h * np.eye(3)[x])) - np.abs(f(pts - h * np.eye(3)[x]))) / (2 * h) for x in range(3)], -1); keep = np.abs(F) > 1e-3; best = float(np.linalg.norm(grad[keep], axis=1).max())
    # the ring made by the hop alone: six hops in any order, each broken stretch costs two ends
    tot = 0.
    for o in itertools.permutations(range(6)):
        on = set(); p = 1.
        for x in o[:-1]: on.add(x); seg = sum(1 for a in on if (a + 1) % 6 not in on); p /= seg
        tot += p
    al = 1 / 137.035999; C6 = tot; K_over = C6 / 2 ** 5; c0 = math.sqrt(32 / 3)
    # light's strength ties store and closing: alpha = (4/root 3) u / (4 pi root(32 u K / 3))
    root = (4 / math.sqrt(3)) / (4 * PI * c0 * al); u_over_K = 1 / root ** 2; ratio = lambda x: best * x / (c0 * math.sqrt(u_over_K) * K_over * x ** 6)       # x = hop over the cost of an end
    edge = ratio(.25); same = (best / (c0 * math.sqrt(u_over_K) * K_over)) ** .2
    return {"light's speed over root(u K), three smallest rates in four directions": sp_, "root of 32/3": c0, "an end's top speed over its hop": best, "4 over root 3": 4 / math.sqrt(3), "orders of six hops, summed": C6, "closing strength over hop^6 / cost^5": K_over, "store over closing strength at light's measured strength": u_over_K, "end over light where making an end costs nothing (hop = cost/4)": edge, "table: hop over cost, end over light": [[x, ratio(x)] for x in (.05, .1, .15, .2, .25)], "hop over cost at which the two would be equal": same, "end over light in general": "4 pi alpha times hop over store = %.5f times hop over store" % (4 * PI * al * best / (4 / math.sqrt(3)))}


def counts():
    """Q412: arithmetic of arrivals."""
    Mpc, yr, hb, me, c, al = 3.0856775814913673e22, 365.25 * 86400, 1.054571817e-34, 9.1093837139e-31, 299792458., 1 / 137.035999; lam = hb / (me * c); beat = hb / (me * c * c); d = 5e-28; vol = 8 / (3 * math.sqrt(3)) * d ** 3; out = {"electron's length, m": lam, "electron's beat, s": beat, "space per voxel, m3": vol, "voxels in that length cubed": lam ** 3 / vol}
    for H in (67.4, 73.5): r = 3 * H * 1e3 / Mpc; n = lam ** 3 / vol * r; u = 4 * PI * al * hb * c * math.sqrt(3) / (4 * d); out["at %.1f km/s/Mpc" % H] = {"years between arrivals at one voxel": 1 / r / yr, "arrivals a second in the electron's length cubed": n, "in one beat": n * beat, "share of the voxels in one beat": r * beat, "speed of light if finished arrivals were the only closing, m/s": math.sqrt(32 / 3 * u * hb * r) * d / hb}
    return out


def table():
    """Q413: known particles. Charge, twice the spin, baryons, leptons (particles less antiparticles)."""
    T = [("photon", 0, 2, 0, 0), ("electron", -1, 1, 0, 1), ("muon", -1, 1, 0, 1), ("neutrinos", 0, 1, 0, 1), ("W", 1, 2, 0, 0), ("Z", 0, 2, 0, 0), ("Higgs", 0, 0, 0, 0), ("charged pion", 1, 0, 0, 0), ("neutral pion", 0, 0, 0, 0), ("proton", 1, 1, 1, 0), ("neutron", 0, 1, 1, 0), ("deuterium nucleus", 1, 2, 2, 0), ("helium-3 nucleus", 2, 1, 3, 0), ("helium-4 nucleus", 2, 0, 4, 0)]
    fit = lambda n, s2: n % 2 == s2 % 2
    return {"particles": len(T), "do not fit odd charge = half spin": [t[0] for t in T if not fit(t[1], t[2])], "do not fit odd baryons plus leptons = half spin": [t[0] for t in T if not fit(t[3] + t[4], t[2])], "rows": T}


if __name__ == "__main__":
    a = sys.argv[1:]; r = globals()[a[0]](*[int(x) for x in a[1:]]); json.dump(r, open("_".join(a) + ".json", "w"), indent=1); print("_".join(a), json.dumps(r)[:3000])
