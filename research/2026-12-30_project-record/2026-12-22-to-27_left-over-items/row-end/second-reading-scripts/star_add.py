"""The same star, but with a unit for every row through the voxel (1, 1, 2, 2, 3, 3 units for 1 to 6 lines, added up in full), instead of one unit at most."""
import sys, itertools
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from star import stars
EPS = np.zeros((3, 3, 3))
for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
    EPS[a, b, c], EPS[a, c, b] = 1, -1
L1 = -1j * EPS
Ls, up = [np.zeros((3, 1, 1), complex), L1], [np.eye(3).reshape(1, 3, 3)]                # up[u][old, arrow, new]
for u in (1, 2):
    d = 2 * u + 1
    tot = np.array([np.kron(Ls[u][a], np.eye(3)) + np.kron(np.eye(d), L1[a]) for a in range(3)])
    C = sum(t @ t for t in tot)
    assert np.abs(C.imag).max() < 1e-10
    e, w = np.linalg.eigh(C.real)
    B = w[:, np.abs(e - (u + 1) * (u + 2)) < 1e-6]
    assert B.shape[1] == 2 * u + 3
    up.append(B.reshape(d, 3, -1))
    Ls.append(np.array([B.T @ t @ B for t in tot]))
def star_tables(n):
    z = len(n)
    start, size, blocks = {}, 0, {}
    for s in range(1 << z):
        k = bin(s).count("1"); u = (k + 1) // 2
        start[s] = size; blocks[s] = (u, [a for a in range(z) if s >> a & 1]); size += (2 * u + 1) * 3 ** k
    diagE, diagU = np.zeros(size), np.zeros(size)
    rows, cols, vals, wrows = {"plain": [], "port": []}, [], {"plain": [], "port": []}, []
    R_, C_, V_, S_ = [], [], [], []
    cont = []
    for s in range(1 << z):
        u, on = blocks[s]; k = len(on); d = 2 * u + 1
        n_s = d * 3 ** k
        diagE[start[s]:start[s] + n_s] = k + k % 2
        diagU[start[s]:start[s] + n_s] = k + u
        # contacts: rolling, L_u . T L_1 on each wall with a line
        H = sp.csr_matrix((n_s, n_s))
        for p, a in enumerate(on):
            T = 2 * np.outer(n[a], n[a]) - np.eye(3)
            for x in range(3):
                Lx = sum(T[x, y] * L1[y] for y in range(3))
                H = H + sp.kron(sp.csr_matrix(Ls[u][x]), sp.kron(sp.kron(sp.identity(3 ** p), sp.csr_matrix(Lx)), sp.identity(3 ** (k - 1 - p))), "csr")
        assert k == 0 or abs(H.imag).max() < 1e-12
        cont.append(H.real)
        for a in range(z):
            if s >> a & 1:
                continue
            t = s | 1 << a
            ut, ont = blocks[t]; p = ont.index(a)
            # center: a unit joins if it has no loose end (k even); arrow from the wall into the center: -n
            cen = np.tensordot(up[u], -n[a], (1, 0)) if k % 2 == 0 else np.eye(d)                 # old, new
            # outer voxel: arrow along n, put at place p
            left, right = 3 ** p, 3 ** (k - p)
            out = sp.kron(sp.kron(sp.identity(left), sp.csr_matrix(n[a].reshape(3, 1))), sp.identity(right), "csr")   # new x old
            M = sp.kron(sp.csr_matrix(cen.T), out).tocoo()
            R_.append(M.row + start[t]); C_.append(M.col + start[s]); V_.append(M.data); S_.append(np.full(M.nnz, (-1.) ** bin(s & ((1 << a) - 1)).count("1")))
    R_, C_, V_, S_ = map(np.concatenate, (R_, C_, V_, S_))
    mv = {}
    for r, v in (("plain", V_), ("port", V_ * S_)):
        A = sp.csr_matrix((v, (R_, C_)), (size, size)); mv[r] = A + A.T
    return size, diagE, diagU, sp.block_diag(cont, "csr"), mv
def low(H):
    if H.shape[0] < 1500:
        return np.linalg.eigvalsh(H.toarray())[0]
    return spl.eigsh(H, k=1, which="SA", v0=np.random.default_rng(1).normal(size=H.shape[0]), tol=1e-11, ncv=40, return_eigenvectors=False)[0]
if __name__ == "__main__":
    for name, n in stars.items():
        size, dE, dU, C, mv = star_tables(n)
        c = n @ n.T
        print("%s: size %d, sum of the cosines over pairs %+.3f" % (name, size, (c.sum() - len(n)) / 2), flush=True)
        for E, U in ((1., 1.), (0., 1.), (4., 1.), (14., 1.)):
            line = []
            for J in (0., .7, 1.5, 5.):
                H = sp.diags(E * dE + U * dU) + J * C
                for g in (.3, 1.):
                    line.append("%+.1e" % (low(H - g * mv["port"]) - low(H - g * mv["plain"])))
            print("   E %4.1f U %.0f | port minus plain at J 0, .7, 1.5, 5 (moves .3 and 1 each): %s" % (E, U, " ".join(line)), flush=True)
