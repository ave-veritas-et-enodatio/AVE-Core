"""Fixed lines Q90, Q91 and Q98: which ripple the sea wants most, which kind of port makes it, and whether the electric push could.
Usage: ripple_tests.py <folder holding cp_bloch.py> <hands_tests.py> <link_tests.py> <linkage_tests.py> <out json> <k points a side> <folder of align_defs.py and neutral_tests.py>
A pattern is 16 numbers for the voxels' levels and 32 for the contacts' strengths, times a wave of wave-vector q. Second-order answers of the filled sea; nothing is stepped in time."""
import os, sys, json, itertools, numpy as np
OUTK = sys.argv[5]; NK = int(sys.argv[6]); _t = open(os.path.join(sys.argv[7], "neutral_tests.py")).read(); exec(compile(_t[:_t.index('if PART == "level":')], "neutral_definitions", "exec"), globals())
K = np.array([K0] * 3) if np.ndim(K0) == 0 else np.asarray(K0, float); w, U = np.linalg.eigh(Md(K)); U = U[:, abs(w + 2) < 1e-6]; r = dict(meeting=int(U.shape[1]))
def dH(i, h=1e-5): d = np.zeros(3); d[i] = h; return (Md(K + d) - Md(K - d)) / 2 / h
v = [U.conj().T @ dH(i) @ U for i in range(3)]
pairs = {}
for a, (s, b, t) in enumerate(zip(net2.hS, net2.hB, net2.hT)):
    key = min((int(s), int(b), tuple(np.round(t, 4) + 0.0)), (int(b), int(s), tuple(np.round(-np.asarray(t), 4) + 0.0))); pairs.setdefault(key, []).append(a)
keys = list(pairs); nb = len(keys); disp = np.asarray(Md.disp); rows, cols = np.asarray(Md.rows, int), np.asarray(Md.cols, int); amps = np.asarray(Md.amps); of = np.zeros(len(rows), int)
idx = {}                                                                                                     # which contact each entry of the matrix belongs to
for j, k in enumerate(keys): idx[(k[0], k[1], tuple(np.round(k[2], 4) + 0.0))] = j; idx[(k[1], k[0], tuple(np.round(-np.asarray(k[2]), 4) + 0.0))] = j
for i in range(len(rows)):
    for sgn in (1, -1):
        q = (int(rows[i]), int(cols[i]), tuple(np.round(sgn * disp[i], 4) + 0.0))
        if q in idx: of[i] = idx[q]; break
    else: raise SystemExit("entry without a contact")
print("contacts", nb, "entries", len(rows), "of each", np.bincount(of, minlength=nb).tolist(), flush=True); assert nb == 2 * n0 and all((of == j).sum() == 2 for j in range(nb)); r["contacts_in_the_cell"] = nb
def H(ks): m = np.zeros((len(ks), n0, n0), complex); ph = np.exp(1j * ks @ disp.T) * amps; [np.add.at(m, (slice(None), rows[i], cols[i]), ph[:, i]) for i in range(len(rows))]; return m
ends, half = np.zeros((nb, 2), int), np.zeros((nb, 3))
for i in range(len(rows)): ends[of[i]] = (rows[i], cols[i]); half[of[i]] = disp[i] / 2                                    # last entry of each contact: row voxel, column voxel, cells between
occ = n0 // 4; F0 = grid(NK)
def answer(q):
    """48 by 48: minus the change of (charge at each voxel, flow through each contact) per change of (level, strength), per cell."""
    e1, W1 = np.linalg.eigh(H(F0)); e2, W2 = (e1, W1) if not np.any(q) else np.linalg.eigh(H(F0 + q)); mid = np.exp(1j * (F0 + q / 2) @ disp.T) * amps; P = np.zeros((n0 + nb, n0 + nb), complex)
    for A, B in ((slice(0, occ), slice(occ, n0)), (slice(occ, n0), slice(0, occ))):
        a, b = W1[:, :, A], W2[:, :, B].conj(); g = 1 / abs(e2[:, B][:, :, None] - e1[:, A][:, None, :]); lv = np.einsum("ksn,ksm->ksnm", b, a); ct = np.zeros((len(F0), nb) + lv.shape[2:], complex)
        for i in range(len(rows)): ct[:, of[i]] += mid[:, i, None, None] * b[:, rows[i], :, None] * a[:, cols[i], None, :]
        T = np.concatenate([lv, ct], 1); T = (T * np.sqrt(g)[:, None]).transpose(1, 0, 2, 3).reshape(n0 + nb, -1); P += T.conj() @ T.T
    return P / len(F0)
