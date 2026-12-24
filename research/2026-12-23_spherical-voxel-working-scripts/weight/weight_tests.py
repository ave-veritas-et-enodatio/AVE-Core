"""The weight of a one-voxel lock, and whether a (2,3) could take it away: the fixed lines Q73 to Q81.
Usage: weight_tests.py <folder holding cp_bloch.py> <hands_tests.py> <link_tests.py> <linkage_tests.py> <out json> sums | block | cone | line:<turns> [folder of align_defs.py and neutral_tests.py]
Levels of fixed matrices, sums over them, curvatures of levels, arithmetic. Nothing is stepped in time or relaxed."""
import os, sys, json, itertools
JOB = sys.argv[6]; OUTW = sys.argv[5]; import numpy as np
HB, CC, ME, D, E0_, EE, GN = 1.054571817e-34, 299792458.0, 9.1093837139e-31, 5e-28, 8.8541878188e-12, 1.602176634e-19, 6.67430e-11; MC2 = ME * CC * CC; LAM = HB / (ME * CC); HOP = np.sqrt(3) / 2 * HB * CC / D / MC2
def done(r): json.dump(r, open(OUTW, "w"), indent=1, default=float); print(json.dumps(r, default=float)); sys.exit()
if JOB == "sums":
    r = dict(hop_in_electrons=HOP); lock = np.array([1.30, 1.41]) * HOP; r["lock"] = lock.tolist()
    # Q74: what could pay (a lone charge's whole field, 0.224 e^2/C with C = (4/sqrt 3) eps0 d; the caught charge's level; gravity at the coarsest grain)
    field = 0.224 * EE ** 2 / (4 / np.sqrt(3) * E0_ * D) / MC2; grav = GN * (lock[1] * ME) ** 2 / D / MC2; r["pay"] = dict(caught_charge=1.5, field=field, gravity=grav, together=1.5 + field + grav, share=(1.5 + field + grav) / lock[0])
    r["tune"] = dict(one_part_in=lock.tolist(), kT_300K_over_electron=1.380649e-23 * 300 / MC2)                                                                        # Q75
    # Q76: a lump passing between touching voxels of the four-port net with strength s: least level -s |f(k)|, f = sum over the four ports
    P = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3); lev = lambda k: -abs(np.exp(1j * P @ k).sum()); h = 1e-3; cur = [(lev(h * u) + lev(-h * u) - 2 * lev(0 * u)) / h ** 2 for u in (np.array([1, 0, 0.]), np.array([1, 1, 0]) / np.sqrt(2), np.array([1, 1, 1]) / np.sqrt(3))]
    M = [HB ** 2 / (c * HOP * MC2 * D ** 2) / ME for c in cur]; r["lump"] = dict(curvature_in_strength_d2=cur, inertia_in_electrons_at_one_hop=M, hops_for_one_electron=M[0])
    g = np.array([1.30, 1.41]) * np.sqrt(3) / 2; r["grain"] = dict(in_electron_lengths=g.tolist(), over_fast_electron_bound=(g * LAM / 6e-18).tolist(), over_light_bound=(g * LAM / 5e-28).tolist())                                                                                            # Q78
    S = [n for n in itertools.product(range(-6, 7), repeat=4) if sum(n) == 0 and any(n)]; sq = lambda n: sum(a * a for a in n); full = [n for n in S if all(n)]; m = min(map(sq, full)); w = [n for n in full if 2 in n and 3 in n]; mw = min(map(sq, w)); w3 = [n for n in S if 2 in n and 3 in n and all(a % 3 for a in n)]
    r["turns"] = dict(cheapest_shutting_all=m, cheapest_with_2_and_3=mw, ratio=mw / m, sets=sorted({tuple(sorted(n)) for n in w if sq(n) == mw}), least_of_any=min(map(sq, S)), sets_with_2_and_3_shut_on_three_places=len(w3))                                                          # Q80
    r["tighter_grain"] = dict(lock_at_3p5e_29=(lock * D / 3.5e-29).tolist()); x = np.array([1e-4, 1e-3, 1e-2]); V_ = 8 * x / np.sqrt(3); r["electron_positron_split"] = dict(exact=(((2 - np.sqrt(4 - V_)) / (V_ / 4) - 1) / x).tolist(), formula=1 / (2 * np.sqrt(3)))
    done(r)
