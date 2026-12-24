"""Lines of flow on the real film: which loops lie flat, what sign each closed line carries, and what swap and turn give.
Everything is read off the covering of the film by triangles; nothing is marked by hand. Lengths in the formula's own units.
Usage: ln_film.py loops|lines|wind|ends|wave <net: four or three> <grid> [number of lines]"""
import sys, os, json, math, heapq, itertools, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "film"))
from fm_tests import Film
PI = math.pi; SG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)


class Web:
    """The film's covering as a net of points and edges without end: a point is (number, cell), a cell is three whole numbers."""
    def __init__(s, net, n):
        s.net, s.n = net, n; s.f = f = Film(net, .5, n); s.A = f.A; s.x = f.x; s.N = f.normals(); s.nv = len(f.x); s.after = {}; s.nbr = [[] for _ in range(s.nv)]
        # after[(i, j, d)] = the next edge at point i, counterclockwise as seen from the gaps, after the edge to point j in cell d (as measured from i's cell)
        for t, c in zip(f.T.tolist(), f.S.tolist()):
            for a in range(3): u, v, w = t[a], t[(a + 1) % 3], t[(a + 2) % 3]; k = lambda b: tuple(c[(a + b) % 3][l] - c[a][l] for l in range(3)); s.after[(u, v, k(1))] = (u, w, k(2))
        for e in s.after: s.nbr[e[0]].append((e[1], e[2]))
        s.before = {v: k for k, v in s.after.items()}; assert len(s.before) == len(s.after)
        for i in range(s.nv):                                                    # one closed round of edges at every point
            e0 = (i,) + s.nbr[i][0]; e, m = s.after[e0], 1
            while e != e0: e, m = s.after[e], m + 1
            assert m == len(s.nbr[i])
        s.voxels, s.gaps = nodes(net, f, 1), nodes(net, f, -1); s.necks = {"voxel": necks(s.voxels, f.A), "gap": necks(s.gaps, f.A)}
        s.loops = {k: [s.section(p, e) for p, e, *_ in s.necks[k]] for k in s.necks}

    def pos(s, v): return s.x[v[0]] + np.array(v[1]) @ s.A
    def at_(s, B, u, v): return B.at.get(s.edge(u, v), ())
    def steps(s, v): return [(j, (v[1][0] + d[0], v[1][1] + d[1], v[1][2] + d[2])) for j, d in s.nbr[v[0]]]
    def edge(s, u, v): return (u[0], v[0], (v[1][0] - u[1][0], v[1][1] - u[1][1], v[1][2] - u[1][2]))

    def section(s, p, e):
        """The closed line in which the plane across a neck cuts the film: the edges it crosses, in order, from the near side to the far side."""
        e = e / np.linalg.norm(e); c0 = np.round(np.linalg.solve(s.A.T, p)).astype(int); side = lambda v: float((s.pos(v) - p) @ e) - 1.7e-4; near = []
        for i in range(s.nv):
            for c in itertools.product((-2, -1, 0, 1, 2), repeat=3): v = (i, tuple(int(a) for a in c0 + c)); near.append((np.linalg.norm(s.pos(v) - p), v))
        near.sort()
        for _, v in near:
            up = [w for w in s.steps(v) if side(v) < 0 <= side(w)]
            if up: break
        u, w = v, up[0]; first = (u, w); out = []
        while True:                                                              # walk along the plane from triangle to triangle
            out.append((u, w)); i, j, d = s.after[s.edge(u, w)]; z = (j, tuple(u[1][l] + d[l] for l in range(3)))
            if side(z) >= 0: w = z
            else: u = z
            if (u, w) == first: break
            assert len(out) < 4000
        t = lambda a, b: side(a) / (side(a) - side(b)); q = np.array([s.pos(a) + t(a, b) * (s.pos(b) - s.pos(a)) for a, b in out]); m = q.mean(0); r = np.linalg.norm(q - m, axis=1)
        # direction: a line that runs along e crosses the loop from its right to its left as seen from the gaps, so that (line, loop, outward) is a right-handed set
        n = s.N[out[0][0][0]]; way = float(np.cross(e, q[1] - q[0]) @ n)
        if way < 0: out = out[::-1]; q = q[::-1]
        far = [];
        for a, b in out:
            if not far or far[-1] != b: far.append(b)
        if far[0] == far[-1]: far.pop()
        return dict(p=p, e=e, cross=out, line=q, far=far, radius=(float(r.min()), float(r.max())), off=float(np.linalg.norm(m - p)))

    def flux(s, path, loop, cell=(0, 0, 0)):
        """Net number of times a closed line of points passes through a neck, along its axis."""
        if not hasattr(s, "_fx"): s._fx = {}
        key = id(loop)
        if key not in s._fx: s._fx[key] = {(a, b): 1 for a, b in loop["cross"]} | {(b, a): -1 for a, b in loop["cross"]}
        F = s._fx[key]; m = lambda v: (v[0], (v[1][0] - cell[0], v[1][1] - cell[1], v[1][2] - cell[2])); return sum(F.get((m(path[k - 1]), m(path[k])), 0) for k in range(len(path)))


