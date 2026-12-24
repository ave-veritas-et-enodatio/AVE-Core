"""Defects in a four-port net: tests of the seven lines. Lengths in contact lengths.
Usage: defect_tests.py slips | force | far | breach | cost | nets | strain | whirl"""
import sys, json, itertools, numpy as np
from store_net import E4, SG, G, crowded
ALPHA = 7.2973525643e-3; A3 = np.array([E4[0] - E4[i] for i in (1, 2, 3)]); ACUB = 4 / np.sqrt(3)
def srs_block(n):
    """Our three-port net: positions and mated ports of an n x n x n block, contact length 1."""
    a = 2 * np.sqrt(2); P = np.array([[1, 1, 1], [3, 7, 5], [7, 5, 3], [5, 3, 7]]) / 8; P = np.vstack([P, P + .5]) % 1; X = np.array([(np.array(c) + p) * a for c in itertools.product(range(n), repeat=3) for p in P]); return near(X, np.eye(3) * n * a)
def near(X, box):
    """Contacts between places one contact length apart in a closed block."""
    inv = np.linalg.inv(box); out = []
    for i in range(len(X)):
        f = (X - X[i]) @ inv; f -= np.round(f); d = f @ box; r = np.linalg.norm(d, axis=1); out += [(i, int(j), d[j]) for j in np.where(abs(r - 1) < 1e-6)[0] if j > i]
    return len(X), out
def slips():
    def least(B):
        v = np.array([n for n in itertools.product(range(-3, 4), repeat=3) if any(n)]) @ B; r = np.linalg.norm(v, axis=1); m = r.min(); return float(m), int((r < m + 1e-9).sum())
    a = 2 * np.sqrt(2); return {"four-port net": least(A3), "three-port net": least(a / 2 * np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]])), "ports a voxel, three-port block": sorted({int(c) for c in np.bincount([x for i, j, _ in srs_block(2)[1] for x in (i, j)])})}
def answer(k, al=1., be=.3):
    """At each wave: the springs' answer to the push of a missing voxel (stretch 1, bend 0.3), and the field's answer to a breach."""
    ph = np.exp(1j * k @ E4.T); n = len(k); D = np.zeros((n, 6, 6), complex)
    for i in range(4): r = np.zeros((n, 6), complex); r[:, :3] = -E4[i]; r[:, 3:] = E4[i] * ph[:, i:i + 1]; D += al * r.conj()[:, :, None] * r[:, None, :]
    for i, j in itertools.combinations(range(4), 2):
        for o, sg in ((0, 1), (3, -1)):
            pi, pj = (ph[:, i], ph[:, j]) if sg == 1 else (ph[:, i].conj(), ph[:, j].conj()); r = np.zeros((n, 6), complex); r[:, o:o + 3] = -sg * (E4[i] + E4[j]); r[:, 3 - o:6 - o] = sg * (E4[i] * pj[:, None] + E4[j] * pi[:, None]); D += be * r.conj()[:, :, None] * r[:, None, :]
    f = np.zeros((n, 6), complex); f[:, 3:] = (ph.conj()[:, :, None] * E4).sum(1); return (f.conj() * np.linalg.solve(D, f[:, :, None])[:, :, 0]).sum(1).real, 4 / (16 - abs(ph.sum(1)) ** 2)
def force():
    """Interaction of two missing voxels through springs and of two breaches through the field, by sums over waves."""
    ks, w = crowded(int(sys.argv[2]) if len(sys.argv) > 2 else 88, .9); dirs = {"100": [-1, 1, 1], "110": [1, 0, 0], "111": [1, 1, 1]}; far_ = (2, 4, 8, 16); acc = {(n, s): 0. for n in dirs for s in far_}; ele = dict(acc)
    for c in range(0, len(ks), 40000):
        k, q = ks[c:c + 40000], w[c:c + 40000]; en, el = answer(k)
        for nm, v in dirs.items():
            for s in far_: cs = np.cos(k @ (np.array(v) @ A3 * s)); acc[nm, s] += float((q * en * cs).sum()); ele[nm, s] += float((q * el * cs).sum())
    three, two = {}, {}
    for nm, v in dirs.items(): R = np.linalg.norm(np.array(v) @ A3); three[nm] = [[float(R * s), acc[nm, s], float(acc[nm, s] * (R * s) ** 3)] for s in far_]; two[nm] = [[float(R * s), ele[nm, s], float(ele[nm, s] * R * s * np.sqrt(3) * np.pi)] for s in far_]
    return {"missing voxels": three, "falls by": {n: [abs(a[1] / b[1]) for a, b in zip(t, t[1:])] for n, t in three.items()}, "breaches": two, "breaches fall by": {n: [a[1] / b[1] for a, b in zip(t, t[1:])] for n, t in two.items()}}
