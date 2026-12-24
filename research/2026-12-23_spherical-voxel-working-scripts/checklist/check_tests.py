"""Fixed lines Q107 to Q111, Q114 and Q115: the electron's rest energy, inertia, magnet and fast motion on one medium with everything in at once.
Usage: check_tests.py <folder holding cp_bloch.py> <hands_tests.py> <link_tests.py> <linkage_tests.py> <out json> rest | zone | fast | light:<ripple>:<points a side,...> <folder of align_defs.py and neutral_tests.py> <folder of ripple_tests.py, size_tests.py and, beside it, loaded/>
The charge's levels: plain hop with the ripple on the contacts, plus the plain hop taken three times over at a twelfth. Places are the voxels' true places. Static sums and levels of fixed matrices; nothing is stepped in time."""
import os, sys, json, itertools, numpy as np
from scipy.optimize import minimize
OUTC, PARTC = sys.argv[5], sys.argv[6]; _z = open(os.path.join(sys.argv[8], "size_tests.py")).read(); __file__ = os.path.join(sys.argv[8], "size_tests.py"); sys.argv[6] = "x"; exec(compile(_z[:_z.index("ev, od = ")], "size_definitions", "exec"), globals())
TH = 1 / 12; Xd = np.ones(4) / 2 @ X; far = disp + pos[cols] - pos[rows]; r = dict(contact_length=[float(np.linalg.norm(far, axis=1).min()), float(np.linalg.norm(far, axis=1).max())], further_hop=TH); assert abs(far @ np.ones(3)).max() < 10
S0 = np.diag(np.where(np.arange(n0) % 2 == 0, 1.0, -1.0))
def mats(k, xb=None, order=2):
    """The hop, its three slopes and its second slopes at one momentum, ripple xb on the contacts."""
    a = amps * (1 if xb is None else 1 + xb[of]) * np.exp(1j * far @ k); put = lambda c: (lambda m: (np.add.at(m, (rows, cols), a * c), m)[1])(np.zeros((n0, n0), complex)); return put(1), [put(1j * far[:, i]) for i in range(3)] if order else None, [[put(-far[:, i] * far[:, j]) for j in range(3)] for i in range(3)] if order > 1 else None
def full(k, xb, u=0.0): h = mats(k, xb, 0)[0]; p = mats(k, None, 0)[0]; return h + TH * p @ p @ p + u * S0
def stack(ks, xb):
    ph = np.exp(1j * ks @ far.T) * amps; a, b = np.zeros((2, len(ks), n0, n0), complex)
    for i in range(len(rows)): a[:, rows[i], cols[i]] += ph[:, i] * (1 + xb[of[i]]); b[:, rows[i], cols[i]] += ph[:, i]
    return a + TH * b @ b @ b
def moments(k, xb, sel):
    """Second-order matrix of the chosen levels in the three momenta, order kept: even part gives inertia, odd part the magnet."""
    h, dh, wh = mats(k, xb); p, v, w = mats(k); T1 = [dh[i] + TH * (v[i] @ p @ p + p @ v[i] @ p + p @ p @ v[i]) for i in range(3)]; e, U_ = np.linalg.eigh(h + TH * p @ p @ p); E0 = e[sel].mean(); rest = [n for n in range(n0) if n not in sel]; P_ = U_[:, sel]; Q_ = U_[:, rest]; g = 1 / (E0 - e[rest]); D = np.zeros((3, 3, len(sel), len(sel)), complex)
    for i in range(3):
        for j in range(3): t = wh[i][j] / 2 + TH * (v[i] @ v[j] @ p + v[i] @ p @ v[j] + p @ v[i] @ v[j] + (w[i][j] @ p @ p + p @ w[i][j] @ p + p @ p @ w[i][j]) / 2); D[i, j] = P_.conj().T @ t @ P_ + (P_.conj().T @ T1[i] @ Q_ * g) @ (Q_.conj().T @ T1[j] @ P_)
    return e, D, max(abs(P_.conj().T @ t @ P_).max() for t in T1)