def nodes(net, f, sign):
    """Middles of voxels (sign 1) or gaps (sign -1) in one repeat."""
    if net == "four": a = [np.zeros(3), np.full(3, PI / 2)]; return a if sign > 0 else [v + PI for v in a]
    q = np.array([[1, 1, 1], [3, 7, 5], [5, 3, 7], [7, 5, 3]]) * PI / 4; g = lambda x: math.sin(x[0]) * math.cos(x[1]) + math.sin(x[1]) * math.cos(x[2]) + math.sin(x[2]) * math.cos(x[0])
    q = q if abs(g(q[1]) - 1.5) < 1e-9 else np.array([[1, 1, 1], [3, 5, 7], [7, 3, 5], [5, 7, 3]]) * PI / 4; assert all(abs(g(v) - 1.5) < 1e-9 for v in q); return [v for v in q] if sign > 0 else [-v for v in q]


def necks(nd, A):
    """One neck of each kind: its middle, its axis, and the two middles it joins, as (number, cell)."""
    off = list(itertools.product((-2, -1, 0, 1, 2), repeat=3)); D = [(np.linalg.norm(nd[j] + np.array(c) @ A - nd[i]), i, j, c) for i in range(len(nd)) for j in range(len(nd)) for c in off if (i, (0, 0, 0)) != (j, c)]; d = min(D)[0]; out = []
    for r, i, j, c in D:
        if r < d * 1.001 and (i < j or (i == j and c > (0, 0, 0))): e = nd[j] + np.array(c) @ A - nd[i]; out.append((nd[i] + e / 2, e, (i, (0, 0, 0)), (j, c)))
    return out


def linked(P, Q):
    """How often two closed lines of straight pieces are linked, by the sum of solid angles of all pairs of pieces."""
    a, b = P, np.roll(P, -1, 0); c, d = Q, np.roll(Q, -1, 0); tot = 0.
    for i in range(0, len(a), 200):
        r13, r14, r23, r24 = c[None] - a[i:i + 200, None], d[None] - a[i:i + 200, None], c[None] - b[i:i + 200, None], d[None] - b[i:i + 200, None]
        n = [np.cross(r13, r14), np.cross(r14, r24), np.cross(r24, r23), np.cross(r23, r13)]; n = [x / np.maximum(np.linalg.norm(x, axis=2), 1e-300)[..., None] for x in n]
        ang = sum(np.arcsin(np.clip(np.einsum("ijk,ijk->ij", n[k], n[(k + 1) % 4]), -1, 1)) for k in range(4)); r12, r34 = (b - a)[i:i + 200, None], (d - c)[None]; tot += (ang * np.sign(np.einsum("ijk,ijk->ij", np.cross(np.broadcast_to(r34, r13.shape), np.broadcast_to(r12, r13.shape)), r13))).sum()
    return tot / (4 * PI)


def twists(P, N, h=.05):
    """Full twists of the strip that a closed line makes on the film: the line against its copy pushed off the film."""
    a, b = linked(P, P + h * N), linked(P, P - h * N); assert abs(a - round(a)) < 1e-6 and abs(a - b) < 1e-6, (a, b); return int(round(a))


def shift(path, c): return [(i, (d[0] + c[0], d[1] + c[1], d[2] + c[2])) for i, d in path]


def route(s, a, b, weight, bar=None, most=1e9):
    """A shortest way along edges from point a to point b, with given lengths of edges; bar(u, v) forbids a step."""
    dist, prev, heap = {a: 0.}, {}, [(0., a)]
    while heap:
        d, u = heapq.heappop(heap)
        if u == b: break
        if d > dist[u]: continue
        for v in s.steps(u):
            if bar and bar(u, v): continue
            z = d + weight(u, v)
            if z < dist.get(v, most): dist[v] = z; prev[v] = u; heapq.heappush(heap, (z, v))
    out = [b]
    while out[-1] != a: out.append(prev[out[-1]])
    return out[::-1]


