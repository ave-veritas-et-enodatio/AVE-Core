"""Looked at after the lines were worked, with no line on it: light's own inertia on the way in of a
new bubble at a regular corner, and the exponent from its hump down to where it is some way open."""
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

import ho_added as a
import ho_common as h

al, be = a.corner(np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(8))


def table(s):
    ec, k = al / s**2, be * s
    n2 = 0.5 * np.sqrt(4 * k.mean() / (2 * ec.mean()))
    N = max(2, min(int(4.5 * np.sqrt(n2)) + 3, int(np.sqrt(900 / ec.min())) + 1))
    ax = np.arange(-N, N + 1)
    n = np.stack(np.meshgrid(ax, ax, ax, indexing="ij"), -1).reshape(-1, 3)
    n = np.column_stack([n, -n.sum(1)])
    n = n[abs(n[:, 3]) <= N]
    pos = {tuple(m): i for i, m in enumerate(n[:, :3])}
    hop = sp.csr_matrix((len(n),) * 2)
    for i, j in a.PAIRS:
        m = n.copy()
        m[:, i] += 1
        m[:, j] -= 1
        ok = np.nonzero(np.all(abs(m) <= N, axis=1))[0]
        to = [pos[tuple(q)] for q in m[ok][:, :3]]
        T = sp.csr_matrix((np.ones(len(ok)), (to, ok)), shape=(len(n),) * 2)
        hop = hop + 0.5 * (T + T.T)
    q2 = (n**2).sum(1)
    H = sp.diags(ec[0] * q2 + 6 * k[0]) - k[0] * hop
    dH = sp.diags(-2 * ec[0] / s * q2 + 6 * be[0]) - be[0] * hop
    e, v = spla.eigsh(H.tocsr(), k=1, which="SA", tol=1e-10, v0=np.exp(-q2 / (4 * n2 + 0.3)))
    v = v[:, 0]
    x = dH @ v
    x -= v * (v @ x)
    M = (H - e[0] * sp.identity(len(n))).tocsr()
    op = spla.LinearOperator(M.shape, matvec=lambda z: M @ z + 50 * v * (v @ z), dtype=float)
    a1 = spla.cg(op, x, rtol=1e-9, maxiter=5000)[0]
    a2 = spla.cg(op, a1, rtol=1e-9, maxiter=5000)[0]
    return e[0], 2 * a1 @ a2


ss = np.array([0.02, 0.035, 0.05, 0.06, 0.07, 0.08, 0.09, 0.1, 0.12, 0.15, 0.2, 0.27, 0.35, 0.5])
r = np.array([table(s) for s in ss])
x = np.linspace(ss[0], ss[-1], 3000)
E, M = np.interp(x, ss, r[:, 0]), np.interp(x, ss, r[:, 1])
print("side, level, light's own inertia (hbar / c d)")
for s, q in zip(ss, r):
    print(f"  {s:5.3f} {q[0]:8.3f} {q[1]:8.3f}")
for end in (0.3, 0.5):
    low = np.interp(end, ss, r[:, 0])
    on = (E > low) & (x < end)
    print(f"exponent from the hump to a side of {end}, level {low:.1f} beats on both sides: "
          f"{np.trapezoid(np.sqrt(2 * M * np.maximum(E - low, 0)) * on, x):.2f}")
