"""The three extra waves of the twisted background: fixed lines Q21 to Q23 and Q27, and the arithmetic of Q24 to Q26.
Usage: waves_tests.py <folder holding cp_bloch.py> <path of hands_tests.py> <path of link_tests.py> <path of linkage_tests.py> <out json> <looked_up json or ->
Levels and stiffnesses of fixed matrices and sums over them. Nothing is stepped in time. Contact grip K = 1, inertia I = 1, lengths in d."""
import sys, json, itertools, time
import numpy as np
CP, HT, LT, KT, OUT, LOOK = sys.argv[1:7]
sys.argv = [sys.argv[0], CP, HT, OUT]
exec(compile(open(LT).read().split("# ================================================================== simple cubic and diamond")[0], "link_definitions", "exec"), globals())
_s = open(KT).read(); SG = [SX, SY, SZ]
def spin(n, t): return np.cos(t / 2) * I2 - 1j * np.sin(t / 2) * sum(n[i] * SG[i] for i in range(3))
exec(compile(_s[_s.index("def stiffness("):_s.index("q10 = {}")], "linkage_stiffness", "exec"), globals())
res = {}; rng = np.random.default_rng(41); dia = nets["diamond"]; T120 = 2 * np.pi / 3; D2, offs = doubled(dia)
def rot(U): return np.array([[0.5 * np.trace(SG[a] @ U @ SG[b] @ U.conj().T).real for b in range(3)] for a in range(3)])
def lift(R):
    """the two-part turn that goes with a turn R, the short way round (angle below 180 degrees)"""
    a = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]]); s = np.linalg.norm(a) / 2; c = (np.trace(R) - 1) / 2; t = np.arctan2(s, c); return spin(a / (2 * s), t), t
def either(R):
    """one of the two two-part turns that go with a turn R, whatever its angle"""
    t = np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1))
    if t < 1e-9: return I2
    w, V = np.linalg.eigh((R + R.T) / 2); n = V[:, 2]; u = spin(n, t); return u if np.abs(rot(u) - R).max() < 1e-6 else spin(-n, t)
# the background itself: a frame for every voxel of the block of 16, by walking along contacts
G = {0: np.eye(3)}; todo = [0]; miss = 0.0
while todo:
    s = todo.pop()
    for (b, T, v) in D2.nb[s]:
        g = rot(spin(v, T120)) @ G[s]
        if b not in G: G[b] = g; todo.append(b)
        else: miss = max(miss, np.abs(G[b] - g).max())
G = np.array([G[i] for i in range(D2.n)])
# ---- Q27: the twelve turns
lines = np.array([v for (_, _, v) in dia.nb[0]]); key = lambda R: tuple(np.round(R, 6).reshape(-1) + 0.0)
def keeps(R): return all(min(np.abs(R @ a - b).max() for b in lines) < 1e-9 for a in lines)
rel = [G[b] @ G[s].T for s in range(D2.n) for (b, T, v) in D2.nb[s]]; seen = {key(g) for g in G}; pin = []
for N in (6, 12):
    D, push = stiffness(dia, T120, T120); K_, e = lowest(D, dia, N); e0 = float(e.min())
    for P in (1e-3, 0.1, 1.0):
        l_ = min(float(np.linalg.eigvalsh(D(k) + P * np.eye(6)).min()) for k in K_[::(1 if N == 6 else 7)]); X = min(float(np.linalg.eigvalsh(D(np.array(f) @ dia.G) + P * np.eye(6)).min()) for f in ((0.5, 0.5, 0), (0.5, 0, 0.5), (0, 0.5, 0.5))); pin.append(dict(grid=N, P=P, least=min(l_, X), at_the_soft_places=X))
R_ = [spin(v, T120) for v in lines]; grp = {key(np.eye(3)): np.eye(3)}; new = [np.eye(3)]
while new:
    n_ = [rot(r) @ g for g in new for r in R_]; new = []
    for g in n_:
        if key(g) not in grp: grp[key(g)] = g; new.append(g)
res["Q27"] = dict(background_closes_on_the_block=float(miss), turns_that_the_four_lines_make=len(grp), every_voxel_among_them=bool(all(keeps(g) for g in G) and all(keeps(g) for g in rel) and seen <= set(grp)), different_turns_used=len(seen), on_one_kind=len({key(G[i]) for i in range(16) if i % 2 == 0}), on_the_other=len({key(G[i]) for i in range(16) if i % 2 == 1}),
                  push_at_120=push, least_without_hold=e0, with_hold=pin, holds=bool(len(grp) == 12 and miss < 1e-12 and all(keeps(g) for g in G) and all(keeps(g) for g in rel) and push < 1e-12 and all(abs(p["least"] - p["P"]) < 1e-9 for p in pin))); log("Q27", res["Q27"])