def loops(net, n):
    """Q402: twists of the neck loops, and the crossings of voxel loops with gap loops."""
    s = Web(net, n); out = dict(net=net, grid=n, points=s.nv); far = 2 if net == "four" else 4; rng = list(itertools.product(range(-far, far + 1), repeat=3))
    for k in ("voxel", "gap"):
        out[k + " necks"] = [dict(points=len(l["line"]), radius=l["radius"], off=l["off"]) for l in s.loops[k]]; tw = []
        for l in s.loops[k]:
            q = np.array([s.pos(v) for v in l["far"]]); N = np.array([s.N[v[0]] for v in l["far"]]); tw.append(twists(q, N))
        out[k + " loop twists"] = tw
    V, G = s.loops["voxel"], s.loops["gap"]; M = {}; back = {}; same = 0
    for a, l in enumerate(V):
        for b, m in enumerate(G):
            for c in rng: x = s.flux(l["far"], m, c); y = s.flux(shift(m["far"], c), l); M[(a, b, c)] = x; back[(a, b, c)] = y
        for b, m in enumerate(V): same += sum(abs(s.flux(l["far"], m, c)) for c in rng)
    for l in G: same += sum(abs(s.flux(l["far"], m, c)) for m in G for c in rng)
    hit = {b: sorted((a, tuple(-x for x in c)) for (a, bb, c), v in M.items() if bb == b and v) for b in range(len(G))}
    out["crossings, voxel loop through gap neck: values seen"] = sorted(set(M.values())); out["the same read the other way is the opposite"] = all(M[k] == -back[k] for k in M); out["net crossings between loops of one kind"] = same
    out["gap neck: contacts whose loop crosses it, and their distance"] = {str(b): [[a, list(c), round(float(np.linalg.norm(s.necks["voxel"][a][0] + np.array(c) @ s.A - s.necks["gap"][b][0])), 4)] for a, c in hit[b]] for b in hit}
    # the ring as a closed walk of voxels: the contacts that cross must form one closed ring
    ok = []
    for b in hit:
        deg = {}
        for a, c in hit[b]:
            i, j = s.necks["voxel"][a][2], s.necks["voxel"][a][3]
            for v in (i, j): k = (v[0], tuple(np.add(v[1], c).tolist())); deg[k] = deg.get(k, 0) + 1
        ok.append(dict(contacts=len(hit[b]), voxels=len(deg), closed=all(x == 2 for x in deg.values())))
    out["the contacts that cross form one closed ring"] = ok; return out


# ---- closed lines drawn at random ----
from scipy.optimize import milp, LinearConstraint, Bounds


class Books:
    """Keeps count of lines through every neck, and builds a given closed line out of neck loops one at a time."""
    def __init__(s, w):
        s.w = w; s.at = {}; V, G = w.loops["voxel"], w.loops["gap"]
        for kind in ("voxel", "gap"):
            for a, l in enumerate(w.loops[kind]):
                for u, v in l["cross"]:
                    d = tuple(np.subtract(v[1], u[1]).tolist()); s.at.setdefault((u[0], v[0], d), []).append((kind, a, u[1], 1)); s.at.setdefault((v[0], u[0], tuple(-x for x in d)), []).append((kind, a, v[1], -1))
        s.through = {("voxel", a): s.count(l["far"]) for a, l in enumerate(V)} | {("gap", b): s.count(l["far"]) for b, l in enumerate(G)}
    def count(s, path):
        """Net lines through each neck for a closed way of points."""
        out = {}
        for k in range(len(path)):
            u, v = path[k - 1], path[k]
            for kind, a, c, g in s.at.get((u[0], v[0], tuple(np.subtract(v[1], u[1]).tolist())), ()): key = (kind, a, tuple(np.subtract(u[1], c).tolist())); out[key] = out.get(key, 0) + g
        return {k: v for k, v in out.items() if v}
    def of(s, kind, a, c): return {(k, b, tuple(np.add(d, c).tolist())): v for (k, b, d), v in s.through[(kind, a)].items()}
    def build(s, want, kind):
        """Whole numbers of loops of one kind that together put the wanted lines through the necks of the other kind."""
        other = "gap" if kind == "voxel" else "voxel"; need = {k: v for k, v in want.items() if k[0] == other}
        if not need: return []
        mid = np.array([s.w.necks[other][a][0] + np.array(c) @ s.w.A for _, a, c in need]); m = mid.mean(0); R = np.linalg.norm(mid - m, axis=1).max() + 3.2; c0 = np.round(np.linalg.solve(s.w.A.T, m)).astype(int); span = range(-5, 6); cols = []
        for c in itertools.product(span, repeat=3):
            c = tuple((c0 + c).tolist())
            for a, nk in enumerate(s.w.necks[kind]):
                if np.linalg.norm(nk[0] + np.array(c) @ s.w.A - m) < R: cols.append((a, c))
        rows = {}; I, J, X = [], [], []
        for j, (a, c) in enumerate(cols):
            for k, v in s.of(kind, a, c).items(): I.append(rows.setdefault(k, len(rows))); J.append(j); X.append(v)
        for k in need: assert k in rows
        import scipy.sparse as sp
        B = sp.csc_matrix((X, (I, J)), (len(rows), len(cols))); b = np.zeros(len(rows)); [b.__setitem__(rows[k], v) for k, v in need.items()]; n = len(cols); r = milp(np.ones(2 * n), constraints=LinearConstraint(sp.hstack([B, -B]), b, b), integrality=np.ones(2 * n), bounds=Bounds(0, 9)); assert r.success, r.message
        z = np.round(r.x[:n] - r.x[n:]).astype(int); return [(kind, a, c, int(np.sign(z[j]))) for j, (a, c) in enumerate(cols) for _ in range(abs(z[j]))]
    def sign(s, want, rng, orders=3):
        """The sign that builds up under the sign rule, loop by loop, in several orders. Also returns the number of loops."""
        L = s.build(want, "voxel") + s.build(want, "gap"); seen = []
        for _ in range(orders):
            now, g = {}, 1; o = rng.permutation(len(L))
            for k in o:
                kind, a, c, way = L[k]; g *= (-1) ** abs(now.get((kind, a, c), 0))            # lines already through the neck round which this loop is laid
                for q, v in s.of(kind, a, c).items(): now[q] = now.get(q, 0) + way * v
            assert {k: v for k, v in now.items() if v} == want; seen.append(g)
        assert len(set(seen)) == 1, "the sign depends on the order"; return seen[0], len(L)


