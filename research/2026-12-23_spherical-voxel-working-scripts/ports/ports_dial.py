"""Fixed line Q20 and the reported items: the fourth contact as a dial, and where it runs in our net.
Usage: ports_dial.py <folder holding cp_bloch.py> <path of hands_tests.py> <out json> <ports_shut json> dial | curve | where
Levels of fixed matrices and counts on fixed nets. Nothing is stepped in time."""
import os, sys
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ports_defs.py")).read(), "ports_defs", "exec"), globals())
OUT, SH, PART = sys.argv[3:6]; res = {}; dia = nets["diamond"]; srs = nets["srs"]; sh = json.load(open(SH)); D = [tuple(t) for t in sh["contacts"]]
ex = [e for e in sh["examples"] if e["half_block"] == 4]
def block(e):
    """the net of diamond on the block of eight spheres, and which contact each sphere loses (as a set of contact numbers)"""
    st = np.array(e["steps"], float); A = st @ dia.A; (a, b, c), (_, d, e_), (_, _, f) = e["steps"]
    cs = [(x, y, z) for x in range(a) for y in range(d) for z in range(f)]; B = [dia.B[s] + np.array(r) @ dia.A for s in (0, 1) for r in cs]; net = Net(A, B); lost = set()
    for i, r in enumerate(cs):
        w = dia.B[1] + np.array(D[e["removed"][i]]) @ dia.A - dia.B[0]
        lost |= {net.edge_of(i, (0, 0, 0), bb, T)[0] for (bb, T, v) in net.nb[i] if np.allclose(v, w, atol=1e-9)}
    assert len(lost) == 4 and net.n == 8; return net, lost
def twisted(net, lost, x, phi=2 * np.pi / 3):
    amp = np.array([1.0 - x if net.edge_of(s, (0, 0, 0), b, T)[0] in lost else 1.0 for s in range(net.n) for (b, T, v) in net.nb[s]]); rows, cols, am, tv = [], [], [], []
    for a, b, T, v, w in zip(net.hS, net.hB, net.hT, net.hV, amp):
        U = w * spin(v, phi)
        for i in range(2):
            for j in range(2): rows.append(2 * a + i); cols.append(2 * b + j); am.append(U[i, j]); tv.append(T)
    rows, cols, am, tv = map(np.array, (rows, cols, am, tv))
    def M(k): m = np.zeros((2 * net.n,) * 2, complex); np.add.at(m, (rows, cols), am * np.exp(1j * (tv @ k))); return m
    return M
def signed(net, lost, x):
    """the same with hop signs, half a turn in every six-ring, on the block doubled each way"""
    S2, of = doubled(net); R6 = find_rings(net, 6); s = solve2(ring_rows(net, S2, of, R6), np.ones(8 * len(R6), np.uint8)); L2 = set()
    for e in lost:
        a, b, T = net.edges[e]
        for r in of: p, q = wrap(net, of, a, r), wrap(net, of, b, tuple(u + v for u, v in zip(r, T))); L2.add(S2.edge_of(p[0], p[1], q[0], q[1])[0])
    ed = [S2.edge_of(a, (0, 0, 0), b, T)[0] for a in range(S2.n) for (b, T, v) in S2.nb[a]]; return plain_fn(S2, np.array([(-1.0) ** s[e] * ((1 - x) if e in L2 else 1.0) for e in ed])), S2, len(R6)
def least(M, G, nu, tops=12, grid=GRID):
    K = grid @ G; W = np.array([lev(M, k) for k in K]); g = W[:, nu] - W[:, nu - 1]; best = (9.0, None)
    for i in np.argsort(g)[:tops]:
        x, f = nm(lambda k: float(np.diff(lev(M, k)[nu - 1:nu + 1])[0]), K[i]); best = min(best, (float(f), tuple(map(float, x))), key=lambda t: t[0])
    return best[0], best[1], float(W[:, nu - 1].max() - W[:, nu].min())
