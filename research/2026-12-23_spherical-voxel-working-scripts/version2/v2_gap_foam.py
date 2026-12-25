"""Q1952 to Q1954 (and the numbers for Q1953, Q1956, Q1958, Q1959): the same coupling in a whole foam. Writes out/gap_rest.json,
gap_pattern.json, gap_shut.json. Run with one of: rest, pattern, shut.

Kelvin's checkerboard: a voxel owns 4 large walls (opposite) and 3 small ones (alike). Energy per voxel in beats, hbar c/d, d = 1:
the walls' own energies (v2_gap.py, times sqrt 2, because the speed in a thin gap is sqrt 2 times light's) and the noise of light's
long waves from the net of lumps, which only feels how the gaps' shares of the spacing differ."""
import sys
import time
from v2_lib import *
from v2_gap import walls, energy, rests

R2 = np.sqrt(2)
u_ = np.arange(-17, 6.41, .4)
T_, W_ = np.exp(u_), .4 * np.exp(u_)


def pieces(n):
    """f[s, w]: wall w's piece of the triangle of the three middles round seam s (as in v2_marks.py)"""
    f = np.zeros((n.ns, n.nw))
    for s_, key in enumerate(n.seams):
        x = np.array([n.f.pts[i] + np.array(T) @ n.f.cell for i, T in key])
        e1, e2 = x[1] - x[0], x[2] - x[0]
        nn = np.cross(e1, e2)
        cen = x[0] + np.cross((e1 @ e1) * e2 - (e2 @ e2) * e1, nn) / (2 * nn @ nn)
        for t_, (a_, b_) in zip(np.nonzero(n.r == s_)[0], ((0, 1), (1, 2), (2, 0))):
            f[s_, n.c[t_]] += np.cross(x[a_] - cen, x[b_] - cen) @ nn / (nn @ nn)
    assert np.allclose(f.sum(1), 1)
    return f


def noise(n, f, ks, x):
    c, l = n.C * np.exp(-x), n.L * (f @ np.exp(x))
    return np.mean([.5 * np.linalg.svd(n.D1(k) / np.sqrt(c)[None, :] / np.sqrt(l)[:, None], compute_uv=False).sum() for k in ks])


def slopes(n, f0, ks, x):
    """first and second derivatives of the noise in the walls' log shares, taken at the unlike shares x (v2_marks.py took them at x = 0)"""
    C, L = n.C * np.exp(-x), n.L * (f0 @ np.exp(x))
    f = f0 * np.exp(x)[None, :] / (f0 @ np.exp(x))[:, None]
    g, Hx = np.zeros(n.nw), np.zeros((n.nw, n.nw))
    J = np.vstack([np.eye(n.nw), f])
    for k in ks:
        B = (n.D1(k) / np.sqrt(C)[None, :] / np.sqrt(L)[:, None]).conj().T
        U, s, Vh = np.linalg.svd(B, full_matrices=False)
        keep = s > 1e-9 * s[0]
        U, s, V = U[:, keep], s[keep], Vh.conj().T[:, keep]
        Z = np.vstack([U, V])
        ew, ms = (np.abs(U) ** 2) @ s, (np.abs(V) ** 2) @ s
        g += .5 * (ew - ms @ f)
        K0 = Z @ Z.conj().T
        G = 2 * np.real(((Z * s) @ Z.conj().T) * K0.conj())
        for t, w in zip(T_, W_):
            G -= 4 * w * np.abs((Z * (s * np.exp(-s * t))) @ Z.conj().T) ** 2
        G /= 8
        for blk, X in ((slice(0, n.nw), U), (slice(n.nw, None), V)):
            P = -X @ X.conj().T
            P[np.diag_indices(len(P))] += 1
            G[blk, blk] += .25 * np.real(((X * s) @ X.conj().T) * P.conj())
        G[np.diag_indices(len(G))] += .25 * np.concatenate([ew, ms])
        M = -.25 * np.real(((U * s) @ V.conj().T) * (U @ V.conj().T).conj())
        G[:n.nw, n.nw:] += M
        G[n.nw:, :n.nw] += M.T
        Hx += J.T @ G @ J - .5 * np.diag(ms @ f) + .5 * (f.T * ms) @ f
    m = len(ks)
    return g / m / 2, (Hx + Hx.T) / 2 / m / 2


