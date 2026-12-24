"""Face-centred net: links that are clean up to a mere shift of the meeting place
(first-order action = rest-rate part + sum_i a_i G_i + uniform level).  Do such links made of
static contact angles (with or without real patterns) split the copies?  Then an exact check
on the full 8x8 matrix."""
import numpy as np, io, contextlib, itertools
with contextlib.redirect_stdout(io.StringIO()):
    import d_fcc as F
    import d2_fcc_angles as A2
np.set_printoptions(precision=5, suppress=True, linewidth=170)
n = F.n; flat = F.flat; split = F.split; Gn = F.Gn
def clean_up_to_shift(mats):
    # unknowns: coefficients c (len mats) and a_1..a_3, e (uniform); constraint: sum c V - R(sum c V) - sum a_i G_i - e 1 = 0
    rows = [flat(V - split(V)[0]) for V in mats] + [-flat(g) for g in Gn] + [-flat(np.eye(n, dtype=complex))]
    N = np.array(rows)
    u, sv, vt = np.linalg.svd(N.T, full_matrices=True)
    co = vt[int(np.sum(sv > 1e-7)):]
    out = []
    for cc in co:
        V = sum(c * M for c, M in zip(cc[:len(mats)], mats))
        R = split(V)[0]
        if np.abs(R).max() > 1e-7:
            out.append((cc, R))
    if not out: return [], []
    C = np.array([flat(R) for cc, R in out]); u, sv, vt = np.linalg.svd(C, full_matrices=False)
    r = int(np.sum(sv > 1e-7))
    basisR = [sum(a * b[1] for a, b in zip(u[:, i] / sv[i], out)) for i in range(r)]
    basisC = [sum(a * b[0] for a, b in zip(u[:, i] / sv[i], out)) for i in range(r)]
    return basisR, basisC
def contrast(cl, trials=4000):
    rg = np.random.default_rng(9); best = 0; arg = None; wbest = None
    for t in range(trials):
        w = rg.normal(size=len(cl)); Mx = sum(x * y for x, y in zip(w, cl))
        ev = np.sort(np.abs(np.linalg.eigvalsh((Mx + Mx.conj().T) / 2)))
        cc = (ev[-1] - ev[0]) / (ev[-1] + ev[0])
        if cc > best: best, arg, wbest = cc, ev, w
    return best, arg, wbest
for name, mats in (("real patterns (levels, strengths)", F.lev + F.con), ("static contact angles", A2.ang), ("all three", F.lev + F.con + A2.ang)):
    bR, bC = clean_up_to_shift(mats)
    b, ev, w = contrast(bR) if bR else (0, None, None)
    print(f"{name:36s}: links clean up to a shift: {len(bR)}; largest contrast of the copies {b:.4f}", "" if ev is None else f" rates {np.round(ev[::4], 4)}")
# exact check with the full matrix: take the all-three mixture of largest contrast
bR, bC = clean_up_to_shift(F.lev + F.con + A2.ang)
b, ev, w = contrast(bR)
if b > 1e-6:
    cc = sum(x * y for x, y in zip(w, bC))
    lev = cc[:8]; ds = cc[8:56]; th = cc[56:104]
    scale = 0.02 / np.sqrt(np.sum(cc[:104] ** 2))
    def Hfull(k):
        h = np.zeros((8, 8), complex)
        for bi, (c, di) in enumerate(F.bonds):
            q = np.array(c) + F.dirs[di]; j = F.cid[tuple(np.mod(q, 2))]; i = F.cid[c]
            amp = F.sign[bi] * (1 + scale * ds[bi]) * np.exp(1j * scale * th[bi]) * np.exp(1j * k @ (F.dirs[di] @ F.a))
            h[i, j] += amp; h[j, i] += np.conj(amp)
        return h + np.diag(scale * lev)
    # minimise the least |E - mean| near the meeting
    def f(k):
        e = np.linalg.eigvalsh(Hfull(k)); return e[4] - e[3]
    k = F.k.copy(); step = 0.01
    for it in range(800):
        cur = f(k); mv = None
        for s in itertools.product((-1, 0, 1), repeat=3):
            kk = k + step * np.array(s); g = f(kk)
            if g < cur - 1e-15: cur, mv = g, kk
        if mv is None: step /= 2
        else: k = mv
        if step < 1e-10: break
    e = np.linalg.eigvalsh(Hfull(k))
    print("full matrix at the place of least gap (shift of place", np.round(k - F.k, 5), "): levels", np.round(e, 6))
    print("first-order prediction for the copies' rates at this size:", np.round(scale * ev[::4], 6))
