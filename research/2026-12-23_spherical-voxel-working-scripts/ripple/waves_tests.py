"""Fixed lines Q94 to Q98: the ripple's own waves, how hard they pull on the electron, light's rest rate, the law of motion, and the electric push.
Usage: waves_tests.py <folder holding cp_bloch.py> <hands_tests.py> <link_tests.py> <linkage_tests.py> <out json> waves:<m>:<side> | rest <folder of align_defs.py and neutral_tests.py>
waves: answers of the filled sea at a set rate, on points gathered round the meeting by a smooth change of variable. Nothing is stepped in time."""
import os, sys, json, itertools, numpy as np
from scipy.optimize import brentq
OUTW = sys.argv[5]; JOB = sys.argv[6]; _s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "size_tests.py")).read(); exec(compile(_s[:_s.index("D = dict(a=")], os.path.join(os.path.dirname(os.path.abspath(__file__)), "size_tests.py"), "exec"), globals())
n_d = np.array([1, 1, 1, 1]) / 2; res = {}
if JOB.startswith("waves"):
    m, N = float(JOB.split(":")[1]), int(JOB.split(":")[2]); STR = 1 - max(0.03, min(0.5, 2.5 * m)); kf = np.linalg.solve(np.asarray(net2.G).T, K); u = (np.arange(N) + .5) / N; g1 = u - STR / (2 * np.pi) * np.sin(2 * np.pi * u); w1 = 1 - STR * np.cos(2 * np.pi * u)
    P3 = np.array(list(itertools.product(range(N), repeat=3))); KS = (kf + g1[P3]) @ net2.G; WT = w1[P3].prod(1) / N ** 3; RAT = [0, .1, .3, .6, .8, .9, .95, .98, .99, 1.0]; Xn = X / np.sqrt(8)
    def sea_at(xb, rates, full):
        """Mean flow through each contact, and the 32 by 32 answers at the given rates."""
        O = np.zeros(nb); A_ = [np.zeros((nb, nb)) for _ in rates]
        for c in range(0, len(KS), 8000):
            ks, wt = KS[c:c + 8000], WT[c:c + 8000]; ph = np.exp(1j * ks @ disp.T) * amps; h = np.zeros((len(ks), n0, n0), complex)
            for i in range(len(rows)): h[:, rows[i], cols[i]] += ph[:, i] * (1 + xb[of[i]])
            e, W_ = np.linalg.eigh(h); a, b = W_[:, :, :occ], W_[:, :, occ:]; ro = np.einsum("krn,kcn->krc", a.conj(), a)
            for i in range(len(rows)): O[of[i]] += float((wt * (ph[:, i] * ro[:, rows[i], cols[i]]).real).sum())
            if not full: continue
            T = np.zeros((nb, len(ks), n0 - occ, occ), complex)
            for i in range(len(rows)): T[of[i]] += ph[:, i, None, None] * b[:, rows[i], :, None].conj() * a[:, cols[i], None, :]
            De = e[:, occ:][:, :, None] - e[:, :occ][:, None, :]; T = T.reshape(nb, -1)
            for j, om in enumerate(rates): G = (2 * De / (De ** 2 - om ** 2) * wt[:, None, None]).reshape(-1); A_[j] += ((T.conj() * G) @ T.T).real
        return O, A_
    O0, _ = sea_at(np.zeros(nb), [], False); xb = m * n_d @ X; cx = n_d @ Xn; rates = [2 * m * q for q in RAT]
    def report(xb, inv_g, A_, nm):
        """Roots of inv_g - answer, in the strength and the three directions; full = all 32 contacts answer."""
        out = {}
        S_ = np.array([cx @ a @ cx for a in A_]); gap = inv_g - S_; om2 = (np.array(RAT)) ** 2; Zc = np.gradient(S_, om2 * 4 * m * m); out["one pattern"] = dict(left_at_twice=float(gap[-1]), slope_at_twice=float((S_[-1] - S_[-3]) / (4 * m * m * (om2[-1] - om2[-3]))), slope_at_rest=float((S_[1] - S_[0]) / (4 * m * m * om2[1])))
        o = out["one pattern"]; o["rate_over_twice"] = float(np.sqrt(np.interp(0, -gap, om2)) if gap[-1] < 0 else np.sqrt(1 + gap[-1] / (4 * m * m * o["slope_at_twice"])))
        four = Xn; tang = np.array([[1, -1, 0, 0], [1, 1, -2, 0], [1, 1, 1, -3]]) / np.sqrt([[2], [6], [12]]); dirp = tang @ Xn; d0 = [np.linalg.eigvalsh(inv_g * np.eye(3) - dirp @ a @ dirp.T) for a in A_[:3]]; sl = (d0[0] - d0[1]) / (4 * m * m * om2[1]); out["direction waves, one space"] = dict(left_at_rest=d0[0].tolist(), rate_over_rest_rate=[float(np.sign(x) * np.sqrt(abs(x) / s) / m) for x, s in zip(d0[0], sl)])
        eig = [np.linalg.eigh(inv_g * np.eye(nb) - a) for a in A_]; low = np.array([x[0][:5] for x in eig]); out["all contacts answer"] = dict(lowest_by_rate=low.tolist(), rates_over_twice=RAT); return out
    O, A_ = sea_at(xb, rates, True); inv_g = -float(cx @ O) / float(cx @ xb); res = dict(m=m, side=N, gathered=STR, flow_at_rest=[float(O0.min()), float(O0.max())], one_over_g=inv_g, first=report(xb, inv_g, A_, "first"))
    for it in range(3):                                                                                       # let every contact answer, not only the ripple's own pattern
        inv_g = -float(cx @ (O - O0)) / float(cx @ xb); R = -(O - O0) - inv_g * xb; J_ = inv_g * np.eye(nb) - A_[0]; J_ = J_ + 1e3 * np.outer(cx, cx); xb = xb + np.linalg.solve(J_, R); O, A_ = sea_at(xb, rates if it == 2 else [0.0], True)
    inv_g = -float(cx @ (O - O0)) / float(cx @ xb); e = np.linalg.eigvalsh(Md(K) + pattern(K, np.concatenate([np.zeros(n0), xb]))); res["settled"] = dict(one_over_g=inv_g, left=float(abs(-(O - O0) - inv_g * xb).max()), strengths=sorted(set((1 + xb).round(6).tolist())), rest_rate_at_the_meeting=float(e[4] - e[3]) / 2, **report(xb, inv_g, A_, "settled"))