def kelvin_box(m):
    """2 m^3 voxels of Kelvin's foam in a cube, as in v2_control.py"""
    a = 2 ** (1 / 3)
    p = np.array([[i, j, k] for i in range(m) for j in range(m) for k in range(m)], float)
    return fc.Foam(np.vstack([p, p + .5]) * a, m * a * np.eye(3), f'Kelvin, {2*m**3} voxels', reach=1)


def bends(m, us, grid=2):
    """how stiff the walls have to be by themselves so that no pattern of gaps in a box of 2 m^3 voxels runs away: for every u the least
    stiffness of a large wall, and for every stiffness of the large walls the least one of the small walls"""
    box = kelvin_box(m)
    n = Lumps(box)
    f = pieces(n)
    A = np.array([w.area for w in box.walls])
    big = A > A.mean()
    ks = even_grid(box, grid)
    ks = ks[:len(ks) // 2]
    cl = np.geomspace(.3, 3e5, 90)
    need, low = np.full((len(us), len(cl)), np.inf), []
    for i, u in enumerate(us):
        H = slopes(n, f, ks, u * (~big).astype(float))[1]
        ll, ss, sl = H[np.ix_(big, big)], H[np.ix_(~big, ~big)], H[np.ix_(~big, big)]
        w, v = np.linalg.eigh(ll)
        low.append(-w[0])
        b = sl @ v
        for j, c in enumerate(cl):
            if c > -w[0]:
                need[i, j] = -np.linalg.eigvalsh(ss - (b / (c + w)) @ b.T)[0]
    return cl, need, np.array(low)


def pull_left(x):
    """how much of light's pull is left if its field gets a length delta = x t into both voxels (the plasma law, Lifshitz's sum): over -pi^2/720 t^3"""
    kap = np.geomspace(1e-5, 40, 1500)
    mu = (np.arange(400) + .5) / 400
    k, m = kap[:, None], mu[None, :]
    km = np.sqrt(k ** 2 + 1 / x ** 2)
    eps = 1 + 1 / (x * k * m) ** 2
    te, tm = (k - km) / (k + km), (eps * k - km) / (eps * k + km)
    f = (np.log1p(-te ** 2 * np.exp(-2 * k)) + np.log1p(-tm ** 2 * np.exp(-2 * k))).mean(1) * kap ** 3
    return float((f[1:] + f[:-1]).sum() / 2 * np.log(kap[1] / kap[0]) / (4 * np.pi ** 2) / (-np.pi ** 2 / 720))


KINDS = {'one electron and light': dict(kinds=1., light=1.), 'all known matter and light': dict(kinds=22.5, light=1.),
         'all known matter, light, W, Z and gluons': dict(kinds=22.5, light=12.),
         'light only': dict(kinds=0., light=1.), 'no pull of light, no matter': dict(kinds=0., light=0.),
         'no pull of light, one electron': dict(kinds=1., light=0.), 'no pull of light, all known matter': dict(kinds=22.5, light=0.)}
SHARE = {'any': 1., 'thin': .3}


def stage(t0):
    """Kelvin's checkerboard with every pair of gaps: gives back state(gap opposite, gap alike, depths, waves), the two spacings and what there is to store"""
    foam = fc.kelvin()
    n = Lumps(foam)
    f = pieces(n)
    A = np.array([w.area for w in foam.walls])
    big = A > A.mean()
    Al, As, hl, hs = A[big][0], A[~big][0], n.h[big][0], n.h[~big][0]
    ks = even_grid(foam, 8)
    ks = ks[:len(ks) // 2]
    # the noise of light's long waves against u = ln(share alike / share opposite)
    us = np.linspace(-.4, 2.8, 33)
    tab = []
    small = (~big).astype(float)
    for u in us:
        g, H = slopes(n, f, ks, u * small)
        Hl, Hs, Hls = H[np.ix_(big, big)], H[np.ix_(~big, ~big)], H[np.ix_(big, ~big)]
        tab.append([noise(n, f, ks[::4], u * small), g[big].mean(), g[~big].mean(), Hl[0, 0] - Hl[0, 1], Hs[0, 0] - Hs[0, 1], Hl.sum(), Hs.sum(), Hls.sum()])
        assert np.ptp(g[big]) < 1e-9 and np.ptp(g[~big]) < 1e-9
    tab = np.array(tab)
    x = .7 * small
    e = 1e-3
    fd = (noise(n, f, ks[:40], x + e * small) - noise(n, f, ks[:40], x - e * small)) / 2 / e
    chk = abs(fd / slopes(n, f, ks[:40], x)[0][~big].sum() - 1)
    q = lambda u, j: np.interp(u, us, tab[:, j])
    print('noise table', round(time.time() - t0, 1), 's; slope against small steps', chk, flush=True)
    res = dict(areas=[Al, As], spacings=[hl, hs], slope_check=chk, noise=dict(u=us, table=tab))

    # every pattern of a box, not only the one that is the same in every voxel
    ub = np.linspace(-.4, 2.8, 17)
    from scipy.interpolate import RegularGridInterpolator
    walls_need = {}
    for m, gr in ((1, 3), (2, 2)):
        cl_, need, low = bends(m, ub, gr)
        walls_need[2 * m ** 3] = (RegularGridInterpolator((ub, np.log(cl_)), np.where(np.isfinite(need), need, 1e9), bounds_error=False, fill_value=1e9), low)
        print('box of', 2 * m ** 3, 'voxels: least stiffness of a large wall', np.round(low[[0, 2, 6, 10, 14]], 3), 'of a small one beside very stiff large ones', np.round(need[[0, 2, 6, 10, 14], -1], 3), round(time.time() - t0, 1), 's', flush=True)
    res['least_stiffness'] = {str(k): dict(u=ub, large=v[1], small_beside_very_stiff=v[0].values[:, -1]) for k, v in walls_need.items()}

    def state(tl, ts, M, **kw):
        """the one coupling (strength, reach) that lets both gaps rest at tl, ts, and whether that rest is a lowest place. Arrays go in."""
        u = np.log((ts / hs) / (tl / hl))
        gl, gs = q(u, 1), q(u, 2)
        w = lambda t, s, nu: walls(t, M, s, nu, **kw) if (kw['kinds'] or kw['light']) else 0 * t
        with np.errstate(all='ignore'):
            Rl = -w(tl, 1, 1) - gl / (R2 * Al * tl)                                     # J0/l e^(-tl/l)
            Rs = w(ts, -1, 1) + gs / (R2 * As * ts)
            l = (ts - tl) / np.log(Rl / Rs)
            J0 = Rl * l * np.exp(tl / l)
            ok = (Rl > Rs) & (Rs > 0) & (ts > tl) & (u < us[-1]) & (u > us[0]) & np.isfinite(J0)
            Jl, Js = J0 * np.exp(-tl / l), J0 * np.exp(-ts / l)
            # second derivatives in the log of each gap
            cl = R2 * Al * (tl ** 2 * (-Jl / l ** 2 + w(tl, 1, 2)) + tl * (Jl / l + w(tl, 1, 1)))
            cs = R2 * As * (ts ** 2 * (Js / l ** 2 + w(ts, -1, 2)) + ts * (-Js / l + w(ts, -1, 1)))
            p, r, o = cl + q(u, 5) / 4, cs + q(u, 6) / 3, q(u, 7) / np.sqrt(12)
            least = np.minimum(np.minimum(cl + q(u, 3), cs + q(u, 4)), (p + r) / 2 - np.sqrt((p - r) ** 2 / 4 + o ** 2))
            for need, low in walls_need.values():
                pts = np.stack([np.clip(u, -.4, 2.8), np.log(np.clip(cl, 1e-9, 2.9e5))], -1)
                least = np.minimum(least, np.where(cl > np.interp(u, ub, low), cs - need(pts), -1e9))
            gain = R2 * (4 * Al * Jl - 3 * As * Js)
            en = R2 * (4 * Al * (-Jl + w(tl, 1, 0)) + 3 * As * (Js + w(ts, -1, 0))) + q(u, 0) - q(0, 0)
            # the same gaps with other signs: what one wall wins or loses if its two voxels change from opposite to alike, or back
            to_alike, to_opposite = R2 * Al * (2 * Jl - w(tl, 1, 0) + w(tl, -1, 0)), R2 * As * (-2 * Js + w(ts, 1, 0) - w(ts, -1, 0))
            signs = dict(one_voxel_turned=8 * to_alike + 6 * to_opposite, all_alike=4 * to_alike, small_walls_opposite=2 * to_alike + 3 * to_opposite)
        return dict(held=ok & (least > 0), least_bend=least, l=l, J0=J0, u=u, gain=gain, energy=en, opposite_wall=R2 * (-Jl + w(tl, 1, 0)), alike_wall=R2 * (Js + w(ts, -1, 0)), **signs)
    return state, hl, hs, res


def rest():
    t0 = time.time()
    state, hl, hs, res = stage(t0)
    tls, tss = np.meshgrid(np.geomspace(.008, .95, 260), np.geomspace(.012, 1.2, 270), indexing='ij')
    kinds, share = KINDS, SHARE

    def look(M, most, kw, step=1):
        st = state(tls[::step, ::step], tss[::step, ::step], M, **kw)
        return st, st['held'] & (tls[::step, ::step] / hl < most) & (tss[::step, ::step] / hs < most)

    def faintest(kw, most, rounds=16, step=1):
        """the faintest voxel at which both kinds rest, by halving"""
        if not look(np.inf, most, kw, step)[1].any():
            return None
        lo, hi = .02, 2000.
        for _ in range(rounds):
            mid = np.sqrt(lo * hi)
            lo, hi = (lo, mid) if look(mid, most, kw, step)[1].any() else (mid, hi)
        return float(hi)
    # light's field may get into the voxels: then less of its pull is left
    res['weaker_pull_of_light'] = []
    for x in (.05, .1, .2, .5, 1., 2., 5., 10.):
        p = pull_left(x)
        res['weaker_pull_of_light'].append(dict(field_gets_in_by_gaps=x, pull_left=p, one_electron={k: faintest(dict(kinds=1., light=p), v, 12, 2) for k, v in share.items()},
                                                all_known_waves={k: faintest(dict(kinds=22.5, light=12 * p), v, 12, 2) for k, v in share.items()}))
        print(res['weaker_pull_of_light'][-1], round(time.time() - t0, 1), 's', flush=True)
    print('no way in:', pull_left(1e-4))
    for name, kw in kinds.items():
        rows, edge = [], {key: faintest(kw, most) for key, most in share.items()}
        for M in (.2, 1., 3., 6., 12., 25., 40., 60., 100., 200., 1000., np.inf):
            r = dict(depths_across=M)
            for key, most in share.items():
                st, h = look(M, most, kw)
                if h.any():
                    i = np.unravel_index(np.where(h, st['gain'], np.inf).argmin(), h.shape)
                    pick = lambda x: float(x[i])
                    r[key] = dict(least_gain=pick(st['gain']), opposite=pick(tls), alike=pick(tss), reach=pick(st['l']), strength=pick(st['J0']), energy=pick(st['energy']),
                                  opposite_wall=pick(st['opposite_wall']), alike_wall=pick(st['alike_wall']),
                                  share_ratio=pick(np.exp(st['u'])), opposite_from_to=[float(tls[h].min()), float(tls[h].max())],
                                  alike_from_to=[float(tss[h].min()), float(tss[h].max())], share_ratio_from_to=[float(np.exp(st['u'][h].min())), float(np.exp(st['u'][h].max()))],
                                  energy_from_to=[float(st['energy'][h].min()), float(st['energy'][h].max())])
            rows.append(r)
        res[name] = dict(faintest_voxel_in_depths=edge, rows=rows)
        print(name, edge)
        for r in rows:
            print('  ', r['depths_across'], *[(k, {a: float(f'{b:.3g}') for a, b in v.items() if not isinstance(b, list)}) for k, v in r.items() if isinstance(v, dict)])
        print(round(time.time() - t0, 1), 's', flush=True)

    # a box of 2 voxels with 4^3 wave numbers, every wall free: from gaps that are off by up to 10 per cent, always downhill, back to the same rest
    box = kelvin_box(1)
    m = Lumps(box)
    fm = pieces(m)
    Ab = np.array([w.area for w in box.walls])
    bg = Ab > Ab.mean()
    kb = even_grid(box, 4)
    kb = kb[:len(kb) // 2]
    M, kw = 100., kinds['one electron and light']
    st = next(r for r in res['one electron and light']['rows'] if r['depths_across'] == M)['thin']
    tl, ts, l, J0 = st['opposite'], st['alike'], st['reach'], st['strength'] * 1.1
    sg = np.where(bg, 1., -1.)

    def push(x):
        t = np.exp(x) * m.h
        J = J0 * np.exp(-t / l)
        d1 = sg * J / l + np.where(bg, walls(t, M, 1, 1, **kw), walls(t, M, -1, 1, **kw))
        d2 = -sg * J / l ** 2 + np.where(bg, walls(t, M, 1, 2, **kw), walls(t, M, -1, 2, **kw))
        g, H = slopes(m, fm, kb, x)                                                     # per box: the noise of all waves of the box
        return R2 * Ab * t * d1 + g, np.diag(R2 * Ab * (t ** 2 * d2 + t * d1)) + H
    x0 = np.log(np.where(bg, tl, ts) / m.h)
    ends = []
    for seed in (None, 1, 2):
        x = x0 + (0 if seed is None else np.random.default_rng(seed).uniform(-.1, .1, m.nw))
        for _ in range(60):
            g, H = push(x)
            w, v = np.linalg.eigh(H)
            step = v @ ((v.T @ g) / np.maximum(abs(w), .3))                               # downhill whatever the bend
            x = x - step * min(1, .03 / abs(step).max())
            if abs(step).max() < 1e-11:
                break
        g, H = push(x)
        t = np.exp(x) * m.h
        ends.append(dict(seed=seed, voxels=m.nv, walls=m.nw, left_over_push=float(abs(g).max()), least_bend=float(np.linalg.eigvalsh(H)[0]), opposite=[float(t[bg].min()), float(t[bg].max())],
                         alike=[float(t[~bg].min()), float(t[~bg].max())]))
        print(ends[-1], round(time.time() - t0, 1), 's', flush=True)
    res['box'] = dict(depths_across=M, reach=l, strength=J0, ends=ends)
    save('gap_rest', res)


def best_pattern(foam):
    """the signs with the most area between opposites, by going through all patterns (the first voxel is plus)"""
    N = foam.N
    W = np.zeros((N, N))
    for w in foam.walls:
        if w.a[0] != w.b[0]:
            W[w.a[0], w.b[0]] += w.area
            W[w.b[0], w.a[0]] += w.area
    best = (-1, None)
    m = N - 1
    for lo in range(0, 2 ** m, 2 ** 17):
        i = np.arange(lo, min(lo + 2 ** 17, 2 ** m), dtype=np.int64)
        s = np.ones((len(i), N), np.float32)
        s[:, 1:] -= 2 * ((i[:, None] >> np.arange(m)) & 1).astype(np.float32)
        cut = (W.sum() - np.einsum('pi,pi->p', s @ W.astype(np.float32), s)) / 4
        j = int(cut.argmax())
        if cut[j] > best[0]:
            best = (float(cut[j]), s[j].astype(int))
    return best[1]


def nets(foam, s, sign):
    """how many separate nets the voxels of one sign make when the walls between alikes are shut, and which of them run on through the box
    in all three directions"""
    parent, off = list(range(foam.N)), np.zeros((foam.N, 3), int)
    loops = {}

    def root(i):
        o = np.zeros(3, int)
        while parent[i] != i:
            o += off[i]
            i = parent[i]
        return i, o
    for w in foam.walls:
        i, j = w.a[0], w.b[0]
        if s[i] == sign and s[j] == sign:
            (ri, oi), (rj, oj) = root(i), root(j)
            T = np.subtract(w.b[1], w.a[1])                                             # j sits T boxes on from i
            if ri != rj:
                parent[rj] = ri
                off[rj] = oi + T - oj
            else:
                loops.setdefault(ri, []).append(oi + T - oj)
    full = {}
    for r, v in loops.items():
        full.setdefault(root(r)[0], []).extend(v)
    roots = {root(i)[0] for i in range(foam.N) if s[i] == sign}
    return len(roots), sum(bool(r in full and np.linalg.matrix_rank(np.array(full[r])) == 3) for r in roots)


def foams():
    """Kelvin's in a box of 16, Weaire and Phelan's, and without order: three thrown, three evened, 20 voxels each"""
    return [kelvin_box(2), fc.weaire_phelan()] + [fc.disordered(s, 20) for s in (1, 2, 3)] + [fc.disordered(s, 20, 3) for s in (1, 2, 3)]


def pattern():
    t0 = time.time()
    res = []
    for foam in foams():
        s = best_pattern(foam)
        A, h = np.array([w.area for w in foam.walls]), np.array([w.h for w in foam.walls])
        opp = np.array([s[w.a[0]] != s[w.b[0]] for w in foam.walls])
        n = Lumps(foam)
        flips = np.array([sum(opp[n.c[n.r == j]]) for j in range(n.ns)])
        # stiff voxels: every voxel moves as a whole, and the box may stretch; a wall's gap opens by what the two do along its normal
        R = np.zeros((len(A), 3 * foam.N + 6))
        for i, w in enumerate(foam.walls):
            R[i, 3 * w.a[0]:3 * w.a[0] + 3] -= w.n
            R[i, 3 * w.b[0]:3 * w.b[0] + 3] += w.n
            nn = w.h * np.outer(w.n, w.n)
            R[i, -6:] = nn[0, 0], nn[1, 1], nn[2, 2], 2 * nn[1, 2], 2 * nn[0, 2], 2 * nn[0, 1]
        # voxel pulls: a shift inside a stretched box is counted from the box's own stretch, so R's columns are free of each other
        hold, let = (R[opp].T * A[opp]) @ R[opp], (R[~opp].T * A[~opp]) @ R[~opp]
        w0, v0 = np.linalg.eigh(hold)
        soft = v0[:, w0 < 1e-9 * w0[-1]]
        free = int(soft.shape[1]) - 3                                                   # less the shift of everything
        push_on_soft = np.linalg.eigvalsh(soft.T @ let @ soft)[::-1]
        stiff = v0[:, w0 >= 1e-9 * w0[-1]]
        if free == 0:                                                                   # how strong the alike walls' push may get
            m = stiff / np.sqrt(w0[w0 >= 1e-9 * w0[-1]])
            most = float(1 / np.linalg.eigvalsh(m.T @ let @ m)[-1])
        else:
            most = 0.
        stretch = None
        if foam.N == 16:                                                                # Kelvin's: is a stretch along an axis one of the soft ways?
            e = np.zeros(R.shape[1])
            e[-6:-3] = 1, -.5, -.5
            stretch = dict(opposite_walls_feel=float(abs(R[opp] @ e).max()), alike_walls_feel=float(abs(R[~opp] @ e).max()))
        res.append(dict(foam=foam.name, voxels=foam.N, walls=len(A), alike_walls=int((~opp).sum()), alike_share=float((~opp).mean()), alike_share_of_area=float(A[~opp].sum() / A.sum()),
                        plus=int((s > 0).sum()), seams=n.ns, opposite_walls_round_a_seam={str(k): int((flips == k).sum()) for k in range(4)},
                        walls_each_by_itself_running_away=int((~opp).sum()), stiff_voxels=dict(ways=3 * foam.N + 3, ways_no_opposite_wall_resists=free,
                        of_them_pushed_by_alike_walls=int((push_on_soft > 1e-9).sum()), most_push_over_hold=most, stretch=stretch)))
        r = res[-1]
        print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()}, round(time.time() - t0, 1), 's', flush=True)
        assert flips.max() <= 2 and not (flips == 1).any()
    save('gap_pattern', res)


def shut():
    """light with one kind of wall shut: the voxels on its two sides are one conductor, and it holds no flux"""
    t0 = time.time()
    res = []
    for foam in foams():
        n = Lumps(foam)
        s = best_pattern(foam)
        opp = np.array([s[w.a[0]] != s[w.b[0]] for w in foam.walls])
        f = pieces(n)
        row = dict(foam=foam.name, voxels=foam.N)
        for name, open_ in (('all open', np.ones(n.nw, bool)), ('alike shut', opp), ('opposite shut', ~opp)):
            keep = np.array([open_[n.c[n.r == j]].any() for j in range(n.ns)])
            L = n.L[keep] * np.maximum((f[keep] * open_).sum(1), .1)
            got = {}
            for d in ((1, 0, 0), (1, 1, 1) / np.sqrt(3), (.36, .48, .8)):
                beats = []
                for q in (2e-3, 1e-3):
                    B = n.D1(q * np.array(d))[keep][:, open_] / np.sqrt(n.C[open_])[None, :] / np.sqrt(L)[:, None]
                    beats.append(np.sort(np.linalg.svd(B, compute_uv=False)))
                a, b = beats
                move = (a > 1e-9) & (abs(a / np.maximum(b, 1e-30) - 2) < .02)
                got[str(np.round(d, 2).tolist())] = dict(from_0_Hz=int(move.sum()), speeds=(a[move] / 2e-3).tolist(), next_beat=float(b[(b > 1e-9) & ~move].min()) if ((b > 1e-9) & ~move).any() else None)
            row[name] = got
        row['nets_when_alike_shut'] = dict(plus=nets(foam, s, 1), minus=nets(foam, s, -1))
        res.append(row)
        print(foam.name, 'nets (all, running on through the box): plus', row['nets_when_alike_shut']['plus'], 'minus', row['nets_when_alike_shut']['minus'],
              {k: [(v['from_0_Hz'], np.round(v['speeds'], 3).tolist()) for v in row[k].values()] for k in ('all open', 'alike shut', 'opposite shut')}, round(time.time() - t0, 1), 's', flush=True)
    save('gap_shut', res)


def sill():
    """added after: how high the sill is that one wall has to cross from its rest to shut, all other walls held, light's long waves counted in"""
    t0 = time.time()
    r = load('gap_rest')
    box = kelvin_box(1)
    n = Lumps(box)
    f = pieces(n)
    A = np.array([w.area for w in box.walls])
    big = A > A.mean()
    ks = even_grid(box, 4)
    ks = ks[:len(ks) // 2]
    kinds = {'one electron and light': dict(kinds=1., light=1.), 'all known matter, light, W, Z and gluons': dict(kinds=22.5, light=12.)}
    res = []
    for name, kw in kinds.items():
        st = next(q for q in r[name]['rows'] if q['depths_across'] == 100.)['thin']
        for times in (1.1, 1.5, 2., 3.):
            l, J0 = st['reach'], st['strength'] * times
            # the rest of the whole foam at this strength, always downhill
            x = np.log(np.where(big, st['opposite'], st['alike']) / n.h)
            sg = np.where(big, 1., -1.)

            def push(x):
                t = np.exp(x) * n.h
                J = J0 * np.exp(-t / l)
                d1 = sg * J / l + np.where(big, walls(t, 100., 1, 1, **kw), walls(t, 100., -1, 1, **kw))
                d2 = -sg * J / l ** 2 + np.where(big, walls(t, 100., 1, 2, **kw), walls(t, 100., -1, 2, **kw))
                g, H = slopes(n, f, ks, x)
                return R2 * A * t * d1 + g, np.diag(R2 * A * (t ** 2 * d2 + t * d1)) + H
            for _ in range(200):
                g, H = push(x)
                w, v = np.linalg.eigh(H)
                step = v @ ((v.T @ g) / np.maximum(abs(w), .3))
                x = x - step * min(1, .05 / abs(step).max())
                if abs(step).max() < 1e-10:
                    break
            t = np.exp(x) * n.h
            row = dict(waves=name, times_least=times, opposite=float(t[big].mean()), alike=float(t[~big].mean()), least_bend=float(w[0]))
            for which, i in (('opposite', int(np.nonzero(big)[0][0])), ('alike', int(np.nonzero(~big)[0][0]))):
                sign = 1 if which == 'opposite' else -1
                go = np.linspace(0, -3.5, 141)
                en = []
                for y in go:
                    z = x.copy()
                    z[i] += y
                    tt = np.exp(z[i]) * n.h[i]
                    en.append(R2 * A[i] * (-sign * J0 * np.exp(-tt / l) + float(walls(tt, 100., sign, 0, **kw))) + noise(n, f, ks, z))
                en = np.array(en) - en[0]
                k = int(en.argmax())
                row[which + '_sill'] = float(en[k])
                row[which + '_sill_at_gap'] = float(np.exp(x[i] + go[k]) * n.h[i])
            res.append(row)
            print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in row.items()}, round(time.time() - t0, 1), 's', flush=True)
    save('gap_sill', res)