# ---- Q21, Q22
back = turn_fn(dia, T120); worst = w22 = w22b = 0.0; biggest = 0.0; smallest_turn = 9; largest_turn = 0
idx = [(s, b, np.array(T) @ D2.A, v) for s in range(D2.n) for (b, T, v) in D2.nb[s]]
for q in range(100):
    amp = rng.uniform(0.02, np.radians(29.9)); ax = rng.normal(size=(16, 3)); ax /= np.linalg.norm(ax, axis=1)[:, None]; h = [spin(ax[i], rng.uniform(-1, 1) * amp) for i in range(16)]; g = np.array([rot(h[i]) @ G[i] for i in range(16)])
    U = []; 
    for (s, b, T, v) in idx:
        u, t = lift(g[b] @ g[s].T); U.append(u); smallest_turn = min(smallest_turn, t); largest_turn = max(largest_turn, t); m = spin(v, T120).conj().T @ u; biggest = max(biggest, 2 * np.degrees(np.arccos(min(1, abs(np.trace(m).real) / 2))))
    for _ in range(5):
        k = rng.uniform(-np.pi, np.pi, 3); M = np.zeros((32, 32), complex); M0 = np.zeros((32, 32), complex)
        for (s, b, T, v), u in zip(idx, U): M[2 * b:2 * b + 2, 2 * s:2 * s + 2] += u * np.exp(-1j * (T @ k)); M0[2 * b:2 * b + 2, 2 * s:2 * s + 2] += spin(v, T120) * np.exp(-1j * (T @ k))
        worst = max(worst, np.abs(np.linalg.eigvalsh(M) - np.linalg.eigvalsh(M0)).max(), np.abs(M - M.conj().T).max())
    # own frames: b = u^+ c, with u the two-part turn that carries the first frame to the voxel's; the hop becomes a sign, turning adds half the rate
    uL = [either(g[i]) for i in range(16)]
    dev = 0
    for (s, b, T, v), u in zip(idx, U): z = uL[b].conj().T @ u @ uL[s]; dev = max(dev, min(np.abs(z - I2).max(), np.abs(z + I2).max()))
    w22 = max(w22, dev)
    # rates: every voxel turned at its own rate om (in its own frame); g' = g [om]x ; the frame's own term -i u^+ u' against half the rate on the label; for a unit carried in time the turn of the unit itself cancels it
    for i in range(16):
        om = rng.normal(size=3); e = 1e-5; up = uL[i] @ spin(om / np.linalg.norm(om), np.linalg.norm(om) * e); dn = uL[i] @ spin(om / np.linalg.norm(om), -np.linalg.norm(om) * e); frame = -1j * uL[i].conj().T @ (up - dn) / (2 * e); half = 0.5 * sum(om[a] * SG[a] for a in range(3))
        Om = rot(uL[i]) @ om; carried = uL[i].conj().T @ (0.5 * sum(Om[a] * SG[a] for a in range(3))) @ uL[i]; w22b = max(w22b, np.abs(frame + half).max(), np.abs(carried + frame).max())
res["Q21"] = dict(draws=100, largest_misturn_degrees=float(biggest), short_way_angles_degrees=[float(np.degrees(smallest_turn)), float(np.degrees(largest_turn))], largest_difference_of_levels=float(worst), holds=bool(worst < 1e-10 and biggest <= 60 and largest_turn < np.pi)); log("Q21", res["Q21"])
res["Q22"] = dict(hop_in_own_frames_less_a_sign=float(w22), rate_term_against_half_the_rate=float(w22b), holds=bool(w22 < 1e-10 and w22b < 1e-8)); log("Q22", res["Q22"])
# ---- Q23: wobble at rest: mean square of the whole turn of a contact = sum over modes of hbar/(2 I w) |difference|^2
def wobble(N, sh):
    D, _ = stiffness(dia, T120, T120); f = (np.arange(N) + sh) / N; tot = 0.0; zp = 0.0
    V = [(i, j, np.array(T) @ dia.A, rot(spin(dia.B[j] + np.array(T) @ dia.A - dia.B[i], T120))) for (i, j, T) in dia.edges]
    for q in itertools.product(f, f, f):
        k = np.array(q) @ dia.G; w2, E = np.linalg.eigh(D(k)); w = np.sqrt(w2); zp += w.sum()
        for (i, j, R, Q) in V: d = E[3 * j:3 * j + 3] * np.exp(1j * (R @ k)) - Q @ E[3 * i:3 * i + 3]; tot += ((np.abs(d) ** 2).sum(0) / (2 * w)).sum()
    return tot / N ** 3 / len(V), zp / N ** 3 / (2 * len(V))
