"""Fixed lines Q46 to Q53: one port locked to one neighbor at the electron's own level, and an uneven drive.
Usage: neutral_tests.py <folder holding cp_bloch.py> <hands_tests.py> <link_tests.py> <linkage_tests.py> <out json> level | catch | count | light <folder of align_defs.py>
One part of the two-part unit is worked: in the voxels' own frames each hop is a plain sign, so each level is there twice. Nothing is stepped in time or relaxed."""
import os, sys
exec(compile(open(os.path.join(sys.argv[7], "align_defs.py")).read(), "align_defs", "exec"), globals())
from scipy.optimize import minimize
PART = sys.argv[6]; net2, offs2, sg, nk, L6 = lay_sign(dia, (1, 1, 1, 1)); n0 = net2.n; Md = Hops(n0, net2.hS, net2.hB, sg, net2.hT); K0 = np.array([np.pi / (2 * np.linalg.norm(net2.A[0]) / 2 * np.sqrt(2) / 1)] * 3) * 0 + 0.6801747615878316
RIP = np.array([(-1.0) ** int(np.sum(offs2[i // 2])) for i in range(n0)]); EVEN = np.array([(-1.0) ** (i % 2) for i in range(n0)]); lev = lambda k, V, p: np.linalg.eigvalsh(Md(k) + V * np.diag(p)); SP = 2 / np.sqrt(3)
def grid(n, sh=0.5): f = (np.arange(n) + sh) / n; return np.array(list(itertools.product(f, f, f))) @ net2.G
def bigH(K, V): m = np.zeros((len(K), n0, n0), complex); ph = np.exp(1j * K @ Md.disp.T); [np.add.at(m, (slice(None), r, c), a * ph[:, i]) for i, (r, c, a) in enumerate(zip(Md.rows, Md.cols, Md.amps))]; m[:, range(n0), range(n0)] += V * RIP; return m
def edges(V, p=RIP):
    lo = min((minimize(lambda k: -lev(k, V, p)[3], K0 + d, method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-13)).fun for d in np.random.default_rng(3).normal(0, 0.05, (6, 3)))); hi = min((minimize(lambda k: lev(k, V, p)[4], K0 + d, method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-13)).fun for d in np.random.default_rng(4).normal(0, 0.05, (6, 3)))); return -lo, hi
def ripple_for(m):
    a, b = 0.0, 8 * m
    for _ in range(40): c = (a + b) / 2; e = edges_fast(c); a, b = (c, b) if (e[1] - e[0]) / 2 < m else (a, c)
    return (a + b) / 2
def edges_fast(V): l = lev(K0, V, RIP); return l[3], l[4]
if PART == "level":
    l0 = lev(K0, 0, RIP); sp_ = [float((lev(K0 + 1e-4 * np.array(u) / np.linalg.norm(u), 0, RIP)[4:8] - l0[4:8]).mean() / 1e-4) for u in ((1, 0, 0), (1, 1, 0), (1, 2, 3))]; G_ = np.linalg.eigvalsh(bigH(grid(24), 0.0)); full_ = float((G_ < -2 + 1e-9).mean()); ev, rp = edges(0.2, EVEN), edges(0.2); ef = edges_fast(0.2)
    k2 = np.array([0.37, -0.21, 0.55]); FRk = FR; two = np.zeros((16, 2, 16, 2), complex)
    for i in range(16):
        for (b, T, v) in D2.nb[i]: two[b, :, i, :] += lifts((FR[b] @ FR[i].T)[None])[0][0] * np.exp(1j * k2 @ (np.array(T) @ D2.A))
    tw = np.linalg.eigvalsh(two.reshape(32, 32)); same = min(np.abs(tw[::2] - np.linalg.eigvalsh(Md(-k2 + 0.5 * np.array(s) @ net2.G))).max() + np.abs(tw[::2] - tw[1::2]).max() for s in itertools.product((0, 1), repeat=3))
    res["Q46"] = dict(meeting=[float(x) for x in l0[:8]], speeds=sp_, share_of_levels_below=full_, even_ripple_gap=float(ev[1] - ev[0]), diagonal_ripple_gap=float(rp[1] - rp[0]), least_gap_is_at_the_meeting=float(abs((rp[1] - rp[0]) - (ef[1] - ef[0]))), two_part_levels_are_these_twice=float(same), holds=bool(np.abs(l0[:8] + 2).max() < 1e-9 and all(abs(s / SP - 1) < 0.01 for s in sp_) and abs(full_ - 0.25) < 1e-6 and ev[1] - ev[0] < 1e-6 and rp[1] - rp[0] > 0.01)); log("Q46", res["Q46"])
    z = lambda s: complex(0, s); rows = []; a = np.array([1.0, 0.3, -0.45]); S = a.sum()
    for w in (1e-3, 1e-6): V4 = 2 * S / (4 + z(w)); V3 = 2 * S / (3 + z(w)); P = np.linalg.solve(np.array([[3 + z(w) + 1e12, -1e12], [-1e12, 3 + z(w) + 1e12]]), np.array([2 * S, 0])); rows.append(dict(rate_times_CZ=w, fourth_open_wave_over_sum=abs(V4) / S, store_over_fourth=abs(z(w) * V4) / abs(V4), swing_shut_over_open=abs(V3) / abs(V4), power_in=float((a ** 2).sum()), power_out_shut=float((abs(V3 - a) ** 2).sum()), power_out_open=float((abs(V4 - a) ** 2).sum() + abs(V4) ** 2), tied_each_of_the_neighbours_three_over_sum=abs(P[1]) / S, power_out_tied=float((abs(P[0] - a) ** 2).sum() + 3 * abs(P[1]) ** 2)))
    cz = 5e-28 / 3.8615926744e-13; r = rows[-1]; res["Q53"] = dict(rows=rows, rate_times_CZ_at_the_electrons_rate=cz, holds=bool(cz < 1e-14 and abs(r["fourth_open_wave_over_sum"] - 0.5) < 1e-6 and abs(r["store_over_fourth"] / 1e-6 - 1) < 1e-6 and abs(r["swing_shut_over_open"] - 4 / 3) < 1e-6 and abs(r["tied_each_of_the_neighbours_three_over_sum"] - 1 / 3) < 1e-5 and all(abs(r[k] - r["power_in"]) < 1e-5 for k in ("power_out_shut", "power_out_open", "power_out_tied")))); log("Q53", res["Q53"])
if PART == "catch":
    out_ = {}; NK = {0.1: 32, 0.05: 48, 0.025: 64}
    def green(V, Es, n):
        K = grid(n); acc = {e: np.zeros((len(net2.edges), 2, 2), complex) for e in Es}; full16 = {e: np.zeros((n0, n0, 1), complex) for e in Es}; sa = np.array([e[0] for e in net2.edges]); sb = np.array([e[1] for e in net2.edges]); dv = np.array([np.array(e[2]) @ net2.A for e in net2.edges])
        K = K[K @ net2.A[0] < np.pi]
        for q in np.array_split(K, max(1, len(K) // 8000)):
            w, U = np.linalg.eigh(bigH(q, V)); ph = np.exp(1j * q @ dv.T)
            for e in Es: g = np.einsum("kim,km,kjm->kij", U, 1 / (e - w), U.conj()); acc[e][:, 0, 0] += g[:, sa, sa].sum(0); acc[e][:, 1, 1] += g[:, sb, sb].sum(0); x = (g[:, sa, sb] * ph.conj()); acc[e][:, 0, 1] += x.sum(0)
        for e in Es: acc[e] = (acc[e] / len(K)).real; acc[e][:, 1, 0] = acc[e][:, 0, 1]
        return acc
    es = np.array([sg[[i for i in range(len(sg)) if net2.hS[i] == a and net2.hB[i] == b and np.allclose(net2.hT[i], np.array(T) @ net2.A)][0]] for (a, b, T) in net2.edges]); SX_ = np.array([[0, 1.0], [1, 0]])
    for m in (0.1, 0.05, 0.025):
        V = ripple_for(m); lo, hi = edges_fast(V); mid, hw = (lo + hi) / 2, (hi - lo) / 2; Es = [mid + f * hw for f in (-0.9, 0.0, 0.9)]; g = green(V, Es, NK[m]); g_ = green(V, Es, NK[m] - 12); conv = max(np.abs(g[e] - g_[e]).max() for e in Es)
        mu = np.array([[np.sort(np.linalg.eigvals(-es[i] * SX_ @ g[e][i]).real) for i in range(len(es))] for e in Es])                                # an energy is a level when 1 = (share shut) x mu
        sgn_pair = np.array([[(np.linalg.eigvalsh(g[e][i]) > 0).sum() for i in range(len(es))] for e in Es]); lone = np.array([[g[e][i][j, j] for i in range(len(es)) for j in (0, 1)] for e in Es])
        with np.errstate(divide="ignore"): tc = 1 - 1 / mu                                                                                          # strength of the contact at which a level sits at that energy
        inn = (tc[1] > -2) & (tc[1] < 4); wid = np.abs(tc[2] - tc[0]) / 0.9
        out_[str(m)] = dict(ripple=float(V), gap=[float(lo), float(hi)], change_with_grid=float(conv), mu_at_mid_gap=[float(mu[1].min()), float(mu[1].max())], mu_all=[float(mu.min()), float(mu.max())], shut_pair_caught=int(((mu[0] - 1) * (mu[2] - 1) < 0).sum()), nearest_mu_to_one=float(np.abs(mu - 1).min()), six_outer_caught=int(np.abs(sgn_pair[2] - sgn_pair[0]).sum()), pair_green_signs=[int(x) for x in np.unique(sgn_pair[1])], lone_voxel_caught=int((np.sign(lone[0]) != np.sign(lone[2])).sum()), lone_green=[float(lone.min()), float(lone.max())], strengths_that_catch_added_after_any_size=[float(tc[1][np.isfinite(tc[1])].min()), float(np.where(np.isfinite(tc[1]), tc[1], -9e9).max())], widths_added_after=[float(np.nanmin(np.where(np.isfinite(wid), wid, np.nan))), float(np.nanmax(np.where(np.isfinite(wid), wid, np.nan)))], strengths_that_catch=sorted(set(np.round(tc[1][inn], 4).tolist())), widths=sorted(set(np.round(wid[inn], 5).tolist()))); log(m, out_[str(m)])
    w5, w2 = out_["0.05"]["widths"], out_["0.025"]["widths"]; ratio = [b / a for a, b in zip(w5, w2)] if len(w5) == len(w2) else None; hopw = 3.8615926744e-13 / 5e-28 / SP
    res["Q47"] = dict(by_rest_rate=out_, holds=bool(all(v["shut_pair_caught"] == 0 and v["six_outer_caught"] == 0 and v["lone_voxel_caught"] == 0 for v in out_.values()))); res["Q49"] = dict(width_ratio_on_halving=ratio, width_at_the_electrons_rest_rate=(max(w2) / 0.025 / hopw if w2 else None), holds=bool(ratio and all(0.4 <= r <= 0.6 for r in ratio) and max(w2) / 0.025 / hopw < 1e-14) if w2 else None); log("Q47", res["Q47"]["holds"]); log("Q49", res["Q49"])
if PART == "count":
    n = 4; cells = list(itertools.product(range(n), repeat=3)); ix = {c: i for i, c in enumerate(cells)}; N = n0 * len(cells); H = np.zeros((N, N)); con = []
    for c in cells:
        for q, (a, b, T) in enumerate(net2.edges): j = tuple((x + y) % n for x, y in zip(c, T)); s = [sg[i] for i in range(len(sg)) if net2.hS[i] == a and net2.hB[i] == b and np.allclose(net2.hT[i], np.array(T) @ net2.A)][0]; u, w = ix[c] * n0 + a, ix[j] * n0 + b; s = s * (-1) ** sum(not 0 <= x + y < n for x, y in zip(c, T)); H[u, w] = H[w, u] = s; con += [(u, w, q)] if c == cells[21] else []
    # the far sides are joined with a change of sign, so that no wave of the block sits at the meeting itself and none passes for a caught level
    rip = np.tile(RIP, len(cells)); hopw = 3.8615926744e-13 / 5e-28 / SP; out_ = {}
    for m in (0.3, 0.1):
        V = ripple_for(m); lo, hi = edges_fast(V); mid = (lo + hi) / 2; H0 = H + V * np.diag(rip); sea = lambda e: 2 * float((e[e < mid] - mid).sum()); e0 = np.linalg.eigvalsh(H0); r = dict(below_open=int((e0 < mid).sum()), quarter=N // 4, pair=[], outer=[], lone=[])
        for (u, w, q) in con:
            h = H0.copy(); h[u, w] = h[w, u] = 0; e = np.linalg.eigvalsh(h); r["pair"].append((int((e < mid).sum() - (e0 < mid).sum()), sea(e) - sea(e0), float(np.abs(e - mid).min() / m)))
            if q % 4: continue
            keep = np.setdiff1d(np.arange(N), [u, w]); e = np.concatenate([np.linalg.eigvalsh(H0[np.ix_(keep, keep)]), np.linalg.eigvalsh(H0[np.ix_([u, w], [u, w])])]); r["outer"].append((int((e < mid).sum() - (e0 < mid).sum()), sea(e) - sea(e0), float(np.abs(e - mid).min() / m)))
            keep = np.setdiff1d(np.arange(N), [u]); e = np.concatenate([np.linalg.eigvalsh(H0[np.ix_(keep, keep)]), [H0[u, u]]]); r["lone"].append((int((e < mid).sum() - (e0 < mid).sum()), sea(e) - sea(e0), float(np.abs(e - mid).min() / m)))
        out_[str(m)] = {k: (v if not isinstance(v, list) else dict(count_changes=sorted(set(x[0] for x in v)), cost_in_hops=[min(x[1] for x in v), max(x[1] for x in v)], nearest_level_to_mid_gap_in_rest_rates=min(x[2] for x in v), cases=len(v))) for k, v in r.items()}; log(m, out_[str(m)])
    c = [x for v in out_.values() for x in v["pair"]["cost_in_hops"]]; res["Q48"] = dict(by_rest_rate=out_, holds=bool(all(v["pair"]["count_changes"] == [0] and v["below_open"] == v["quarter"] for v in out_.values()))); res["Q50"] = dict(cost_in_hops=[min(c), max(c)], cost_in_electron_weights=[min(c) * hopw, max(c) * hopw], hop_in_electron_weights=hopw, holds=bool(0.1 < min(c) and max(c) < 1 and min(c) * hopw > 1e13)); log("Q48", res["Q48"]["holds"]); log("Q50", res["Q50"])
    rows = []
    for rad in (3, 4, 5, 6, 7, 8):
        X, kind, RR, cn = ball(float(rad), 0.5 * (dia.B[0] + dia.B[1])); idx = 2 * (4 * (RR[:, 0] % 2) + 2 * (RR[:, 1] % 2) + RR[:, 2] % 2) + kind; look = {}
        for i in range(len(sg)): look[(int(net2.hS[i]), int(net2.hB[i]), tuple(np.round(net2.B[net2.hB[i]] + net2.hT[i] - net2.B[net2.hS[i]], 5) + 0.0))] = sg[i]
        h = np.zeros((len(X), len(X)))
        for i, j in cn: h[i, j] = h[j, i] = look[(int(idx[i]), int(idx[j]), tuple(np.round(X[j] - X[i], 5) + 0.0))]
        e, U = np.linalg.eigh(h); o = np.argsort(np.abs(e + 2)); r = np.linalg.norm(X, axis=1); surf = (U ** 2)[r > rad - 1].sum(0); rows.append(dict(radius=rad, voxels=len(X), nearest_times_radius_over_hbar_c=float(abs(e[o[0]] + 2) * rad / SP), first_ten=[float(x) for x in ((e[o[:10]] + 2) * rad / SP).round(3)], share_in_the_outer_diameter=float(surf[o[0]]), share_of_voxels_there=float((r > rad - 1).mean()), levels_within_one_hbar_c_over_radius=int((np.abs(e + 2) * rad / SP < 1).sum()))); log(rows[-1])
    res["Q52"] = dict(rows=rows, holds=bool(all(0.5 <= r["nearest_times_radius_over_hbar_c"] <= 4 for r in rows))); log("Q52", res["Q52"]["holds"])
if PART == "light":
    n = 4; cells = list(itertools.product(range(n), repeat=3)); E = {}; vox = lambda s, R: ((R[0] % n) * n + R[1] % n) * n * 2 + (R[2] % n) * 2 + s
    for R in cells:
        for (b, T, v) in dia.nb[0]: E[(vox(0, R), vox(1, tuple(x + y for x, y in zip(R, T))))] = len(E)
    C = []; [C.append([(vox(s, tuple(x + y for x, y in zip(R, r0)))) for s, R in ring]) for ring in find_rings(dia, 6) for r0 in cells]; M = np.zeros((len(C), len(E)))
    for i, c in enumerate(C):
        for x, y in zip(c, c[1:] + c[:1]): M[i, E[(x, y)] if (x, y) in E else E[(y, x)]] += 1 if (x, y) in E else -1
    div = np.zeros((2 * n ** 3, len(E)))
    for (x, y), l in E.items(): div[x, l] += 1; div[y, l] -= 1
    W = M.T @ M; rows = {}
    def common(name, flux, w2): ok = w2 > 1e-8; f = flux[:, ok] / np.linalg.norm(flux[:, ok], axis=0); rows[name] = dict(waves=int(ok.sum()), largest_common_part=float(np.abs(div @ f).max()), top_rate_squared=float(w2.max())); log(name, rows[name])
    w2, U = np.linalg.eigh(W); common("open", W @ U, w2); r = np.delete(np.arange(len(E)), 0); w2, U = np.linalg.eigh(W[np.ix_(r, r)]); a = np.zeros((len(E), len(r))); a[r] = U; common("tied hard", W @ a, w2)
    S = W[np.ix_(r, r)] - np.outer(W[r, 0], W[0, r]) / W[0, 0]; w2, U = np.linalg.eigh(S); a = np.zeros((len(E), len(r))); a[r] = U; a[0] = -(W[0, r] @ U) / W[0, 0]; common("passes nothing", W @ a, w2)
    res["Q51"] = dict(voxels=2 * n ** 3, cases=rows, holds=bool(all(v["largest_common_part"] < 1e-9 for v in rows.values()))); log("Q51", res["Q51"]["holds"])
json.dump(res, open(OUTFILE, "w"), indent=1, default=float); log("written")