def drawn(s, rng, stops, reach):
    """A closed line drawn at random along edges, through some random places."""
    pts = []
    while len(pts) < stops:
        v = (int(rng.integers(s.nv)), tuple(int(x) for x in rng.integers(-2, 3, 3)))
        if np.linalg.norm(s.pos(v) - PI / 4) < reach and v not in pts: pts.append(v)
    memo = {}; w = lambda u, v: memo.setdefault((min(u, v), max(u, v)), float(np.exp(1.2 * rng.normal()))); path = []
    for k in range(stops): memo.clear(); path += route(s, pts[k], pts[(k + 1) % stops], w)[:-1]
    return path


def trim(path):
    """Takes out steps that go straight back on themselves."""
    p = list(path); k = 0
    while len(p) > 2 and k < len(p):
        if p[k - 1] == p[(k + 1) % len(p)]:
            i, j = sorted((k, (k + 1) % len(p)), reverse=True); del p[i]; del p[j]; k = max(0, k - 3)
        else: k += 1
    return p


def simple(path):
    """The longest closed line without a repeated point that is met on the way."""
    best, at, st = [], {}, []
    for v in path + path:
        if v in at: c = st[at[v]:]; best = c if len(c) > len(best) else best; [at.pop(x) for x in c]; del st[-len(c):]
        at[v] = len(st); st.append(v)
    return best


def lines(net, n, many=150, part=0):
    """Q403: the sign built loop by loop against the twists of the strip, for lines drawn at random. Parts are independent draws."""
    s = Web(net, n); B = Books(s); rng = np.random.default_rng((403, part)); rows = []
    while len(rows) < many:
        p = trim(drawn(s, rng, int(rng.integers(4, 15)), float(rng.uniform(2.2, 4.2))))
        if len(p) < 3: continue
        want = B.count(p); P = np.array([s.pos(v) for v in p]); N = np.array([s.N[v[0]] for v in p]); t = twists(P, N); g, m = B.sign(want, rng) if want else (1, 0); rows.append((t, g, m, len(p)))
    t, g, m, l = map(np.array, zip(*rows)); return dict(net=net, grid=n, part=part, lines=many, odd=int((t % 2 != 0).sum()), agree=int((g == np.where(t % 2 == 0, 1, -1)).sum()), **{"twists seen": [int(t.min()), int(t.max())], "how many lines have each number of twists": {str(k): int((t == k).sum()) for k in sorted(set(t.tolist()))}, "loops laid, least and most": [int(m.min()), int(m.max())], "edges per line, least and most": [int(l.min()), int(l.max())], "lines that need at least one loop": int((m > 0).sum())})