C = [(N, *wobble(N, 0.37)) for N in (6, 10, 14)]; c_ = C[-1][1]; need = c_ / np.radians(20) ** 2
res["Q23"] = dict(C_by_grid=C, C=float(c_), least_sqrt_KI_over_hbar=float(need), holds=bool(1.2 <= c_ <= 1.5 and 9 <= need <= 13)); log("Q23", res["Q23"])
# ---- Q24 to Q26: arithmetic
hbarc = 1.973269804e-16                                                                       # GeV m
s_ = float(np.mean([np.sqrt(np.linalg.eigvalsh(stiffness(dia, T120, T120)[0](np.array([0.5, 0.5, 0]) @ dia.G + 1e-3 * u))[0]) / 1e-3 for u in np.eye(3)])); v_ = 8 / (3 * np.sqrt(3)); d = 5e-28
beta = need * s_; f = hbarc / d * np.sqrt(beta / v_)                                           # sqrt(KI) = I c / (s d) when s d sqrt(K/I) = c ; beta = I c / (hbar d)
res["scale"] = dict(speed_factor=s_, inertia_over_hbar_d_over_c=float(beta), f_GeV=float(f), hbar_c_over_d_GeV=hbarc / d); log("scale", res["scale"])
if LOOK != "-":
    L = json.load(open(LOOK)); me = 0.51099895e-3; fs = me / L["g_ae_limit"]
    res["Q24"] = dict(star_limit_GeV=fs, ratio=float(f / fs), ratio_strictest=float(f * L["g_ae_strictest"] / me), holds=bool(f / fs >= 10)); log("Q24", res["Q24"])
    p = L["electron_GeV"]; hb = 6.582119569e-25; tl = lambda f_: p / (3 * p ** 4 / (320 * np.pi * f_ ** 2)) * hb
    res["Q25"] = dict(energy_GeV=p, seconds_to_lose_it=float(tl(f)), no_loss_if_slower_by_less_than=float(me ** 2 / (2 * p ** 2)), f_at_which_one_second=float(f * np.sqrt(1 / tl(f))), seconds_at_a_planck_length_grain=float(tl(f * d / 1.616e-35)), holds=bool(tl(f) < 1 and me ** 2 / (2 * p ** 2) < 1e-15)); log("Q25", res["Q25"])
    one = (4 / 7) * (10.75 / 106.75) ** (4 / 3); three = 3 * one; rows = [dict(name=r["name"], value=r["value"], error=r["error"], upper95=(r["upper95"] if "upper95" in r else r["value"] + 1.96 * r["error"]), expected=3.044, with_three=3.044 + three) for r in L["neff"]]
    for r in rows: r["sigmas_with_three"] = (r["with_three"] - r["value"]) / r["error"]; r["sigmas_without"] = (3.044 - r["value"]) / r["error"]; r["inside"] = bool(r["with_three"] <= r["upper95"])
    res["Q26"] = dict(one_wave=one, three=three, still_sharing_when_neutrinos_let_go=3 * 4 / 7, rows=rows, holds=bool(round(three, 2) == 0.08 and all(r["inside"] for r in rows))); log("Q26", res["Q26"])
    mpl = 1.220890e19; g_ = 106.75; res["let_go"] = dict(T_GeV=float(f ** 2 / mpl * 1.66 * np.sqrt(g_)), note="rate T^3/f^2 against the expansion 1.66 sqrt(g) T^2/M"); log(res["let_go"])
kc = beta / s_ ** 2; M_ = 0.1; res["hold"] = dict(K_in_hbar_c_over_d=float(kc), rest_energy_GeV=M_, hold_over_grip=float((M_ * d / hbarc) ** 2 * beta / kc)); log("hold", res["hold"])       # hbar sqrt(P/I) = M : P = M^2 I / hbar^2
json.dump(res, open(OUT, "w"), indent=1, default=float); log("written")
