"""Which makes of voxel give ends that exclude? Lowest levels of two electrons, with and without a minus put in by hand, and the trade itself worked out on a star of three walls.
Makes: B plain ties near first, plain walls; C turned ties, turned walls; D plain ties near first, turned walls; E turned ties, plain walls."""
import sys
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from mk import Piece, EPS, SIG

class Mixed(Piece):
    def __init__(self, name, make):
        inside = {"B": "B", "C": "C", "D": "B", "E": "C"}[make]
        super().__init__(name, inside)
        turned_walls = make in "CD"
        self.Kw = [((np.einsum("k,kab->ab", self.dir[i, w], SIG) @ EPS) if turned_walls else EPS + 0j) / np.sqrt(2) for w, (i, j) in enumerate(self.walls)]

def low(p, g, t, minus, k=8):
    s = np.concatenate([g, t])
    h = sp.csr_matrix((-p.D * s[p.L] * (p.S if minus else 1), (p.R, p.C)), shape=(p.size,) * 2)
    if p.size < 4000: return np.linalg.eigvalsh(h.toarray())[:k]
    return np.sort(eigsh(h, k=k, which="SA", tol=1e-9, ncv=60)[0])

def trade(turned_in, turned_wall, rng):
    """Way 1: first electron out by a, second in from b and out by c. Way 2: first out by c, second out by a. The first result over the second, as a sign times a swap with turned spins."""
    n = [v / np.linalg.norm(v) for v in rng.normal(size=(3, 3))]
    tie = lambda d, turned: ((np.einsum("k,kab->ab", d / np.linalg.norm(d), SIG) @ EPS) if turned else EPS + 0j) / np.sqrt(2)
    Ka, Kb, Kc = (tie(v, turned_wall) for v in n)                      # [half in the voxel, half beyond the wall]
    Kab, Kcb, Kac = tie(n[0] - n[1], turned_in), tie(n[2] - n[1], turned_in), tie(n[0] - n[2], turned_in)
    # electron 1 on the voxel with its half s1 at port b, electron 2 beyond b with its half s2
    first = np.einsum("xs,xA,yt,zy,zw,wC->ACst", Kab.conj(), Ka, Kb.conj(), Kab, Kac.conj(), Kc)      # 1 to A, 2 to C
    second = np.einsum("xs,xC,yt,zy,wz,wA->ACst", Kcb.conj(), Kc, Kb.conj(), Kcb, Kac.conj(), Ka)     # 1 to C, 2 to A
    E = (second.reshape(4, 4) @ np.linalg.inv(first.reshape(4, 4)))    # takes what is at A and C to what is at A and C after the trade
    swap = np.eye(4).reshape(2, 2, 2, 2).transpose(1, 0, 2, 3).reshape(4, 4)
    M = (swap @ E).reshape(2, 2, 2, 2)                                 # = eta * V(A->C) x V'(C->A), as [C-part... ]
    u, s, v = np.linalg.svd(M.transpose(0, 2, 1, 3).reshape(4, 4))
    V, W = u[:, 0].reshape(2, 2) * np.sqrt(s[0]), v[0].reshape(2, 2) * np.sqrt(s[0])
    assert s[1] < 1e-9 * s[0]
    return np.trace(W @ V) / 2, np.linalg.norm(W @ V - np.eye(2) * np.trace(W @ V) / 2)

if __name__ == "__main__":
    rng = np.random.default_rng(1)
    for a, b, label in ((0, 0, "plain ties, plain walls"), (1, 1, "turned ties, turned walls"), (0, 1, "plain ties, turned walls"), (1, 0, "turned ties, plain walls")):
        z = [trade(a, b, rng) for _ in range(500)]
        print("the trade,", label, ": sign", sorted({complex(np.round(q[0], 8)) for q in z}, key=lambda c: c.real), " rest %.1e" % max(q[1] for q in z), flush=True)
    for name in sys.argv[1].split(","):
        for make in "BCDE":
            p = Mixed(name, make).build(2)
            r = np.random.default_rng(5)
            t = r.uniform(.5, 1.5, len(p.walls)); g = r.uniform(.5, 1.5, len(p.seams))
            for x in (0., .3, 1.):
                print(name, make, "ring moves %.1f of steps:" % x, "no minus", np.round(low(p, x * g, t, False)[:6], 4), "| extra minus", np.round(low(p, x * g, t, True)[:6], 4), flush=True)