def wind(net, n):
    """Q404: a line that goes p times round a neck and q times round the ring."""
    s = Web(net, n); B = Books(s); rng = np.random.default_rng(404); out = []
    for a, l in enumerate(s.loops["voxel"]):
        for (k, b, c), v in B.through[("voxel", a)].items():
            al, be = l["far"], shift(s.loops["gap"][b]["far"], c); both = set(al) & set(be); assert both; u = sorted(both)[0]; al = al[al.index(u):] + al[:al.index(u)]; be = be[be.index(u):] + be[:be.index(u)]
            for p_, q_ in ((1, 1), (2, 3), (3, 2), (1, 2), (2, 1), (3, 3)):
                w = al * p_ + be * q_; P = np.array([s.pos(x) for x in w]); N = np.array([s.N[x[0]] for x in w]); t = twists(P, N); g, _ = B.sign(B.count(w), rng); out.append(((p_, q_), abs(t), g, t * v))
    kinds = sorted(set((o[0], o[1], o[2]) for o in out)); return dict(net=net, grid=n, handles=len(out) // 6, **{"times round (neck, ring), full twists, sign: all handles alike": [[list(k[0]), k[1], k[2]] for k in kinds]})


def carried(s, path):
    """Carries a frame once round a closed line of points: one axis along the line, one outward. Returns the sign with which a two-part spin fixed in the frame comes back (its turn is followed step by step), and the same read from the film code's own spins."""
    n = len(path); X = np.array([s.pos(v) for v in path]); N = np.array([s.N[v[0]] for v in path]); ed = np.roll(X, -1, 0) - X; flat = lambda v, m: (lambda u: u / np.linalg.norm(u))(v - (v @ m) * m); lift = np.eye(2, dtype=complex); turn = 0.; ph = 1.
    chi = s.f.f.chi if hasattr(s.f, "f") else None
    for k in range(n):
        j = (k + 1) % n; a, b = flat(ed[k], N[k]), flat(ed[k], N[j]); F, G = np.array([a, np.cross(N[k], a), N[k]]).T, np.array([b, np.cross(N[j], b), N[j]]).T; R = G @ F.T
        w = math.acos(max(-1, min(1, (np.trace(R) - 1) / 2))); ax = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]]); l = np.linalg.norm(ax); assert w < 2.5; ax = ax / l if l > 1e-14 else np.array([0, 0, 1.]); lift = (math.cos(w / 2) * np.eye(2) - 1j * math.sin(w / 2) * np.tensordot(ax, SG, 1)) @ lift
        c = flat(ed[j], N[j]); d = math.atan2(np.cross(b, c) @ N[j], b @ c); lift = (math.cos(d / 2) * np.eye(2) - 1j * math.sin(d / 2) * np.tensordot(N[j], SG, 1)) @ lift
        # turning of the line within the film, with the outward direction carried straight from point to point
        ax = np.cross(N[k], N[j]); q = np.linalg.norm(ax); g = math.atan2(q, N[k] @ N[j]); ax = ax / q if q > 1e-14 else np.array([1., 0, 0]); a1 = a * math.cos(g) + np.cross(ax, a) * math.sin(g) + ax * (ax @ a) * (1 - math.cos(g)); turn += math.atan2(np.cross(a1, b) @ N[j], a1 @ b) + d
        o = chi[path[j][0]].conj() @ chi[path[k][0]]; ph *= o / abs(o)
    sgn = lift[0, 0].real; assert abs(abs(sgn) - 1) < 1e-9 and np.allclose(lift, sgn * np.eye(2), atol=1e-8); film = ph * np.exp(1j * turn / 2); film2 = ph * np.exp(-1j * turn / 2); film = film if abs(film.imag) < abs(film2.imag) else film2; return int(round(sgn)), film


def wave(net, n, many=150, part=0):
    """Q406: the two-part wave carried round closed lines that do not cross themselves, against the sign rule's sign and the twists."""
    s = Web(net, n); B = Books(s); rng = np.random.default_rng((406, part)); rows = []
    while len(rows) < many:
        p = simple(trim(drawn(s, rng, int(rng.integers(3, 12)), float(rng.uniform(2.2, 4.2)))))
        if len(p) < 6: continue
        assert len(set(p)) == len(p); t = twists(np.array([s.pos(v) for v in p]), np.array([s.N[v[0]] for v in p])); g = B.sign(B.count(p), rng)[0] if B.count(p) else 1; a, b = carried(s, p); rows.append((t, g, a, b.real, abs(b.imag), len(p)))
    t, g, a, b, im, l = map(np.array, zip(*rows)); return dict(net=net, grid=n, part=part, lines=many, odd=int((t % 2 != 0).sum()), **{"wave's sign is the opposite of the rule's": int((a == -g).sum()), "rule's sign is that of the twists": int((g == np.where(t % 2 == 0, 1, -1)).sum()), "the film code's own spins give the same sign": int((np.round(b) == a).sum()), "largest part of theirs out of line": float(im.max()), "how many lines have each number of twists": {str(k): int((t == k).sum()) for k in sorted(set(t.tolist()))}, "edges per line, least and most": [int(l.min()), int(l.max())]})