if JOB.startswith("line"):
    import scipy.sparse as sp, scipy.sparse.linalg as sla
    n = int(JOB.split(":")[1]); L = 64; dl = 0.3; EDGE = 2 * dl
    def th1(z, q=np.exp(-np.pi)): return 2 * sum((-1) ** k * q ** ((k + .5) ** 2) * np.sin((2 * k + 1) * z) for k in range(6))
    X, Y = np.meshgrid(np.arange(L), np.arange(L), indexing="ij"); z = np.pi * (X + 1j * Y) / L; z1 = np.pi * (L / 4 + .5 + 1j * (L / 2 + .5)) / L; z2 = z1 + np.pi / 2; ph0 = n * (np.angle(th1(z - z1)) - np.angle(th1(z - z2)) + np.pi * Y / L * 1.0)
    wrap = lambda a: (a + np.pi) % (2 * np.pi) - np.pi; ed = max(abs(wrap(np.roll(ph0, -1, 0) - ph0)[-1]).max(), abs(wrap(np.roll(ph0, -1, 1) - ph0)[:, -1]).max())     # the pattern must join itself across the far sides
    def turns():
        c = wrap(np.roll(ph0, -1, 0) - ph0); d = wrap(np.roll(ph0, -1, 1) - ph0); f = np.rint((c + np.roll(d, -1, 0) - np.roll(c, -1, 1) - d) / 2 / np.pi).astype(int); return sorted(f[f != 0].tolist())
    def H(ph, third=0.0, how="level", tilt=0.0):
        ux, uy = dl * np.cos(tilt) * np.cos(ph), dl * np.cos(tilt) * np.sin(ph); u3 = dl * np.sin(tilt) + third * dl; i = lambda x, y, l: ((x % L) * L + y % L) * 2 + l; R_, C_, A_ = [], [], []
        for l in (0, 1):
            sg = 1
            R_ += [i(X, Y, l)] * 2; C_ += [i(X + 1, Y, l), i(X, Y + 1, l)]; A_ += [1 + (-1.) ** X * ux, (-1.) ** X * (1 + (-1.) ** Y * uy)]
        s = (-1.) ** (X + Y); dz = u3 if how == "hop" else 0.0; R_.append(i(X, Y, 0)); C_.append(i(X, Y, 1)); A_.append(s * ((1 + dz) - (1 - dz)))                    # a quarter turn a layer: the meeting along the line
        A = sp.coo_matrix((np.concatenate([a.ravel() for a in A_]), (np.concatenate([a.ravel() for a in R_]), np.concatenate([a.ravel() for a in C_]))), shape=(2 * L * L,) * 2).tocsr(); A = A + A.T
        if how == "level": A = A + sp.diags(np.stack([2 * u3 * s, -2 * u3 * s], -1).ravel())
        return A.tocsc()
    def near(A, k): return np.sort(sla.eigsh(A, k=k, sigma=1.234e-3, return_eigenvectors=False))
    k = 4 * n + 8; r = dict(turns=n, side=L, edge=EDGE, worst_step_across_the_far_sides=float(ed), whole_turns_found=turns(), edge_checked=float(abs(near(H(np.zeros((L, L)) + .7), 4)).min()))
    e = near(H(ph0), k); r["two_parts"] = dict(levels_over_edge=(e / EDGE).tolist(), within_a_tenth=int((abs(e) < .1 * EDGE).sum()), per_line=int((abs(e) < .1 * EDGE).sum()) / 2)
    for how in ("level", "hop"):
        e = near(H(ph0, .1, how), k); w = np.sort(abs(e))[:4 * n] / EDGE; r["third_part_" + how] = dict(levels_over_edge=(e / EDGE).tolist(), the_4n_least=[float(w.min()), float(w.max())])
    r["turned_out_of_the_plane"] = {str(t): float(abs(near(H(ph0, 0, "level", np.radians(t)), 4)).min() / EDGE) for t in (0, 15, 30, 45, 60, 75, 90)}
    done(r)
