"""The four-port net with one odd port to a voxel and a hop to second neighbors that the charge's spin steers (Fu, Kane and Mele's kind). Lengths in contact lengths, energies in plain hops.
Voxels sit on whole-number places, a contact being (1,1,1) and its like; the 2 kinds are A (even places) and B."""
import itertools, numpy as np
D4 = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]); SG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex); RT3 = np.sqrt(3.0)
def is_A(x): return all(c % 2 == 0 for c in x) and sum(x) % 4 == 0
class Net:
    """cell: three rows of whole numbers that repeat the pattern; odd: a function from an A voxel's place to which of its four contacts (0 to 3) is the odd one."""
    def __init__(self, cell, odd):
        self.cell = np.array(cell, int); inv = np.linalg.inv(self.cell.astype(float)); m = int(abs(self.cell).sum()) + 2; home = lambda x: tuple(int(c) for c in np.rint((np.array(x) @ inv - np.floor(np.array(x) @ inv + 1e-9)) @ self.cell)); self.home = home
        n = abs(int(round(np.linalg.det(self.cell)))) // 16; A = sorted({home(x) for x in itertools.product(range(-m, m), repeat=3) if is_A(x)} if n > 1 else {(0, 0, 0)}); assert len(A) == n, (len(A), n); B = []
        for a in A: b = home(np.array(a) + D4[0]); B.append(b)
        self.v = A + B; at = {x: i for i, x in enumerate(self.v)}; self.at = at; assert len(at) == 2 * n; self.n = 2 * n; self.nA = n; self.vol = abs(np.linalg.det(self.cell)) / RT3 ** 3; self.G = 2 * np.pi * np.linalg.inv(self.cell / RT3).T
        self.oddof = {a: odd(a) for a in A}; oB = {}
        for a in A: b = home(np.array(a) + D4[self.oddof[a]]); assert b not in oB, "two odd ports on one voxel"; oB[b] = self.oddof[a]
        self.plain, self.oddh, self.steer = [], [], []                                     # (row voxel, column voxel, step, two-by-two, path: list of (contact step, its middle seen from the row voxel))
        for i, x in enumerate(self.v):
            sg = 1 if i < n else -1; od = self.oddof[x] if sg > 0 else oB[x]
            for a in range(4):
                e = sg * D4[a]; j = at[home(np.array(x) + e)]; (self.oddh if a == od else self.plain).append((i, j, e / RT3, np.eye(2, dtype=complex), [(e / RT3, e / RT3 / 2)]))
                for b in range(4):
                    if b == a: continue
                    f = -sg * D4[b]; j2 = at[home(np.array(x) + e + f)]; self.steer.append((i, j2, (e + f) / RT3, 1j * np.tensordot(np.cross(e, f) / 3.0, SG, 1), [(e / RT3, e / RT3 / 2), (f / RT3, (e + f / 2) / RT3)]))
    def hops(self, p, s): return [(h, 1.0) for h in self.plain] + [(h, p) for h in self.oddh] + [(h, s) for h in self.steer]
    def arrays(self, p, s):
        """All hops as arrays: row state, column state, step, amplitude."""
        R, C, S, M = [], [], [], []
        for (i, j, st, m, _), w in self.hops(p, s):
            for a in range(2):
                for b in range(2):
                    if m[a, b] != 0: R.append(2 * i + a); C.append(2 * j + b); S.append(st); M.append(w * m[a, b])
        return np.array(R), np.array(C), np.array(S), np.array(M)
def matrix(arr, ks, n):
    R, C, S, M = arr; ks = np.atleast_2d(ks); ph = np.exp(1j * ks @ S.T) * M; H = np.zeros((len(ks), n, n), complex); np.add.at(H, (slice(None), R, C), ph); return H
def slopes(arr, k, n):
    """The matrix, its three slopes and second slopes at one momentum."""
    R, C, S, M = arr; ph = np.exp(1j * S @ k) * M; put = lambda c: (lambda m: (np.add.at(m, (R, C), ph * c), m)[1])(np.zeros((n, n), complex)); return put(1), [put(1j * S[:, i]) for i in range(3)], [[put(-S[:, i] * S[:, j]) for j in range(3)] for i in range(3)]
def second(arr, k, n, sel):
    """Second-order matrix of the chosen levels in the three momenta, order kept: even part gives inertia, odd part the magnet."""
    h, v, w = slopes(arr, k, n); e, U = np.linalg.eigh(h); rest = [i for i in range(n) if i not in sel]; P, Q = U[:, sel], U[:, rest]; g = 1 / (e[sel].mean() - e[rest]); D = np.array([[P.conj().T @ w[i][j] @ P / 2 + (P.conj().T @ v[i] @ Q * g) @ (Q.conj().T @ v[j] @ P) for j in range(3)] for i in range(3)]); return e, D, [P.conj().T @ x @ P for x in v]