# ---- ends of lines: hops, swap and turn ----
class Laid:
    """An end carried along points of the film under the sign rule. Its line's strip runs along the left side of the way. Kept: the edges on which flow is laid, the edges that the strip's left side crosses (each counts minus for every line on it), and the sign from crossing its own earlier part."""
    def __init__(s): s.p, s.d, s.g = {}, {}, 1
    def cross(s, u, v): k = und(u, v); s.g *= (-1) ** abs(s.p.get(k, 0)); s.d[k] = s.d.get(k, 0) ^ 1
    def lay(s, u, v): k = und(u, v); w = 1 if k == (u, v) else -1; s.p[k] = s.p.get(k, 0) + w


def und(u, v): return (u, v) if u < v else (v, u)


def spokes(s, v):
    """The points round v, counterclockwise."""
    if not hasattr(s, "_sp"): s._sp = {}
    if v[0] not in s._sp:
        e = (v[0],) + s.nbr[v[0]][0]; o = [e]
        while s.after[o[-1]] != e: o.append(s.after[o[-1]])
        s._sp[v[0]] = [(x[1], x[2]) for x in o]
    return [(j, (v[1][0] + d[0], v[1][1] + d[1], v[1][2] + d[2])) for j, d in s._sp[v[0]]]


def carry(s, path, first=None, last=None, closed=False):
    """Carries an end along the points of path. first and last: the resting direction at either end, given as the number of the spoke just before it. For a closed loop no end is left and the strip closes on itself."""
    L = Laid(); n = len(path)
    if not closed and first is not None:
        o = spokes(s, path[0]); k = o.index(path[1])
        while k != first: k = (k + 1) % len(o); L.cross(path[0], o[k])
    for k in range(n if closed else n - 1):
        u, v = path[k], path[(k + 1) % n]; L.lay(u, v)
        if closed or k < n - 2:
            w = path[(k + 2) % n]; o = spokes(s, v); i = (o.index(w) + 1) % len(o)
            while o[i] != u: L.cross(v, o[i]); i = (i + 1) % len(o)
    if not closed and last is not None:
        o = spokes(s, path[-1]); i = (last + 1) % len(o)
        while o[i] != path[-2]: L.cross(path[-1], o[i]); i = (i + 1) % len(o)
    return L


def meet(a, b): return sum(v for k, v in b.p.items() if a.d.get(k, 0)) % 2


def cells(x, m): return tuple(int(v) % m for v in x)


def fold(L, m):
    """The same on a closed block of m by m by m repeats."""
    out = Laid(); out.g = L.g
    for src, dst in ((L.p, out.p), (L.d, out.d)):
        for (u, v), x in src.items(): d = tuple(np.subtract(v[1], u[1]).tolist()); c = cells(u[1], m); k = (u[0], v[0], d, c); dst[k] = dst.get(k, 0) + x
    return out