def far():
    """Added after: the law of the force at great distance, from the answer to long waves alone, by its parts of each order on the sphere."""
    from math import gamma, pi
    x, wx = np.polynomial.legendre.leggauss(48); ph = 2 * np.pi * (np.arange(96) + .5) / 96; n = np.array([[np.sqrt(1 - z * z) * np.cos(p), np.sqrt(1 - z * z) * np.sin(p), z] for z in x for p in ph]); w = np.repeat(wx, 96) * 2 * np.pi / 96; A = answer(1e-3 * n)[0]; out = {}; vol = abs(np.linalg.det(A3))
    for nm, r in (("100", [1, 0, 0]), ("110", [1, 1, 0]), ("111", [1, 1, 1])):
        c = n @ (np.array(r) / np.linalg.norm(r)); t = 0
        for l in range(2, 17, 2): t += (-1) ** (l // 2) * gamma((l + 3) / 2) / (pi ** 1.5 * gamma(l / 2)) * (2 * l + 1) / (4 * pi) * float((w * A * np.polynomial.legendre.Legendre.basis(l)(c)).sum())
        out[nm] = vol * t
    return {"energy times distance cubed, far away": out}
def dia_block(n):
    idx = lambda c, s: 2 * int(np.ravel_multi_index(tuple(np.array(c) % n), (n,) * 3)) + s; S = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]
    return 2 * n ** 3, [(idx(c, 0), idx(np.array(c) + S[p], 1), E4[p]) for c in itertools.product(range(n), repeat=3) for p in range(4)]