Z0 = np.zeros(nb); e0 = np.linalg.eigvalsh(full(K, Z0)); level = float(e0[3]); r["levels_at_the_meeting_without_the_ripple"] = np.round(e0, 9).tolist(); lo = [i for i in range(n0) if abs(e0[i] - level) < 1e-6]; assert len(lo) == 8 and lo[0] == 0, lo
q_ = 1e-4 * np.array([.3, .5, .81]) / np.linalg.norm([.3, .5, .81]); speed = float(np.sort(np.linalg.eigvalsh(full(K + q_, Z0))[:8] - level)[-1] / 1e-4); r["speed_in_hops_times_d"] = speed
if PARTC == "rest":
    for m in (.02, .01, .005):
        e = np.linalg.eigvalsh(full(K, m * Xd)); R = float(e[4:8].mean() - e[:4].mean()) / 2; d = dict(R=R, alike_above=float(np.ptp(e[4:8]) / 2 / R), alike_below=float(np.ptp(e[:4]) / 2 / R), next_level_above=float(e[8] - e[4]))
        for nm, sel, sg_ in (("electron", [4, 5, 6, 7], 1), ("positron", [0, 1, 2, 3], -1)):
            _, D, slope = moments(K, m * Xd, sel); ev_ = np.array([[np.linalg.eigvalsh((D[i, j] + D[j, i]) / 2) for j in range(3)] for i in range(3)]); ty = float(np.mean([ev_[i, i].mean() for i in range(3)])) * sg_; t_ = R / speed ** 2 * 2 * ty                       # inertia = 1/(2 ty); rest energy over inertia times speed squared
            mag = [np.linalg.eigvalsh(1j * (D[a, b] - D[b, a]) / 2) / ty for a, b in ((1, 2), (2, 0), (0, 1))]; d[nm] = dict(rest_energy_over_inertia_speed_squared=t_, uneven_by_direction=float(max(abs(ev_[i, j] / ty / sg_ - (i == j)).max() for i in range(3) for j in range(3))), half_g=[np.round(x, 9).tolist() for x in mag], worst_from_two=float(2 * max(abs(abs(x) - 1).max() for x in mag)), first_slope_left=float(slope))
        r[str(m)] = d; print(m, d, flush=True)
    for u in (.01, .02): e = np.linalg.eigvalsh(full(K, Z0, u)); r[f"level up and down by {u}"] = dict(half_gap=float(e[4] - e[3]) / 2, moved=float(e[3] - level)); e = np.linalg.eigvalsh(full(K, .01 * Xd, u)); r[f"the same with the ripple, {u}"] = float(e[4] - e[3]) / 2
if PARTC == "zone":
    Rm = .02; f = (np.arange(20) + .5) / 20; fr = np.array(list(itertools.product(f, repeat=3))); r["zone"] = {}
    for nm, xb in (("ripple out", Z0), ("ripple in", Rm * Xd)):
        w_ = np.concatenate([np.linalg.eigvalsh(stack(fr[i:i + 1000] @ net2.G, xb))[:, 3:5] for i in range(0, len(fr), 1000)]); found = {}
        for lab_, sgn, col in (("next above the sea", 1, 1), ("top of the sea", -1, 0)):
            y = sgn * w_[:, col]; order = np.argsort(y)[:12].tolist() + np.random.default_rng(1).choice(len(y), 12, replace=False).tolist(); ends_ = []
            for i in order: s_ = minimize(lambda k: sgn * np.linalg.eigvalsh(full(k, xb))[3 + col], fr[i] @ net2.G, method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-11, maxiter=700)); g_ = np.linalg.solve(np.asarray(net2.G).T, s_.x - K); ends_.append((float(sgn * s_.fun), float(np.linalg.norm((g_ - np.rint(g_)) @ net2.G))))
            best_ = (min if sgn > 0 else max)(a for a, _ in ends_); found[lab_] = dict(value_from_the_meeting=best_ - level, starts_that_reach_it=sum(abs(a - best_) < 1e-6 for a, _ in ends_), farthest_of_these_from_the_meeting=max(b for a, b in ends_ if abs(a - best_) < 1e-6), other_ends=sorted({round(abs(a - level), 4) for a, b in ends_ if abs(a - best_) >= 1e-6})[:6])
        r["zone"][nm] = found; print(nm, found, flush=True)