def ends(net, n, m=3, draw=0):
    """Q405: swap at every voxel through every three ports, and one full turn at every neck, read off the film. m: repeats each way in the closed block."""
    s = Web(net, n); rng = np.random.default_rng((405, draw)); w = lambda memo: (lambda u, v: memo.setdefault(und(u, v), float(np.exp(.8 * rng.normal())))); V = s.necks["voxel"]; B = Books(s)
    # the wall to which each point belongs, for voxels and for gaps: the film cut at the necks of that kind
    owner = {}
    for kind, nd in (("voxel", s.voxels), ("gap", s.gaps)):
        own = {}; st = []
        for i, x in enumerate(nd):
            best = min(((np.linalg.norm(s.pos((j, c)) - x), (j, c)) for j in range(s.nv) for c in itertools.product((-1, 0, 1), repeat=3) for c in [tuple(np.add(c, np.round(np.linalg.solve(s.A.T, x)).astype(int)).tolist())]), key=lambda q: q[0])[1]; own[best[0]] = (i, tuple(-t for t in best[1])); st.append(best)
        while st:
            u = st.pop()
            for v in s.steps(u):
                d = tuple(np.subtract(v[1], u[1]).tolist())
                if any(k == kind for k, *_ in s.at_(B, u, v)): continue
                if v[0] not in own: a, c = own[u[0]]; own[v[0]] = (a, tuple(np.subtract(c, d).tolist())); st.append(v)
        assert len(own) == s.nv; owner[kind] = own
    # own[j] = (which voxel, cell of that voxel when point j is in cell 0)
    seat = []
    for i in range(len(s.voxels)): c = [j for j in range(s.nv) if owner["voxel"][j][0] == i]; far = [j for j in c if not any(B.at.get((j, a, d)) for a, d in s.nbr[j])]; j = far[int(rng.integers(len(far)))]; seat.append((j, tuple(-t for t in owner["voxel"][j][1]), int(rng.integers(len(s.nbr[j])))))
    hops = []
    for a, (p, e, (i, ci), (j, cj)) in enumerate(V):
        A, Z = (seat[i][0], tuple(np.add(seat[i][1], ci).tolist())), (seat[j][0], tuple(np.add(seat[j][1], cj).tolist())); bar = lambda u, v: any(k == "voxel" and (b, tuple(np.subtract(u[1], c).tolist())) != (a, (0, 0, 0)) for k, b, c, g in B.at.get(s.edge(u, v), ())); q = trim_open(route(s, A, Z, w({}), bar)); hops.append((a, i, ci, j, cj, carry(s, q, seat[i][2], seat[j][2]), len(q)))
    # all pairs on a closed block
    blk = []; name = []
    def put(L, c, tag):
        M = Laid(); M.p = {(k[0], k[1], k[2], cells(np.add(k[3], c), m)): v for k, v in L.p.items()}; M.d = {(k[0], k[1], k[2], cells(np.add(k[3], c), m)): v for k, v in L.d.items()}; blk.append(M); name.append(tag)
    allc = list(itertools.product(range(m), repeat=3))
    for a, i, ci, j, cj, L, _ in hops:
        F = fold(L, m)
        for c in allc: put(F, c, ("hop", a, c, (i, cells(np.add(ci, c), m)), (j, cells(np.add(cj, c), m))))
    for kind in ("voxel", "gap"):
        for a, l in enumerate(s.loops[kind]):
            F = fold(carry(s, l["far"], closed=True), m)
            for c in allc: put(F, c, (kind, a, c))
    import scipy.sparse as sp
    idx = {}; P, D = [[], [], []], [[], [], []]
    for r, M in enumerate(blk):
        for k, v in M.p.items():
            if v % 2: P[0].append(r); P[1].append(idx.setdefault(k, len(idx))); P[2].append(1)
        for k, v in M.d.items():
            if v % 2: D[0].append(r); D[1].append(idx.setdefault(k, len(idx))); D[2].append(1)
    P, D = (sp.csr_matrix((x[2], (x[0], x[1])), (len(blk), len(idx))) for x in (P, D)); C = np.asarray((D @ P.T).todense()) % 2; C = (C + C.T) % 2; h = [k for k, t in enumerate(name) if t[0] == "hop"]; lo = [k for k in range(len(name)) if k not in set(h)]
    share = np.array([[len({name[a][3], name[a][4]} & {name[b][3], name[b][4]}) if a != b else 0 for b in h] for a in h]); T = C[np.ix_(h, h)].copy(); np.fill_diagonal(T, 0); out = dict(net=net, grid=n, draw=draw, block=m, hops=len(h), loops=len(lo))
    out["pairs of hops: sharing a voxel, and of these those that count opposite by order"] = [int((share == 1).sum() // 2), int(((share == 1) & (T == 1)).sum() // 2)]; out["pairs of hops: sharing none, and of these those that count opposite"] = [int((share == 0).sum() - len(h)) // 2, int(((share == 0) & (T == 1)).sum() // 2)]; out["pairs of a loop and a hop that count opposite"] = int(C[np.ix_(lo, h)].sum()); out["pairs of loops that count opposite"] = int(C[np.ix_(lo, lo)].sum()); out["most voxels shared by two hops"] = int(share.max())
    sw = []; vox = sorted({name[k][3] for k in h} | {name[k][4] for k in h})
    for v in vox:
        at = [r for r, k in enumerate(h) if v in (name[k][3], name[k][4])]
        for x, y, z in itertools.combinations(at, 3): sw.append((-1) ** int(T[x, y] + T[y, z] + T[x, z]))
    out["swaps tried"] = len(sw); out["swaps that count minus"] = int(sum(x == -1 for x in sw))
    # turn: a way through a neck, the same way with one full turn round the neck, and the loop at rest
    tn = {}
    for kind in ("voxel", "gap"):
        for a, l in enumerate(s.loops[kind]):
            for _ in range(20):
                u0, v0 = l["cross"][int(rng.integers(len(l["cross"])))]; bar = lambda u, v: any(k == kind for k, *_ in B.at.get(s.edge(u, v), ())); go = lambda z: wander(s, z, bar, rng); q = trim_open(go(u0)[::-1] + go(v0)); r = [k for k in range(1, len(q)) if any(k_ == kind for k_, *_ in B.at.get(s.edge(q[k - 1], q[k]), ()))]
                if len(r) != 1 or q[r[0]] not in l["far"] or len(set(q)) < len(q) or len(set(q) & set(l["far"])) != 1: continue      # the way must cross the loop cleanly, at one point, so that the turned way does not cross itself
                j = l["far"].index(q[r[0]]); lp = l["far"][j:] + l["far"][:j]
                for way in (1, -1):
                    lw = lp if way > 0 else [lp[0]] + lp[1:][::-1]; tw = q[:r[0]] + lw + q[r[0]:]; f0, f1 = 0, 0; O, Tt, W = carry(s, q, f0, f1), carry(s, tw, f0, f1), carry(s, lw, closed=True); pp = dict(O.p); [pp.__setitem__(k, pp.get(k, 0) + v) for k, v in W.p.items()]; assert {k: v for k, v in pp.items() if v} == {k: v for k, v in Tt.p.items() if v}; dd = {k for k in set(O.d) | set(W.d) | set(Tt.d) if (O.d.get(k, 0) + W.d.get(k, 0) + Tt.d.get(k, 0)) % 2}
                    star = trivial(s, dd, {q[0], q[-1]}); tn.setdefault(kind, []).append((Tt.g * O.g * W.g * (-1) ** meet(O, W), star, a))
    out["full turns tried, voxel necks and gap necks"] = [len(tn[k]) for k in ("voxel", "gap")]; out["necks of each kind tried, of all"] = [[len({x[2] for x in tn[k]}), len(s.loops[k])] for k in ("voxel", "gap")]; out["full turns that count minus"] = [sum(x[0] == -1 for x in tn[k]) for k in ("voxel", "gap")]; out["the strips differ only by circles round points with no end"] = all(x[1] for k in tn for x in tn[k]); out["points per hop"] = [hp[6] for hp in hops]; return out


def trim_open(p):
    p = list(p); k = 1
    while k < len(p) - 1:
        if p[k - 1] == p[k + 1]: del p[k:k + 2]; k = max(1, k - 1)
        else: k += 1
    return p


def wander(s, z, bar, rng):
    """A short way from z at random that stays on its own side of the necks."""
    q = [z]
    for _ in range(int(rng.integers(4, 12))):
        o = [v for v in s.steps(q[-1]) if not bar(q[-1], v) and v not in q]
        if not o: break
        q.append(o[int(rng.integers(len(o)))])
    return q


def trivial(s, dd, ends_):
    """Whether a set of crossed edges is a sum of full circles round points where no line ends: then it counts nothing."""
    if not dd: return True
    G = {}
    # colour the points so that an edge is crossed exactly when its two points differ; the coloured set must be finite and hold no end
    big = list({x for k in dd for x in k}); col = {}; P = np.array([s.pos(v) for v in big]); c, R = P.mean(0), np.linalg.norm(P - P.mean(0), axis=1).max() + 2.
    seed = max(big, key=lambda v: np.linalg.norm(s.pos(v) - c)); col[seed] = 0; st = [seed]
    while st:
        u = st.pop()
        for v in s.steps(u):
            if np.linalg.norm(s.pos(v) - c) > R: k = col[u] ^ (und(u, v) in dd); G.setdefault("rim", set()).add(k); continue
            k = col[u] ^ (und(u, v) in dd)
            if v in col:
                if col[v] != k: return False
            else: col[v] = k; st.append(v)
    rim = G.get("rim", {0})
    if len(rim) > 1: return False
    base = rim.pop(); return all(col.get(e, base) == base for e in ends_)

if __name__ == "__main__":
    a = sys.argv[1:]; r = globals()[a[0]](a[1], *[int(x) for x in a[2:]]); json.dump(r, open("_".join(a) + ".json", "w"), indent=1); print("_".join(a), json.dumps(r)[:1500])
