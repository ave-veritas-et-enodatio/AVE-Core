"""Added after: on the four-port net with half a turn through every six-ring, which ripples of level and of hop give a clean rest rate, and are they alike in what the sea charges for them?
Usage: four_ports.py <folder holding cp_bloch.py> <hands_tests.py> <link_tests.py> <linkage_tests.py> <out json> x <folder of align_defs.py and neutral_tests.py>"""
import os, sys, json, itertools, numpy as np
OUTK = sys.argv[5]; _t = open(os.path.join(sys.argv[7], "neutral_tests.py")).read(); exec(compile(_t[:_t.index('if PART == "level":')], "neutral_definitions", "exec"), globals())
K = np.array([K0] * 3) if np.ndim(K0) == 0 else np.asarray(K0, float); w, U = np.linalg.eigh(Md(K)); S = abs(w + 2) < 1e-6; U = U[:, S]; r = dict(voxels_in_the_cell=n0, waves_at_the_meeting=int(S.sum()))
def dH(i, h=1e-5): d = np.zeros(3); d[i] = h; return (Md(K + d) - Md(K - d)) / 2 / h
v = [U.conj().T @ dH(i) @ U for i in range(3)]; r["cone_check"] = float(max(abs(v[i] @ v[j] + v[j] @ v[i] - 2 * (i == j) * SP ** 2 * np.eye(len(v[0]))).max() for i in range(3) for j in range(3)))
pairs = {}                                                                                                                                                 # each contact once
for a, (s, b, t) in enumerate(zip(net2.hS, net2.hB, net2.hT)):
    key = (int(s), int(b), tuple(np.round(t, 6))) if tuple(net2.B[s]) < tuple(net2.B[s] + t) else (int(b), int(s), tuple(np.round(-np.asarray(t), 6))); pairs.setdefault(key, []).append(a)
def bond(k, idx):
    m = np.zeros((n0, n0), complex)
    for a in idx: m[int(net2.hS[a]), int(net2.hB[a])] += sg[a] * np.exp(1j * np.dot(k, Md.disp[a])) if (int(Md.rows[a]), int(Md.cols[a])) == (int(net2.hS[a]), int(net2.hB[a])) else 0
    return m
keys = list(pairs); assert np.allclose(sum(bond(K, pairs[k]) for k in keys), Md(K)); site = lambda s: (lambda m: (m.__setitem__((s, s), 1), m)[1])(np.zeros((n0, n0), complex))
fam = dict(level=[lambda k, s=s: site(s) for s in range(n0)], hop=[lambda k, q=q: bond(k, pairs[q]) for q in keys])
def clean(F):
    rows = []
    for f in F: m = U.conj().T @ f(K) @ U; rows.append(np.concatenate([(m @ x + x @ m).ravel() for x in v]))
    A = np.array(rows).T; A = np.concatenate([A.real, A.imag]); _, s, Vt = np.linalg.svd(A, full_matrices=True); s = np.concatenate([s, np.zeros(len(F) - len(s))]) if len(s) < len(F) else s; Z = Vt[s < 1e-6]
    # drop what does nothing at the meeting
    M = np.array([(U.conj().T @ sum(c * f(K) for c, f in zip(z, F)) @ U).ravel() for z in Z]); M = np.concatenate([M.real, M.imag], 1); u, t, _ = np.linalg.svd(M, full_matrices=False); keep = t > 1e-6; return (u[:, keep].T / t[keep][:, None]) @ Z, t
ks = grid(6)
def charge_of(F, C):
    """What the sea gains from each ripple, second order, for ripples of one strength at the meeting: a table over the clean ones."""
    Q = np.zeros((len(C), len(C)))
    for k in ks:
        e, W = np.linalg.eigh(Md(k)); o = e < -2 - 1e-9; T = [W[:, ~o].conj().T @ sum(c * f(k) for c, f in zip(z, F)) @ W[:, o] for z in C]; g = 1 / (e[~o][:, None] - e[o][None, :])
        for i in range(len(C)):
            for j in range(len(C)): Q[i, j] -= 2 * float((T[i].conj() * T[j] * g).sum().real)
    return Q / len(ks) / n0
MS = {}
for nm, F in fam.items():
    C, t = clean(F); mats = [U.conj().T @ sum(c * f(K) for c, f in zip(z, F)) @ U for z in C]; sq = [float(np.sqrt(np.trace(m @ m).real / len(m))) for m in mats]; C = [z / s for z, s in zip(C, sq)]; mats = [m / s for m, s in zip(mats, sq)]; MS[nm] = (C, mats); g = np.array([[np.trace(a @ b).real / len(a) for b in mats] for a in mats]); Q = charge_of(F, C)
    r[nm] = dict(clean_ripples=len(C), overlaps=g.round(6).tolist(), sea_gain_table=Q.round(6).tolist(), own_values=np.linalg.eigvalsh(Q).tolist(), anticommute=float(max([abs(a @ b + b @ a).max() for i, a in enumerate(mats) for b in mats[:i]] + [0])) if len(mats) > 1 else None)
a_, b_ = MS["level"][1], MS["hop"][1]; r["level_with_hop_overlaps"] = [[round(np.trace(x @ y).real / len(x), 6) for y in b_] for x in a_]
json.dump(r, open(OUTK, "w"), indent=1, default=float); print(json.dumps(r, default=float))
# the four level ripples one by one, and how alike the sea finds every direction of the arrow at full strength
C, mats = MS["level"]; C = np.array(C); r["level_ripples_by_voxel"] = (C * np.sign(C[np.arange(4), abs(C).argmax(1)])[:, None]).round(4).tolist(); G = grid(8); g_ = np.random.default_rng(2); D_ = [np.eye(4)[i] for i in range(4)] + [x / np.linalg.norm(x) for x in g_.normal(size=(12, 4))]; r["full_strength"] = {}
for V_ in (1.0, 0.5, 0.25):
    rows = []
    for n in D_:
        lv = V_ * n @ C; h = bigH(G, 0.0); h[:, range(n0), range(n0)] += lv; e = np.linalg.eigvalsh(h); at = np.linalg.eigvalsh(Md(K) + np.diag(lv)); rows.append((float(e[:, :n0 // 4].sum() / len(G) / n0), float(at[n0 // 4] - at[n0 // 4 - 1]) / 2))
    e0_ = float(np.linalg.eigvalsh(bigH(G, 0.0))[:, :n0 // 4].sum() / len(G) / n0); x = np.array(rows); r["full_strength"][str(V_)] = dict(sea_gain_per_voxel=[float(x[:, 0].min() - e0_), float(x[:, 0].max() - e0_)], rest_rate=[float(x[:, 1].min()), float(x[:, 1].max())])
json.dump(r, open(OUTK, "w"), indent=1, default=float); print(json.dumps({k: r[k] for k in ("level_ripples_by_voxel", "full_strength")}))
