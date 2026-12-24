"""The four-port net with all ports alike and two inside states on each voxel, one of which changes sign in a mirror. Lengths in contact lengths, energies in plain hops.
States of one repeat, in order: voxel kind (A, B), inside state (plain, turned), spin (up, down)."""
import itertools, numpy as np
RT3 = np.sqrt(3.0); E4 = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / RT3; SG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex); G = 2 * np.pi * np.linalg.inv(np.array([E4[0] - E4[i] for i in (1, 2, 3)])).T; VOL = abs(np.linalg.det([E4[0] - E4[i] for i in (1, 2, 3)])); TZ = np.diag([1., 1, -1, -1, 1, 1, -1, -1]).astype(complex)
def hops(s):
    """Row state, column state, step from the row's voxel to the column's, amplitude: one entry for each nonzero part."""
    out = []
    for kind in (0, 1):
        for e in E4 * (1 if kind == 0 else -1):
            swap = 1j * s * np.tensordot(e, SG, 1)
            for i, j, m in ((0, 0, -np.eye(2)), (1, 1, np.eye(2)), (0, 1, swap), (1, 0, swap)):
                for a, b in itertools.product(range(2), repeat=2):
                    if m[a, b] != 0: out.append((4 * kind + 2 * i + a, 4 * (1 - kind) + 2 * j + b, e, complex(m[a, b])))
    return tuple(np.array(x) for x in zip(*out))
def matrix(h, M, ks):
    Ro, Co, St, Am = h; ks = np.atleast_2d(ks); ph = np.exp(1j * ks @ St.T) * Am; H = np.zeros((len(ks), 8, 8), complex); np.add.at(H, (slice(None), Ro, Co), ph); return H + M * TZ
def slopes(h, M, k):
    Ro, Co, St, Am = h; ph = np.exp(1j * St @ k) * Am; put = lambda c: (lambda m: (np.add.at(m, (Ro, Co), ph * c), m)[1])(np.zeros((8, 8), complex)); return put(1) + M * TZ, [put(1j * St[:, i]) for i in range(3)], [[put(-St[:, i] * St[:, j]) for j in range(3)] for i in range(3)]
def second(h, M, k, sel):
    """Second-order matrices of the chosen levels in the three momenta, order kept: the even part gives inertia, the odd part the magnet."""
    H, v, w = slopes(h, M, k); e, U = np.linalg.eigh(H); rest = [i for i in range(8) if i not in sel]; P, Q = U[:, sel], U[:, rest]; g = 1 / (e[sel].mean() - e[rest])
    return e, np.array([[P.conj().T @ w[i][j] @ P / 2 + (P.conj().T @ v[i] @ Q * g) @ (Q.conj().T @ v[j] @ P) for j in range(3)] for i in range(3)])
def crowded(N, strength):
    """Points over one repeat, crowding smoothly at the middle, and their weights (they add to 1)."""
    u = (np.arange(N) + .5) / N; g = u - strength / (2 * np.pi) * np.sin(2 * np.pi * u); w = 1 - strength * np.cos(2 * np.pi * u); P = np.array(list(itertools.product(range(N), repeat=3))); return g[P] @ G, w[P].prod(1) / N ** 3
