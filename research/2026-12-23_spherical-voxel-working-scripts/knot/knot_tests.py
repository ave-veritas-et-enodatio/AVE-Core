"""The (2,3) as a knotted line: the fixed lines Q82 to Q89.
Usage: knot_tests.py <out json> tube | cover | cross:<seed> | sea:<p>,<q>:<link size>:<side>:<comma-joined pattern sizes in sites> [charge] [mirror]
A search over fixed drawings on a net, levels of fixed matrices, sums, arithmetic. Nothing is stepped in time or relaxed."""
import sys, json, itertools, random, time
import numpy as np
OUT, JOB = sys.argv[1:3]; t0 = time.time(); AL = 7.2973525643e-3
def done(r): r["seconds"] = round(time.time() - t0, 1); json.dump(r, open(OUT, "w"), indent=1, default=float); print(json.dumps(r, default=float)[:3500]); sys.exit()
def trefoil(t, s=1.0): return s * np.stack([np.sin(t) + 2 * np.sin(2 * t), np.cos(t) - 2 * np.cos(2 * t), -np.sin(3 * t)], -1)
def det_of(P):
    """Alexander's number at -1 of a closed polygon: 1 for a plain ring, 3 for the (2,3)."""
    g = np.random.default_rng(5); Q, _ = np.linalg.qr(g.normal(size=(3, 3))); P = np.asarray(P, float) @ Q.T; n = len(P); E = [(P[i], P[(i + 1) % n]) for i in range(n)]; X = []
    for i in range(n):
        for j in range(i + 2, n):
            if i == 0 and j == n - 1: continue
            a, b = E[i]; c, d = E[j]; M = np.array([(b - a)[:2], -(d - c)[:2]]).T; dt = np.linalg.det(M)
            if abs(dt) < 1e-12: continue
            s, u = np.linalg.solve(M, (c - a)[:2])
            if 0 < s < 1 and 0 < u < 1: X.append((i + s, j + u, (a + s * (b - a))[2] > (c + u * (d - c))[2]))
    if not X: return 1
    under = sorted((y if up else x, k) for k, (x, y, up) in enumerate(X)); cut = [u for u, _ in under]; m = len(cut); arc = lambda p: int(np.searchsorted(cut, p)) % m; A = np.zeros((m, m))
    for x, y, up in X: o, u = (x, y) if up else (y, x); k = int(np.searchsorted(cut, u)); A[k, arc(o)] += 2; A[k, k] -= 1; A[k, (k + 1) % m] -= 1
    return abs(int(round(np.linalg.det(A[1:, 1:])))) if m > 1 else 1
def link_of(P, Q):
    r = 0.0
    for a, a2 in zip(P, np.roll(P, -1, 0)):
        d = a2 - a; m = (a + a2) / 2; R = (Q + np.roll(Q, -1, 0)) / 2 - m; e = np.roll(Q, -1, 0) - Q; r += (np.einsum("ij,ij->i", R, np.cross(d, e)) / np.linalg.norm(R, axis=1) ** 3).sum()
    return r / 4 / np.pi
if JOB == "tube":
    # push B, flux F, width w (round, across), length k w: E = k w [B pi w^2/4 + F^2 / (2 mu0 pi w^2 / 4)]; least over w at fixed B gives E = (4/3) of the field's part
    r = {}
    for nm, f in (("h/e", 1.0), ("h/2e", 0.5)):
        pre = f ** 2 * np.pi / (2 * AL)                                                                                                              # F^2/(2 mu0) in hbar c
        for kn, k in (("(2,3)", 16.37), ("ring", np.pi)):
            c = k * pre / (np.pi / 4) * 4 / 3; r["%s %s" % (nm, kn)] = dict(weight_times_width=c, width_for_one_electron_in_electron_lengths=c, width_in_nm=c * 3.8615926744e-4, weight_at_one_electron_length=c)
    r["hydrogen_across_in_electron_lengths"] = 2 / AL; r["ratio"] = 16.37 / np.pi; done(r)
