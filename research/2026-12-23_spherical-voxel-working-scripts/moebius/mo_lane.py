"""Three regions whose bias has phases a third of a turn apart: what is held at the line where they meet (Q2113).

A textbook stand-in for a two-part wave with a bias that has a phase: a sheet of carbon-like sites whose bonds are uneven
in a pattern three cells wide (Hou, Chamon and Mudry 2007). Hop 1, pace 3/2 bond lengths, bias D: gap from -D to D, and
the pattern's place along the sheet is the phase of the bias. The way along the line is put in as one more term, k times
+1 on one sort of site and -1 on the other: the one term that goes with the others as the third direction must.
"""
import sys
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
import mo_lib as m

K = 4 * np.pi / (3 * np.sqrt(3))
TIES = np.array([[0, 1], [-np.sqrt(3) / 2, -0.5], [np.sqrt(3) / 2, -0.5]])   # from an A site to its three B sites


def sheet(R):
    """A six-sided flake whose edges have no loose ends and no edge waves of their own ('armchair'), middle in a ring."""
    a1, a2 = np.sqrt(3) * np.array([1, 0]), np.sqrt(3) * np.array([.5, np.sqrt(3) / 2])
    M = int(R) + 3
    g = np.array([(i, j) for i in range(-M, M + 1) for j in range(-M, M + 1)])
    ring = np.array([0.0, 1.0])                                    # from a ring's middle to an A site: one bond length
    A = g @ np.array([a1, a2]) + ring
    B = A[:, None] + TIES[None]
    nrm = np.array([[np.cos(t), np.sin(t)] for t in np.arange(3) * np.pi / 3])
    inA = abs(A @ nrm.T).max(1) <= R
    A = A[inA]
    key = {}
    Bx, ia, ib, kind = [], [], [], []
    for n, p in enumerate(A):
        for t in range(3):
            q = p + TIES[t]
            if abs(nrm @ q).max() > R:
                continue
            kq = tuple(np.rint(q * 1e4).astype(int))
            if kq not in key:
                key[kq] = len(Bx)
                Bx.append(q)
            ia.append(n)
            ib.append(key[kq])
            kind.append(t)
    B, ia, ib, kind = np.array(Bx), np.array(ia), np.array(ib), np.array(kind)
    while True:                                                    # sites that hang on by one tie, or none, are cut off
        na, nb = np.bincount(ia, minlength=len(A)), np.bincount(ib, minlength=len(B))
        ok = (na[ia] > 1) & (nb[ib] > 1)
        if ok.all():
            break
        ia, ib, kind = ia[ok], ib[ok], kind[ok]
    ua, ia = np.unique(ia, return_inverse=True)
    ub, ib = np.unique(ib, return_inverse=True)
    return A[ua], B[ub], ia, ib, kind


def waves(R, bias, phases, turn=0.3, k=0.0, count=10):
    """Lowest levels in size; phases: the bias's phase in the three regions."""
    A, B, ia, ib, kind = sheet(R)
    mid = A[ia] + TIES[kind] / 2
    reg = np.floor(((np.arctan2(mid[:, 1], mid[:, 0]) - turn) % (2 * np.pi)) / (2 * np.pi / 3)).astype(int) % 3
    ph = np.asarray(phases)[reg]
    t = 1 + 2 / 3 * bias * np.cos(K * TIES[kind, 0] + 2 * K * A[ia, 0] + ph)
    na, nb = len(A), len(B)
    X = sp.csr_matrix((t, (ia, ib)), shape=(na, nb))
    S = np.r_[np.ones(na), -np.ones(nb)]
    H = sp.bmat([[None, X], [X.T, None]]).tocsc() + sp.diags(k * S).tocsc()
    w, v = spla.eigsh(H, k=count, sigma=1.234e-7, which='LM')
    o = np.argsort(abs(w))
    w, v = w[o], v[:, o]
    x = np.r_[A, B]
    # levels in one place are mixed freely by the solver: part those below a tiny size by where they sit
    small = abs(w) < 0.02 * bias
    if small.sum() > 1 and k == 0:
        V = v[:, small]
        r2 = (np.linalg.norm(x, axis=1) < R / 2).astype(float)
        e, U = np.linalg.eigh(V.T @ (r2[:, None] * V))
        v[:, small] = V @ U[:, ::-1]
        w[small] = np.einsum('xi,xi->i', v[:, small], H @ v[:, small])
    return w, v, x, S