if PARTC == "fast" or PARTC[:5] == "light":
    _l = open(os.path.join(os.path.dirname(sys.argv[8].rstrip("/")), "loaded", "loaded_tests.py")).read(); a_, b_ = _l.index("al = 1 / 137"), _l.index("q0 = 1e-3"); NK_ = NK; exec(compile(_l[a_:b_], "light_definitions", "exec"), globals()); dr = np.concatenate([fib(191), np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1]]), np.array([[1, 1, 0], [0, 1, 1], [1, 0, 1]]) / 2 ** .5, np.array([[1, 1, 1], [1, -1, 1], [-1, -1, 1]]) / 3 ** .5])
    r = dict(contact_length=[float(np.linalg.norm(far, axis=1).min()), float(np.linalg.norm(far, axis=1).max())], speed_in_hops_times_d=speed)
    if PARTC == "fast":
        tab = []
        for n in dr:
            row = {}
            for q in (.1, .2): e = np.linalg.eigvalsh(full(K + q * n, Z0))[:8] - level; w = np.sqrt(np.clip(np.linalg.eigvalsh(ringm(q * n).conj().T @ ringm(q * n)), 0, None)) / CC; w = np.sort(w[w > 1e-6])[:2]; row[q] = np.concatenate([np.sort(e[4:8]) / speed / q - 1, np.sort(-e[:4]) / speed / q - 1, w / q - 1]) / q ** 2
            tab.append((4 * row[.1] - row[.2]) / 3)                       # second-order term, the next even one taken out
        tab = np.array(tab); r["electron_term"] = [float(tab[:, :4].min()), float(tab[:, :4].max())]; r["positron_term"] = [float(tab[:, 4:8].min()), float(tab[:, 4:8].max())]; r["light_term"] = [float(tab[:, 8:].min()), float(tab[:, 8:].max())]
        gap_ = tab[:, :8].max(1) - tab[:, 8:].min(1); r["fastest_electron_less_slowest_light"] = [float(gap_.min()), float(gap_.max())]; r["slowest_electron_less_fastest_light"] = [float((tab[:, :8].min(1) - tab[:, 8:].max(1)).min()), float((tab[:, :8].min(1) - tab[:, 8:].max(1)).max())]; r["raw_first_order_left"] = float(max(abs(np.linalg.eigvalsh(full(K + .01 * n, Z0))[:8] - level).max() / speed / .01 - 1 for n in dr[:20]) / .01); print(r)
    else:
        q = 1e-3 * dr[0]; w = np.sqrt(np.clip(np.linalg.eigvalsh(ringm(q).conj().T @ ringm(q)), 0, None)) / CC; r["light_rates_over_speed_times_momentum"] = np.sort(w[(w > 1e-6) & (w < .1)] / 1e-3).tolist()
        _, m_, Ns = PARTC.split(":"); r["ripple"] = float(m_)
        for m in (float(m_),):
            for N in map(int, Ns.split(",")):
                s = np.zeros((3, 3))
                for fq in itertools.product((np.arange(N) + .5) / N, repeat=3):
                    if fq[0] > .5: continue                              # the other half is the mirror of this one
                    _, D, _ = moments(np.array(fq) @ net2.G, m * Xd, [0, 1, 2, 3]); s += np.einsum("ijaa->ij", D).real
                r[f"answer to an even contact angle, {N} a side"] = float(abs(s).max() / (N ** 3 / 2) / n0); print(N, r[f"answer to an even contact angle, {N} a side"], flush=True)
json.dump(r, open(OUTC, "w"), indent=1, default=float); print(json.dumps({k: v for k, v in r.items() if not isinstance(v, dict)}, default=float)[:900])