def pattern(p, q, x, y, z, a):
    r2 = x * x + y * y + z * z; d = r2 + a * a; A, B = 2 * a * (x + 1j * y) / d, (2 * a * z + 1j * (r2 - a * a)) / d; mA, mB = abs(A), abs(B); eA, eB = np.where(mA > 1e-12, A / np.maximum(mA, 1e-12), 1), np.where(mB > 1e-12, B / np.maximum(mB, 1e-12), 1)
    return mA * eA ** p, mB * eB ** q * (-1j) ** q                                                                                                  # far away: (0, 1)
if JOB == "cover":
    r = {}
    for p, q in ((1, 1), (1, 2), (2, 3)):
        n = 200; u = (np.arange(n) + .5) / n * 2 - 1; g = u / (1 - u * u); w = (1 + u * u) / (1 - u * u) ** 2; X, Y, Z = np.meshgrid(g, g, g, indexing="ij"); A, B = pattern(p, q, X, Y, Z, 1.0); N = np.stack([A.real, A.imag, B.real, B.imag], -1)
        d = [np.gradient(N, u, axis=i, edge_order=2) / w.reshape([-1 if j == i else 1 for j in range(3)] + [1]) for i in range(3)]; J = np.linalg.det(np.stack([N, *d], -2)); W3 = w[:, None, None] * w[None, :, None] * w[None, None, :] * (2 / n) ** 3; stiff = sum((e ** 2).sum(-1) for e in d) / 2
        r["%d,%d" % (p, q)] = dict(covers=float((J * W3).sum() / (2 * np.pi ** 2)), stiffness_energy_over_size=float((stiff * W3).sum()))
    # two lines of equal phase difference in the (2,3): the tip at (cos f e^{i t}, sin f e^{i(t + s)}), so the pairs' own angles are t/2 and (t + s)/3 with t over 12 pi
    def line(s, f, n=2400):
        t = np.arange(n) / n * 12 * np.pi; A, B = np.cos(f) * np.exp(1j * t / 2), np.sin(f) * np.exp(1j * (t + s) / 3); k = 1 - B.imag; return np.stack([A.real / k, A.imag / k, B.real / k], -1)
    P, Q = line(0.0, np.pi / 4), line(1.0, np.pi / 4); r["lines_of_the_2_3"] = dict(knot_number=det_of(P[::12]), and_the_other=det_of(Q[::12]), linked=float(link_of(P, Q)), plain_ring_knot_number=det_of(np.stack([np.cos(np.arange(40) / 40 * 2 * np.pi), np.sin(np.arange(40) / 40 * 2 * np.pi), 0 * np.arange(40.)], -1))); done(r)