_t = open(os.path.join(sys.argv[7], "neutral_tests.py")).read(); exec(compile(_t[:_t.index('if PART == "level":')], "neutral_definitions", "exec"), globals())
if JOB == "cone":
    r = {}
    for m in (0.1, 0.05, 0.025):
        V = ripple_for(m); w = lambda q: np.linalg.eigvalsh(bigH(np.array([K0 + q]), V)[0]); e0 = w(np.zeros(3)); lo, hi = edges_fast(V); up, dn = int(np.argmin(abs(e0 - hi))), int(np.argmin(abs(e0 - lo))); rest = (hi - lo) / 2; h = .05 * rest / SP; rows = []
        up = [i for i in range(len(e0)) if abs(e0[i] - hi) < 1e-7]; dn = [i for i in range(len(e0)) if abs(e0[i] - lo) < 1e-7]
        for u in (np.array([1, 0, 0.]), np.array([1, 1, 0]) / np.sqrt(2), np.array([1, 1, 1]) / np.sqrt(3)):
            a, b = w(h * u), w(-h * u); cu = (a[up].mean() + b[up].mean() - 2 * e0[up].mean()) / h ** 2; cd = -(a[dn].mean() + b[dn].mean() - 2 * e0[dn].mean()) / h ** 2; rows.append(dict(electron=float(SP ** 2 / cu / rest), positron=float(SP ** 2 / cd / rest)))
        r[str(m)] = dict(rest_rate=float(rest), edge_at_the_meeting=[float(abs(e0 - hi).min()), float(abs(e0 - lo).min())], alike=[len(up), len(dn)], inertia_over_rest_energy=rows)
    done(r)
if JOB == "block":
    n = 4; cells = list(itertools.product(range(n), repeat=3)); N = n0 * len(cells); iA = np.linalg.inv(net2.A); H = np.zeros((N, N)); NB = [[(int(net2.hB[i]), net2.hT[i], sg[i]) for i in range(len(sg)) if net2.hS[i] == a] for a in range(n0)]
    def site(b, T): c = np.rint(np.asarray(T) @ iA).astype(int); w = sum(int(x // n) for x in c); return ((c[0] % n) * n + c[1] % n) * n * n0 + (c[2] % n) * n0 + b, (-1) ** w
    for ic, c in enumerate(cells):
        for a in range(n0):
            for b, T, s in NB[a]: j, sgn = site(b, np.array(c) @ net2.A + T); H[ic * n0 + a, j] += s * sgn
    assert np.allclose(H, H.T) and np.allclose(abs(H).sum(1), 4); r = dict(voxels=N); rng_ = np.random.default_rng(3); V = ripple_for(0.1)
    def cost(h, a): c = h.copy(); d_ = c[a, a]; c[a, :] = 0; c[:, a] = 0; c[a, a] = d_; return 2 * np.cumsum(np.linalg.eigvalsh(c)), 2 * np.cumsum(np.linalg.eigvalsh(h))
    for name, h in (("plain", H), ("with_ripple", H + V * np.diag(np.tile(RIP, len(cells))))):
        for a in range(4): x, y = cost(h, a); d_ = x - y; q = N // 4; r["%s_%d" % (name, a)] = dict(least=float(d_[:-1].min()), at_filling=int(d_[:-1].argmin()) + 1, at_quarter=float(d_[q - 1]), at_half=float(d_[N // 2 - 1]), greatest=float(d_.max()), whole_sea=float(d_[-1]))
    ex = []
    for t in range(6): p = np.triu(np.exp(1j * rng_.uniform(-np.pi, np.pi, (N, N)))); h = np.where(H != 0, H * (p + np.conj(np.triu(p, 1)).T), 0) ; h = (h + h.conj().T) / 2 + np.diag(rng_.normal(0, rng_.choice([0, 1, 3]), N)); x, y = cost(h, int(rng_.integers(N))); ex.append(float((x - y)[:-1].min()))
    r["added_random_backgrounds_least"] = ex; done(r)