def breach():
    rng = np.random.default_rng(5); V, con = dia_block(4); inc = np.zeros((V, len(con)), int); at = [[] for _ in range(V)]
    for e, (a, b, _) in enumerate(con): inc[a, e], inc[b, e] = 1, -1; at[a].append(e); at[b].append(e)
    flow = np.array([1 if e % 4 < 2 else -1 for e in range(len(con))]); assert not (inc @ flow).any(); turned = 0; far = []; kinds = set(); cell = np.array(list(itertools.product(range(4), repeat=3))); pos = np.array([cell[v // 2] @ A3 + (v % 2) * E4[0] for v in range(V)]); other = lambda e, v: con[e][1] if con[e][0] == v else con[e][0]
    box = 4 * A3; inv = np.linalg.inv(box); ok = 0
    for trial in range(300):
        e = rng.integers(len(con)); flow[e] *= -1; out = inc @ flow; bad = np.where(out)[0]; assert len(bad) == 2 and sorted(out[bad]) == [-2, 2]
        kinds |= {tuple(sorted([int((inc[v, at[v]] * flow[at[v]] < 0).sum()) for v in bad]))}
        fixed, v = bad[0], bad[1]; last = e
        for step in range(20000):
            sg = np.sign(out[v]); ch = [x for x in at[v] if inc[v, x] * flow[x] == sg and x != last]; x = ch[rng.integers(len(ch))]; flow[x] *= -1; out = inc @ flow; v = other(x, v); last = x; bad = np.where(out)[0]
            if len(bad) == 0: ok += 1; break
            assert len(bad) == 2 and sorted(out[bad]) == [-2, 2] and out.sum() == 0; f = (pos[v] - pos[fixed]) @ inv; f -= np.round(f); far.append(float(np.linalg.norm(f @ box)))
        else: raise SystemExit("did not meet")
    n3, c3 = srs_block(2); deg = np.bincount([x for i, j, _ in c3 for x in (i, j)]); return {"ports flowing in, at the two faulty voxels": sorted(kinds), "trials that closed again": ok, "farthest apart": max(far), "steps": len(far), "ways of 16 in order": sum(sum(s) == 0 for s in itertools.product((1, -1), repeat=4)), "three ports, least imbalance": min(abs(sum(s)) for s in itertools.product((1, -1), repeat=3)), "three-port block ports": sorted(set(int(x) for x in deg))}
def layers(sig):
    """Contacts of a stack of double layers, each facing one way or the other: (from A of layer l, to voxel, step)."""
    L = len(sig); out = []; r = 2 * np.sqrt(2) / 3
    for l, s in enumerate(sig):
        for j in range(3): t = 2 * np.pi * j / 3; out.append((2 * l, 2 * l + 1, np.array([s * r * np.cos(t), s * r * np.sin(t), 1 / 3])))
        out.append((2 * l, 2 * ((l - 1) % L) + 1, np.array([0, 0, -1.])))
    return 2 * L, out
def sea(net, M, N, Nz, Lz):
    """Energy of the half-full sea a voxel, last step's medium at a swap of 1."""
    V, con = net; r = 2 * np.sqrt(2) / 3; t1, t2 = r * np.array([1.5, -np.sqrt(3) / 2, 0]), r * np.array([1.5, np.sqrt(3) / 2, 0]); g = 2 * np.pi * np.linalg.inv(np.array([t1, t2, [0, 0, Lz]])).T; u = (np.arange(N) + .5) / N; uz = (np.arange(Nz) + .5) / Nz; ks = np.array([(x, y, z) for x in u for y in u for z in uz]) @ g; H = np.zeros((len(ks), 4 * V, 4 * V), complex); T = np.kron(np.diag([1., -1]), np.eye(2))
    for v in range(V): H[:, 4 * v:4 * v + 4, 4 * v:4 * v + 4] += M * T
    for a, b, e in con: h = -T + 1j * np.kron(np.array([[0, 1], [1, 0]]), np.tensordot(e, SG, 1)); p = np.exp(1j * ks @ e)[:, None, None]; H[:, 4 * a:4 * a + 4, 4 * b:4 * b + 4] += p * h; H[:, 4 * b:4 * b + 4, 4 * a:4 * a + 4] += p.conj() * h.conj().T
    e = np.linalg.eigvalsh(H); return float(e[:, :2 * V].sum(1).mean() / V), float(e[:, 2 * V].min() - e[:, 2 * V - 1].max())
def cost():
    z = 4 / 3; out = {}
    for M in (4.1, 3.9): c = sea(layers([1, 1]), M, 12, 6, 2 * z)[0]; h = sea(layers([1, -1]), M, 12, 6, 2 * z)[0]; c6 = sea(layers([1] * 6), M, 9, 2, 6 * z)[0]; t = sea(layers([1, 1, 1, -1, -1, -1]), M, 9, 2, 6 * z)[0]; out["%.1f" % M] = {"cubic": c, "hexagonal less cubic, a voxel": h - c, "one twin sheet, a voxel in it": (t - c6) * 12 / 2 / 2}
    ks, w = crowded(48, .9); g0 = float((w * 4 / (16 - abs(np.exp(1j * ks @ E4.T).sum(1)) ** 2)).sum()); unit = 4 * np.pi * ALPHA * np.sqrt(3) / 8; f = unit * g0
    out.update({"field sum at the breach": g0, "breach, hbar c over d": f, "breach, hops": f * 4 / 3, "breach, electrons at 5e-28 m": f * 3.8615926744e-13 / 5e-28, "least whirl, hbar c over d": 6 * unit}); return out
def count(V, con, rng, lost=()):
    """Solutions at the operating frequency for boxes with the common mode open, the half mode shorted, and any third number, a different one at each voxel. Contacts named in lost have no voxel at their first end; the port at the other end is left open."""
    ports = [[] for _ in range(V)]
    for n, (a, b, e) in enumerate(con):
        if n not in lost: ports[a].append((2 * n, e))
        ports[b].append((2 * n + 1, -e))
    left = [x for p in ports for x, _ in p]; ix = {x: i for i, x in enumerate(left)}; n = 2 * len(left); S = np.zeros((n, n), complex); X = np.zeros((n, n))
    for p in ports:
        if not p: continue
        m = len(p); q = np.concatenate([[2 * ix[x], 2 * ix[x] + 1] for x, _ in p]); C = np.kron(np.ones((m, 1)), np.eye(2)) / np.sqrt(m); F = np.concatenate([np.tensordot(e, SG, 1) for _, e in p]) / np.sqrt(m)
        P, Q = C @ C.conj().T, F @ F.conj().T; assert abs(P @ Q).max() < 1e-9; S[np.ix_(q, q)] = P - Q + np.exp(1j * rng.uniform(.4, 2.7) * rng.choice([-1, 1])) * (np.eye(2 * m) - P - Q)
    for x in left: y = x ^ 1 if x ^ 1 in ix else x; X[2 * ix[x], 2 * ix[y]] = X[2 * ix[x] + 1, 2 * ix[y] + 1] = 1
    s = np.linalg.svd(np.eye(n) - X @ S, compute_uv=0); return [int((s < 1e-9).sum()), float(s[s >= 1e-9].min())]
def tile(net, nx, ny, sig):
    """Repeat a stack of layers sideways into a closed block."""
    V, con = net; r = 2 * np.sqrt(2) / 3; out = []; t = lambda s, j: r * s * np.array([np.cos(2 * np.pi * j / 3), np.sin(2 * np.pi * j / 3)]); T = np.array([[1.5 * r, -np.sqrt(3) / 2 * r], [1.5 * r, np.sqrt(3) / 2 * r]]); inv = np.linalg.inv(T)
    for x in range(nx):
        for y in range(ny):
            for a, b, e in con:
                l = a // 2; sh = np.zeros(2, int)
                if abs(e[2] - 1 / 3) < 1e-9: sh = np.round((e[:2] - t(sig[l], 0)) @ inv).astype(int)
                out.append((a + V * (x + nx * y), b + V * ((x + sh[0]) % nx + nx * ((y + sh[1]) % ny)), e))
    return V * nx * ny, out
def nets():
    rng = np.random.default_rng(6); out = {}; out["cubic stacking"] = count(*dia_block(4), rng); out["hexagonal stacking"] = count(*tile(layers([1, -1] * 2), 4, 4, [1, -1] * 2), rng); out["random stackings"] = [count(*tile(layers(s), 3, 3, s), rng) for s in (rng.choice([-1, 1], 6).tolist() for _ in range(10))]
    n = 4; sc = [(np.ravel_multi_index(c, (n,) * 3), np.ravel_multi_index(tuple((np.array(c) + np.eye(3, dtype=int)[i]) % n), (n,) * 3), np.eye(3)[i]) for c in itertools.product(range(n), repeat=3) for i in range(3)]; out["simple cubic"] = count(n ** 3, sc, rng); out["three-port net"] = count(*srs_block(2), rng)
    N1, N2, N3 = 6, 6, 3; ix = lambda c, s: 2 * int(np.ravel_multi_index(tuple(np.mod(c, (N1, N2, N3))), (N1, N2, N3))) + s; S = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]; con = []; cut = 0
    for c in itertools.product(range(N1), range(N2), range(N3)):
        for p in range(4):
            t = np.array(c) + S[p]
            if p == 1 and c[0] == 2 and c[1] < 3: t = t + [0, 0, 1]; cut += 1
            con.append((ix(c, 0), ix(t, 1), E4[p]))
    out["two opposite screw slips"] = count(2 * N1 * N2 * N3, con, rng); out["contacts re-made by the slip"] = cut; V, con = dia_block(3); out["one voxel missing"] = count(V, con, rng, [i for i, c in enumerate(con) if c[0] == 0]); return out
def strain():
    KG = 2.; nu = (3 * KG - 2) / (2 * (3 * KG + 1)); b = np.sqrt(8 / 3); squeeze = b / (2 * np.pi) * (1 - 2 * nu) / (1 - nu); r = {"Poisson": nu, "squeeze times distance over contact length": squeeze}
    for s in (1.0, 1.5, 3.0): t = 1 / (4 / 3 * s); g = 4 * t * squeeze / 3; r["swap %.1f" % s] = {"strength": g, "over alpha": g / ALPHA}
    return r
def whirl():
    V, con = dia_block(4); inc = np.zeros((V, len(con)), int); nb = [[] for _ in range(V)]
    for e, (a, b, _) in enumerate(con): inc[a, e], inc[b, e] = 1, -1; nb[a].append((b, e)); nb[b].append((a, e))
    rings = {}
    def go(path, es):
        for w, e in nb[path[-1]]:
            if e in es: continue
            if w == path[0] and len(path) == 6: rings.setdefault(frozenset(es + [e]), (path[:], es + [e]))
            elif w not in path and len(path) < 6: go(path + [w], es + [e])
    for v in range(V): go([v], [])
    R = []
    for path, es in rings.values(): r = np.zeros(len(con), int); [r.__setitem__(e, 1 if con[e][0] == p else -1) for p, e in zip(path, es)]; R.append(r)
    R = np.array(R); assert not (inc @ R.T).any(); loops = len(con) - np.linalg.matrix_rank(inc); return {"rings of six": len(R), "steps round a ring add to nought": bool(max(np.linalg.norm(sum(r[e] * con[e][2] for e in np.nonzero(r)[0])) for r in R) < 1e-9), "independent loops": int(loops), "of them sums of six-rings": int(np.linalg.matrix_rank(R)), "breaches made by any": int(abs(inc @ R.T).max())}
if __name__ == "__main__": r = globals()[sys.argv[1]](); json.dump(r, open(sys.argv[1] + ".json", "w"), indent=1); print(sys.argv[1], json.dumps(r)[:2600])