if JOB.startswith("sea"):
    # simple cubic with half a turn through every square; the link's four parts are ripples of the hop along x, y and z and a ripple of the level; the pattern sits on a voxel
    import scipy.sparse as sp
    from scipy.linalg import eigh
    _, pq, dl, L, sizes = JOB.split(":"); HAND = -1 if "mirror" in sys.argv[3:] else 1; p, q = map(int, pq.split(",")); dl, L = float(dl), int(L); N = L ** 3; M0 = 2 * dl; g = np.arange(L) - L // 2; X, Y, Z = np.meshgrid(g, g, g, indexing="ij"); num = lambda x, y, z: (((x + L // 2) % L * L + (y + L // 2) % L) * L + (z + L // 2) % L).ravel(); I = num(X, Y, Z)
    def turn(x, y, z, a):                                                                                                                             # half way round at r = a, all the way back at r = 2 a
        r = np.sqrt(x * x + y * y + z * z); F = np.pi * np.clip(1 - r / (2 * a), 0, 1); rr = np.where(r > 0, r, 1); A, B = np.sin(F) * (x + 1j * y) / rr, np.cos(F) + 1j * np.sin(F) * z / rr
        return abs(A) * np.exp(1j * p * np.angle(A)), abs(B) * np.exp(1j * q * np.angle(B))
    def H(a):
        nx = ny = nz = np.zeros((L,) * 3); lv = np.ones((L,) * 3)
        if a: nx, ny, nz, lv = turn(X + .5, Y, Z, a)[0].real, HAND * turn(X, Y + .5, Z, a)[0].imag, turn(X, Y, Z + .5, a)[1].imag, turn(X, Y, Z, a)[1].real
        sx, sy, sz = (-1.) ** X, (-1.) ** Y, (-1.) ** Z; amp = np.concatenate([(1 + dl * sx * nx).ravel(), (sx * (1 + dl * sy * ny)).ravel(), (sx * sy * (1 + dl * sz * nz)).ravel()]); to = np.concatenate([num(X + 1, Y, Z), num(X, Y + 1, Z), num(X, Y, Z + 1)]); U = sp.coo_matrix((amp, (np.tile(I, 3), to)), shape=(N, N)).tocsr()
        return U + U.T + sp.diags((M0 * sx * sy * sz * lv).ravel())
    # half turns about the x axis (every pattern) and the z axis (odd p) leave the matrix as it is, so it falls into blocks
    turns_ = [num(X, -Y, -Z)] + ([num(-X, -Y, Z)] if p % 2 else []); S = [sp.coo_matrix((np.ones(N), (I, t)), shape=(N, N)).tocsr() for t in turns_]; blocks = []
    for sg in itertools.product((1, -1), repeat=len(S)):
        P = sp.identity(N, format="csr")
        for s_, T in zip(sg, S): P = P @ (sp.identity(N, format="csr") + s_ * T) / 2
        orb = np.min(np.stack([I] + [t for t in turns_] + ([turns_[0][turns_[1]]] if len(S) == 2 else [])), 0); rep = np.unique(orb); Q = P[:, rep].tocsc(); nrm = np.sqrt(np.asarray(Q.multiply(Q).sum(0)).ravel()); ok = nrm > 1e-9; blocks.append(Q[:, np.where(ok)[0]] @ sp.diags(1 / nrm[ok]))
    assert sum(b.shape[1] for b in blocks) == N
    def levels(a, vec=False):
        h = H(a); assert all(abs(T @ h @ T.T - h).max() < 1e-12 for T in S); o = [eigh((Q.T @ h @ Q).toarray(), eigvals_only=not vec, overwrite_a=True, check_finite=False) for Q in blocks]
        return (np.sort(np.concatenate([x[0] for x in o])), o) if vec else (np.sort(np.concatenate(o)), None)
    def even(n):                                                                                                                                      # sea energy of one voxel if the arrow were the same everywhere, on this box's own waves
        m = 2 * np.pi * np.arange(L) / L; c2, wt = np.unique(np.round(np.cos(m) ** 2, 12), return_counts=True); C = np.array(list(itertools.product(c2, repeat=3))); w = np.array([a_ * b_ * c_ for a_ in wt for b_ in wt for c_ in wt]) / L ** 3; out = np.zeros(len(n))
        for part in np.array_split(np.arange(len(n)), max(1, len(n) // 2000)): v = n[part]; out[part] = -(np.sqrt(4 * (C.sum(1)[None] + dl ** 2 * (v[:, :3] ** 2) @ (1 - C).T) + (M0 * v[:, 3:]) ** 2) @ w) / 2
        return out
    e0, _ = levels(None); assert abs(e0[:N // 2].sum() - N * even(np.array([[0, 0, 0, 1.0]]))[0]) < 1e-6; s0 = e0[:N // 2].sum(); r = dict(p=p, q=q, hand=HAND, link=dl, rest_rate_in_hops=M0, side=L, blocks=len(blocks), electron_length_in_sites=2 / M0, edge=[float(e0[N // 2 - 1]), float(e0[N // 2])], even_level_and_hop=[float(even(np.array([[0, 0, 0, 1.0]]))[0]), float(even(np.array([[1.0, 0, 0, 0]]))[0]), float(even(np.array([[1.0, 1, 1, 0]]) / np.sqrt(3))[0])], rows=[])
    for a in map(float, sizes.split(",")):
        assert 2 * a <= L / 2 + .01; vec = (p, q) == (1, 1) and "charge" in sys.argv[3:]; e, o = levels(a, vec); below = int((e < 0).sum()) - N // 2
        row = dict(size_in_sites=a, size_in_electron_lengths=a * M0 / 2, more_below_the_middle=below, inside_the_gap=[float(x / M0) for x in e if abs(x) < .97 * M0][:24])
        half = e.sum() / 2                                                                                                                            # charge is counted from a half-filled voxel, so half the sum of all levels comes off
        for k in sorted({-p * q, -1, 0, 1, p * q}): row["energy_over_rest_rate_with_%+d" % k] = float((e[:N // 2 + k].sum() - half - s0) / M0)
        row["half_the_sum_of_levels_over_rest_rate"] = float(half / M0); A_, B_ = turn(X, Y, Z, a); row["even_part_over_rest_rate"] = float((even(np.stack([A_.real, HAND * A_.imag, B_.imag, B_.real], -1).reshape(-1, 4)) - even(np.array([[0, 0, 0, 1.0]]))[0]).sum() / M0)
        if vec:
            cut = (e[N // 2 + below - 1] + e[N // 2 + below]) / 2; rho = sum(np.asarray((Q @ v[:, w < cut]) ** 2).sum(1) for Q, (w, v) in zip(blocks, o)).reshape(L, L, L) - .5
            for ax in range(3): rho = (np.roll(rho, 1, ax) + 2 * rho + np.roll(rho, -1, ax)) / 4                                                       # takes out the part that changes sign from voxel to voxel
            r2 = X ** 2 + Y ** 2 + Z ** 2; tot = rho.sum(); row["charge"] = dict(total=float(tot), rms_in_electron_lengths=float(np.sqrt(abs((rho * r2).sum() / tot - 1.5)) * M0 / 2) if abs(tot) > .5 else None, inside={str(R): float(rho[r2 <= R * R].sum()) for R in range(1, L // 2)})
        r["rows"].append(row)
    done(r)
if JOB.startswith("cross"):
    rng = random.Random(int(JOB.split(":")[1])); BO = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]; add = lambda a, b, s=1: (a[0] + s * b[0], a[1] + s * b[1], a[2] + s * b[2]); side = lambda v: 1 if all(c % 2 == 0 for c in v) else -1       # places with even numbers are one kind, odd the other
    nb = lambda v: [add(v, b, side(v)) for b in BO]; edge = lambda a, b: (a, b) if a < b else (b, a)
    CH = [(i, j, k) for i in range(4) for j in range(4) for k in range(4) if len({i, j, k}) == 3]
    def RINGS(v):                                                                                                                                    # the six-rings through a place
        s = side(v); out = []
        for i, j, k in CH:                                                                                                                           # + i - j + k - i + j - k closes
            if i > k: continue
            w = [v]; [w.append(add(w[-1], BO[c], s * g_)) for c, g_ in ((i, 1), (j, -1), (k, 1), (i, -1), (j, 1))]; assert add(w[-1], BO[k], -s) == v; out.append(w)
        return out
    # a (2,3) drawn on the net: walk near the smooth curve, never touching what is drawn already
    def draw(scale):
        import heapq
        def snap(p):
            b = None
            for dx in itertools.product((-2, 0, 2), repeat=3):
                v = tuple(int(round(c / 2) * 2 + d) for c, d in zip(p, dx))
                if sum(v) % 4 == 0 and (b is None or np.linalg.norm(np.array(v) - p) < b[0]): b = (np.linalg.norm(np.array(v) - p), v)
            return b[1]
        T = trefoil(np.arange(24) / 24 * 2 * np.pi, scale); S = [snap(p) for p in T]; used = set(S); path = []
        for a, b in zip(S, S[1:] + S[:1]):
            h = [(0, 0, a, None)]; seen = {}
            while h:
                _, g_, v, pr = heapq.heappop(h)
                if v in seen: continue
                seen[v] = pr
                if v == b: break
                for w in nb(v):
                    if w == b or (w not in used and w not in seen): heapq.heappush(h, (g_ + 1 + np.linalg.norm(np.array(w) - b) / 1.75, g_ + 1, w, v))
            seg = [b]
            while seen[seg[-1]] is not None: seg.append(seen[seg[-1]])
            seg = seg[::-1]; used |= set(seg); path += seg[:-1]
        return path
    def loop(E):
        d = {}; [d.setdefault(a, []).append(b) for a, b in E]; [d.setdefault(b, []).append(a) for a, b in E]
        if any(len(x) != 2 for x in d.values()): return None
        s = next(iter(d)); P = [s]; pv = None; v = s
        while True:
            w = d[v][0] if d[v][0] != pv else d[v][1]; pv, v = v, w
            if v == s: break
            P.append(v)
        return P if len(P) == len(d) else None
    path = draw(9.0); E = {edge(a, b) for a, b in zip(path, path[1:] + path[:1])}; r = dict(seed=int(JOB.split(":")[1]), start_rings=len(E), start_knot_number=det_of(loop(E)))
    def deg(E): d = {}; [d.__setitem__(v, d.get(v, 0) + 1) for e in E for v in e]; return d
    def sweep(E, D, T, cap, touch, steps, stop, tmax):
        L_ = list({v for e in E for v in e}); best = (len(E), set(E)); hi = len(E); t1 = time.time()
        for it in range(steps):
            if it % 64 == 0:
                L_ = list(D)
                if time.time() - t1 > tmax or not L_: break
            v = rng.choice(L_)
            if v not in D: continue
            w = rng.choice(RINGS(v)); R_ = [edge(a, b) for a, b in zip(w, w[1:] + w[:1])]; on = [e in E for e in R_]; k = sum(on)
            if k == 0: continue
            dE = 6 - 2 * k
            if len(E) + dE > cap or (dE > 0 and rng.random() >= np.exp(-dE / T)): continue
            nd = dict((x, D.get(x, 0)) for x in w)
            for e, o in zip(R_, on):
                for x in e: nd[x] += -1 if o else 1
            if not touch:
                if max(nd.values()) > 2 or sum(on[i] != on[i - 1] for i in range(6)) != 2: continue                                                  # one run of the ring only, and no place used twice: the knot is kept
                if any(D.get(x, 0) == 2 and not any(o and x in e for e, o in zip(R_, on)) for x in w): continue
            for e, o in zip(R_, on): (E.discard if o else E.add)(e)
            for x, c in nd.items():
                if c: D[x] = c
                else: D.pop(x, None)
            hi = max(hi, len(E))
            if len(E) < best[0]: best = (len(E), set(E))
            if best[0] <= stop: break
        return best, hi
    B = (len(E), set(E)); D = deg(E); t1 = time.time()
    for T in (3, 2, 1.4, 1.0, .8, .65, .5, .8, .6, .5, .4, .9, .6, .45, .35):
        b, _ = sweep(E, D, T, 10 ** 6, False, 10 ** 9, 0, 1.6); B = min(B, b, key=lambda x: x[0]); assert loop(E) is not None
    K = B[1]; r.update(shortest_found=B[0], its_knot_number=det_of(loop(K)))
    r["undone"] = {}
    for up in (0, 2, 4, 6):
        ok = False
        for t in range(8):
            E = set(K); b, hi = sweep(E, deg(E), 1.2, len(K) + up, True, 10 ** 9, 0, 1.2)
            if b[0] == 0: ok = True; break
        r["undone"][str(up)] = dict(reached=b[0], highest=hi, undone=ok)
        if ok: break
    r["shortest_drawing"] = [list(v) for v in loop(K)]; done(r)