if PART == "dial":
    rows = []
    for q, e in enumerate(ex):
        net, lost = block(e)
        for x in (0.0, 0.01, 0.02, 0.04):
            g, k, ov = least(twisted(net, lost, x), net.G, 4); rows.append(dict(choice=q, x=x, least_gap=g, gap_over_x=(g / x if x else None), top_of_filled_less_bottom_of_empty=ov, at=k)); log(rows[-1])
    net, lost = block(ex[0]); Ms, S2, nr = signed(net, lost, 0.02); g, k, ov = least(Ms, S2.G, 16, tops=4, grid=GRID0[::4]); res["with hop signs, x = 0.02"] = dict(six_ring_kinds=nr, least_gap=g, overlap=ov); log(res["with hop signs, x = 0.02"])
    r = [x["gap_over_x"] for x in rows if x["x"] > 0]; res["Q20"] = dict(rows=rows, holds=bool(min(r) > 1e-3 and max(r) / min(r) < 1.05))
elif PART == "curve":
    net, lost = block(ex[0]); rows = []
    for x in (0.08, 0.15, 0.25, 0.35, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 1.0):
        g, k, ov = least(twisted(net, lost, x), net.G, 4, tops=6); rows.append(dict(x=x, least_gap=g, whole_gap=-ov)); log(rows[-1])
    res["curve"] = rows
else:
    # where the fourth contact runs in our net: every sphere of our net joined to one of the two spheres on its own axis across a cell
    R10 = find_rings(srs, 10); cells = cells_srs(srs, R10); step = {p[0][0]: tuple(b - a for a, b in zip(p[0][1], p[1][1])) for p in cells.values()}
    def adj3(v): return [(b, tuple(x + y for x, y in zip(v[1], T))) for (b, T, _) in srs.nb[v[0]]]
    def fourth(sig):
        def a4(v):
            up = (sig[v[0]] + sum(v[1])) % 2 == 0; s = 1 if up else -1; return adj3(v) + [(v[0], tuple(x + s * y for x, y in zip(v[1], step[v[0]])))]
        return a4
    def shells(adj, s0, depth):
        seen = {s0}; fr = [s0]; sz = []
        for _ in range(depth):
            nx = []
            for v in fr:
                for w in adj(v):
                    if w not in seen: seen.add(w); nx.append(w)
            sz.append(len(nx)); fr = nx
        return sz
    def nring(adj, s0, L):
        cnt = 0
        def go(p):
            nonlocal cnt
            for w in adj(p[-1]):
                if w == s0 and len(p) == L: cnt += 1
                if len(p) < L and w not in p: go(p + [w])
        go([s0]); return cnt // 2
    dn = lambda v: [(b, tuple(x + y for x, y in zip(v[1], T))) for (b, T, _) in dia.nb[v[0]]]; o = (0, 0, 0); want = (shells(dn, (0, o), 8), nring(dn, (0, o), 4), nring(dn, (0, o), 6)); rows = {}
    for sig in itertools.product((0, 1), repeat=4):
        a4 = fourth(sig); r = sorted({str((shells(a4, (s, R), 8), nring(a4, (s, R), 4), nring(a4, (s, R), 6))) for s in range(4) for R in (o, (1, 0, 0))}); rows["".join(map(str, sig))] = dict(kinds=r, diamond=bool(r == [str(want)]))
    ax = {int(s): (np.array(t) @ srs.A).tolist() for s, t in step.items()}
    flat = {int(s): float(max(abs(np.dot(v, np.array(ax[s])) / np.linalg.norm(ax[s])) for (_, _, v) in srs.nb[s])) for s in ax}
    res["where"] = dict(diamond=str(want), choices=rows, how_many_give_diamond=sum(r["diamond"] for r in rows.values()), step_length=float(np.linalg.norm(ax[0])), contacts_along_the_axis=flat); log(res["where"]["how_many_give_diamond"], {k: v["diamond"] for k, v in rows.items()}, "step", res["where"]["step_length"], flat, list(rows.values())[1])
json.dump(res, open(OUT, "w"), indent=1); log("written")