else:
    # Q96: a steady even change of every contact's angle
    pos = net2.B; D3 = np.array([disp[i] + pos[cols[i]] - pos[rows[i]] for i in range(len(rows))]); xb = 0.5 * n_d @ X; amp_ = amps * (1 + xb[of]); res["light"] = {}
    for N in (8, 12, 16, 20):
        ks = grid(N); ph = np.exp(1j * ks @ D3.T) * amp_; h = np.zeros((len(ks), n0, n0), complex); d1, d2 = h.copy(), h.copy()
        for i in range(len(rows)): h[:, rows[i], cols[i]] += ph[:, i]; d1[:, rows[i], cols[i]] += 1j * D3[i, 0] * ph[:, i]; d2[:, rows[i], cols[i]] -= D3[i, 0] ** 2 * ph[:, i]
        e, W_ = np.linalg.eigh(h); a, b = W_[:, :, :occ], W_[:, :, occ:]; dia = float(np.einsum("krn,krc,kcn->", a.conj(), d2, a).real) / len(ks) / n0; T = b.conj().transpose(0, 2, 1) @ d1 @ a; par = -2 * float((abs(T) ** 2 / (e[:, occ:][:, :, None] - e[:, :occ][:, None, :])).sum()) / len(ks) / n0; res["light"][N] = dict(straight=dia, sideways=par, sum=dia + par)
    # Q97: the law of motion at 0.7 of light's speed
    g_ = np.random.default_rng(1); dirn = g_.normal(size=(60, 3)); dirn /= np.linalg.norm(dirn, axis=1)[:, None]; dirn = np.concatenate([np.eye(3), np.array(list(itertools.product((1, -1), repeat=3))) / np.sqrt(3), dirn]); res["law"] = {}
    for kind_ in ("contacts, all four ports alike", "contacts, one port", "levels"):
        for m in (0.1, 0.05, 0.025, 0.0125):
            if kind_ == "levels": B_ = np.linalg.eigh(answer(np.zeros(3))[:n0, :n0])[1] if m == 0.1 else B_; x_ = np.zeros(n0 + nb)
            else: x_ = np.concatenate([np.zeros(n0), m * (n_d if "alike" in kind_ else np.eye(4)[0]) @ X])
            if kind_ == "levels":                                                                                  # a clean ripple of the levels: the four that anticommute with every way of moving
                mats = []
                for s_ in range(n0): z = np.zeros(n0); z[s_] = 1; mm = U.conj().T @ np.diag(z) @ U; mats.append(np.concatenate([(mm @ q + q @ mm).ravel() for q in v]))
                A2 = np.array(mats).T; A2 = np.concatenate([A2.real, A2.imag]); _, s2, Vt = np.linalg.svd(A2); Z_ = Vt[s2 < 1e-6]; Z_ = [z for z in Z_ if np.linalg.norm(U.conj().T @ np.diag(z) @ U) > 1e-6]; M_ = [U.conj().T @ np.diag(z) @ U for z in Z_]; _, tt, Vv = np.linalg.svd(np.array([np.concatenate([q.real.ravel(), q.imag.ravel()]) for q in M_]).T, full_matrices=False); z = Vv[0] @ np.array(Z_); z = z / np.sqrt(np.trace((U.conj().T @ np.diag(z) @ U) @ (U.conj().T @ np.diag(z) @ U)).real / 8); x_[:n0] = m * z
            e0 = np.linalg.eigvalsh(Md(K) + pattern(K, x_)); m0 = (e0[4:8].mean() - e0[:4].mean()) / 2; mid = (e0[4:8].mean() + e0[:4].mean()) / 2; q = 0.7 / np.sqrt(1 - 0.49) * m0 / SP; ex = np.sqrt(m0 ** 2 + SP ** 2 * q * q); L = np.array([np.linalg.eigvalsh(Md(K + q * d_) + pattern(K + q * d_, x_)) for d_ in dirn]); up, dn = (L[:, 4:8] - mid) / ex - 1, (mid - L[:, :4]) / ex - 1; res["law"].setdefault(kind_, {})[str(m)] = dict(rest_rate=float(m0), split_at_rest=float(e0[7] - e0[4]), middle=float(mid), worst_up=float(abs(up).max()), worst_down=float(abs(dn).max()), mean_up=float(up.mean()), mean_down=float(dn.mean()))
    # Q98: the electric push at its measured strength
    n = 160; f = (np.arange(n) + .5) / n * 2 * np.pi; c1, c2, c3 = np.meshgrid(f, f, f, indexing="ij", sparse=True); gam = abs(1 + np.exp(1j * c1) + np.exp(1j * c2) + np.exp(1j * c3)) ** 2; al = 1 / 137.035999
    def G_(n): f = (np.arange(n) + .5) / n * 2 * np.pi; c1, c2, c3 = np.meshgrid(f, f, f, indexing="ij", sparse=True); return float((4 / (16 - abs(1 + np.exp(1j * c1) + np.exp(1j * c2) + np.exp(1j * c3)) ** 2)).mean())
    g0 = [G_(n) for n in (80, 160)]; G0 = 2 * g0[1] - g0[0]; Uu = 4 * np.pi * al * G0 / (4 / np.sqrt(3)) / (np.sqrt(3) / 2); V1 = Uu * (G0 - 0.25) / G0; res["push"] = dict(lattice_number=G0, by_side=g0, same_voxel_in_hops=Uu, next_voxel_in_hops=V1)
json.dump(res, open(OUTW, "w"), indent=1, default=float); print(json.dumps(res, default=float))