def signs():
    """added after: does the coupling that lets both gaps rest also keep the signs? At the same gaps: one voxel turned, all voxels alike, and the
    other checkerboard, in which the small walls are the opposite ones. With couplings between neighbors over large and small walls only, no fourth
    pattern on Kelvin's foam can lie lower than all of these. A pattern stays if each of the three costs energy."""
    t0 = time.time()
    state, hl, hs, _ = stage(t0)
    tls, tss = np.meshgrid(np.geomspace(.008, .95, 260), np.geomspace(.012, 1.2, 270), indexing='ij')
    ways = ('one_voxel_turned', 'all_alike', 'small_walls_opposite')

    def look(M, most, kw, step=1):
        st = state(tls[::step, ::step], tss[::step, ::step], M, **kw)
        h = st['held'] & (tls[::step, ::step] / hl < most) & (tss[::step, ::step] / hs < most)
        with np.errstate(invalid='ignore'):
            return st, h, h & (np.minimum.reduce([st[k] for k in ways]) > 0)

    def faintest(kw, most, which, rounds=14):
        if not look(np.inf, most, kw)[which].any():
            return None
        lo, hi = .02, 2000.
        for _ in range(rounds):
            mid = np.sqrt(lo * hi)
            lo, hi = (lo, mid) if look(mid, most, kw)[which].any() else (mid, hi)
        return float(hi)
    res = {}
    for name in ('one electron and light', 'all known matter and light', 'all known matter, light, W, Z and gluons'):
        kw = KINDS[name]
        res[name] = dict(faintest_voxel_in_depths={k: dict(gaps_rest=faintest(kw, v, 1), signs_stay_too=faintest(kw, v, 2)) for k, v in SHARE.items()}, rows=[])
        for M in (3., 6., 12., 25., 40., 60., 100., 200., 1000., np.inf):
            row = dict(depths_across=M)
            for key, most in SHARE.items():
                st, h, both = look(M, most, kw)
                if not h.any():
                    continue
                i = np.unravel_index(np.where(h, st['gain'], np.inf).argmin(), h.shape)
                row[key] = dict(gaps_rest=dict(least_gain=float(st['gain'][i]), **{k: float(st[k][i]) for k in ways}))
                if both.any():
                    j = np.unravel_index(np.where(both, st['gain'], np.inf).argmin(), h.shape)
                    row[key]['signs_stay_too'] = dict(least_gain=float(st['gain'][j]), opposite=float(tls[j]), alike=float(tss[j]), share_ratio=float(np.exp(st['u'][j])),
                                                      share_ratio_from_to=[float(np.exp(st['u'][both].min())), float(np.exp(st['u'][both].max()))], energy=float(st['energy'][j]))
            res[name]['rows'].append(row)
        print(name, res[name]['faintest_voxel_in_depths'])
        for r in res[name]['rows']:
            print('  ', r['depths_across'], *[(k, {a: ({x: (round(y, 2) if isinstance(y, float) else np.round(y, 2).tolist()) for x, y in b.items()}) for a, b in v.items()}) for k, v in r.items() if isinstance(v, dict)])
        print(round(time.time() - t0, 1), 's', flush=True)
    save('gap_signs', res)


if __name__ == '__main__':
    {'rest': rest, 'pattern': pattern, 'shut': shut, 'sill': sill, 'signs': signs}[sys.argv[1]]()