res = {}
G = 2 * np.pi / 3
print('--- one sheet, bias the same all over: the gap')
res['gap'] = []
for p in (0, np.pi / 3, 2 * np.pi / 3, np.pi):
    w, v, x, S = waves(45, 0.4, (p, p, p))
    inner = (v ** 2 * (np.linalg.norm(x, axis=1) < 22)[:, None]).sum(0)
    res['gap'].append(dict(phase=p, sites=[int((S > 0).sum()), int((S < 0).sum())], levels=np.sort(abs(w))[:6], first_inside=float(min([abs(a) for a, b in zip(w, inner) if b > 0.2] or [np.nan]))))
    print('  phase %3.0f: %d and %d sites, smallest levels %s; smallest of those that reach the inside %.3f' % (np.degrees(p), *res['gap'][-1]['sites'], np.sort(abs(w))[:6].round(4), res['gap'][-1]['first_inside']))
print('--- three regions')
rows = []
cases = [('one hand', (0, G, 2 * G)), ('other hand', (0, -G, -2 * G)), ('flat, 0 and 60 and 120', (0, G / 2, G)), ('flat, 0 and 120 and 0', (0, G, 0))]
for bias, R in ((0.4, 60), (0.3, 75), (0.2, 100)):
    for tag, ph in cases:
        for turn in ((0.3, 0.8) if bias == 0.4 else (0.3,)):
            w, v, x, S = waves(R, bias, ph, turn)
            r = np.linalg.norm(x, axis=1)
            inner = (v ** 2 * (r < R / 2)[:, None]).sum(0)
            wide = 1.5 / bias
            held = [k for k in range(len(w)) if inner[k] > 0.9 and abs(w[k]) < 0.45 * bias]
            row = dict(bias=bias, R=R, case=tag, turn=turn, sites=len(x), held=len(held))
            if held:
                k = held[0]
                p = v[:, k] ** 2
                row.update(level=float(w[k]), sort=float((p * S).sum()), rms=float(np.sqrt((p * r ** 2).sum()) / wide), half_within=float(np.interp(0.5, np.cumsum(p[np.argsort(r)]), np.sort(r)) / wide))
            row['others'] = [[float(w[k]), float(inner[k])] for k in range(len(w)) if k not in held and abs(w[k]) < 0.45 * bias]
            rows.append(row)
            print('  bias %.1f, radius %d, %-24s turned %.1f: %d held at the line' % (bias, R, tag, turn, len(held)) +
                  (', level %.1e, all on sort %+.4f, root mean square size %.2f, half of it within %.2f widths (hbar c over bias)' % (row['level'], row['sort'], row['rms'], row['half_within']) if held else '') +
                  '; others below half the bias: %s' % [('%.1e' % a, '%.2f inside' % b) for a, b in row['others']])
res['regions'] = rows
print('--- along the line')
rows = []
for tag, ph in cases[:2]:
    for k in (-0.1, -0.05, 0.05, 0.1):
        w, v, x, S = waves(60, 0.4, ph, 0.3, k, 14)
        r = np.linalg.norm(x, axis=1)
        inner = (v ** 2 * (r < 30)[:, None]).sum(0)
        held = [float(w[n]) for n in range(len(w)) if inner[n] > 0.9 and abs(w[n]) < 0.45 * 0.4]
        rows.append(dict(case=tag, k=k, levels=held))
        print('  %-10s k %+.2f: levels held at the line %s' % (tag, k, ['%.6f' % y for y in held]))
res['along'] = rows
res['width_fm'] = m.HBAR * m.C / (0.51099895e6 * m.Q) * 1e15
print('  width for the electron\'s weight: %.1f fm, %.1e voxels at 3.5e-29 m' % (res['width_fm'], res['width_fm'] * 1e-15 / m.D))
m.save('lane', res)