def pattern(k, x): m = np.diag(x[:n0]).astype(complex); ph = np.exp(1j * disp @ k) * amps; np.add.at(m, (rows, cols), ph * x[n0:][of]); return m
def kind(space, q):
    """Do all the patterns of this space (columns) give a clean rest rate at the meeting? Returns the rest rate for a pattern of unit mean square, and how far from clean."""
    if np.any(q): return dict(clean=False, why="repeats differently from the net's own cell")
    B = space; M = [U.conj().T @ pattern(K, B[:, i]) @ U for i in range(B.shape[1])]; herm = []
    for m in M: herm += [(m + m.conj().T) / 2, (m - m.conj().T) / 2j]
    size = max(np.linalg.norm(m, 2) for m in herm); off = max(np.linalg.norm(m @ x + x @ m, 2) for m in herm for x in v); return dict(clean=bool(size > 1e-6 and off < 1e-6 * max(size, 1)), strength_at_the_meeting=float(size), off=float(off))
Qs = [np.array(f) @ net2.G for f in itertools.product((0, .25, .5, .75), repeat=3)]; Qs = [q if abs(q).max() > 1e-12 else q * 0 for q in Qs]
def joins(q): m = np.zeros((nb, n0), complex); np.add.at(m, (np.arange(nb), ends[:, 0]), np.exp(-1j * half @ q)); np.add.at(m, (np.arange(nb), ends[:, 1]), np.exp(1j * half @ q)); return m
best = {k: [] for k in ("levels", "own_flow", "charge_plus", "charge_minus", "charge_only_port_answers")}; neg = 1.0
for iq, q in enumerate(Qs):
    P = answer(q); L, B = P[:n0, :n0], P[n0:, n0:]
    for nm, m in (("levels", L), ("own_flow", B)): x, y = np.linalg.eigh(m); neg = min(neg, float(x[0])); best[nm].append((x, y, iq))
    M = joins(q); V = np.zeros_like(P); V[n0:, :n0] = M; V[:n0, n0:] = M.conj().T; x, y = np.linalg.eigh(P); s = (y * np.sqrt(np.clip(x, 0, None))) @ y.conj().T; x, y = np.linalg.eigh(-s @ V @ s); keep = V @ s @ y
    best["charge_plus"].append((x, keep, iq)); best["charge_minus"].append((-x[::-1], keep[:, ::-1], iq)); z = np.linalg.eigvals(-M @ P[:n0, n0:]); best["charge_only_port_answers"].append((np.sort(z.real[abs(z.imag) < 1e-9]), None, iq))
r["least_answer_anywhere"] = neg
for nm in best:
    lst = sorted(best[nm], key=lambda t: -t[0][-1]); x, y, iq = lst[0]; top = float(x[-1]); d = dict(largest=top, threshold=1 / top, at_q=[int(4 * f) for f in list(itertools.product((0, .25, .5, .75), repeat=3))[iq]], next_periods=[(float(a[0][-1]), a[2]) for a in lst[1:6]], own_period=[float(t) for t in best[nm][0][0][-8:]])
    if nm == "charge_only_port_answers": d["most_negative"] = float(min(a[0][0] for a in best[nm])); r[nm] = d; continue
    n_same = int((x > top - 1e-6).sum()); sp = y[:, -n_same:]; full = np.zeros((n0 + nb, n_same), complex)
    if nm == "levels": full[:n0] = sp
    elif nm == "own_flow": full[n0:] = sp
    else: full = sp / np.linalg.norm(sp, axis=0)
    d.update(patterns_alike=n_same, kind=kind(full, Qs[iq])); x0, y0, _ = best[nm][0]; j = len(x0); groups = []
    while j > 0 and len(groups) < 6:
        i = j - 1
        while i > 0 and x0[i - 1] > x0[j - 1] - 1e-6: i -= 1
        f = np.zeros((n0 + nb, j - i), complex); f[(slice(0, n0) if nm == "levels" else slice(n0, None) if nm == "own_flow" else slice(None))] = y0[:, i:j]; f /= np.linalg.norm(f, axis=0); groups.append(dict(answer=float(x0[j - 1]), alike=j - i, **kind(f, Qs[0]))); j = i
    d["own_period_groups"] = groups; r[nm] = d
json.dump(r, open(OUTK, "w"), indent=1, default=float); print(json.dumps(r, default=float))
