"""(1) No mark at a voxel, also not one that changes from voxel to voxel as a wave does: solutions of H(k+Q) M = M H(k).
(2) A mark that is read across neighbors: the simplest electron on a cubic net (steps 1, cuts 1) at its balance and off it."""
import os, sys
os.environ.setdefault("AVE_SCRIPTS", "/home/user/ave-core/research/2026-12-23_spherical-voxel-working-scripts"); os.environ.setdefault("JO_OUT", "/tmp/mark/out")
sys.path.insert(0, os.environ["AVE_SCRIPTS"] + "/joint")
import numpy as np, jo_common as jo
te = jo.te; rng = np.random.default_rng(5); foam = te.Foam(*te.kelvin(3)); pl = jo.Places(foam); _, name = jo.one_voxel(foam, pl); b = np.load("/tmp/mark/out/mark.npz")["b"]
full = jo.fold(pl.table(price=6.474613), name, 24, foam.n)
bal = None
s = np.diag(np.r_[np.ones(48), -np.ones(48)]); e = -np.linalg.eigvals(s@jo.fold(pl.table(price=0.), name, 24, foam.n).at()); P = np.sort(e[abs(e.imag) < 1e-5].real)[-1]; full = jo.fold(pl.table(price=P), name, 24, foam.n)
def shifted(Q):
    """how many tables M solve H(k+Q) M = M H(k) for all k: M^+M then commutes with H(k), so M takes levels into equal levels"""
    ks = rng.normal(size=(3, 3)); d = []
    for k in ks: d.append(abs(np.linalg.eigvalsh(full.at(k + Q)) - np.linalg.eigvalsh(full.at(k))).max())
    return min(d)
for nm, c in (("H", (.5, .5, .5)), ("N", (.5, 0, 0)), ("N'", (0, .5, 0)), ("P", (.25, .25, .25)), ("any", (.13, .29, .41))): print(f"(1) a mark that changes as the wave {nm:3s}: levels at k and k+Q differ by {shifted(np.array(c)@b):.2f} steps at least, of three waves: none")
X = np.array([[0, 1], [1, 0]]); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1, -1]); I = np.eye(2); sig = [X, Y, Z]
beta = np.kron(Z, I); g5 = np.kron(X, I); al = [np.kron(X, a) for a in sig]; G5 = 1j*beta@g5                    # five that change sign with each other: al_1..3, beta, G5
H = lambda k, m=0.: sum(np.sin(q)*a for q, a in zip(k, al)) + (m + sum(1 - np.cos(q) for q in k))*beta
def S(k, r=1.):
    c = (1 + np.cos(k))/2; s = np.sin(k)/2; f = lambda i: s[i]*np.prod([c[j] for j in range(3) if j != i]); return np.prod(c)*(-1j*beta@G5) + r*sum(f(i)*(-1j*al[i]@G5) for i in range(3))*1.
sgn = np.sign(np.trace(S(np.zeros(3))@g5).real); K = rng.uniform(-np.pi, np.pi, (300, 3))
best = min((max(abs(M(k)@H(k) - H(k)@M(k)).max() for k in K), nm) for nm, M in (("plus", lambda k: S(k)), ("minus", lambda k: S(k, -1.))))
M = (lambda k: S(k)) if best[1] == "plus" else (lambda k: S(k, -1.))
print("(2) at the balance: the spread mark and the table commute to", f"{best[0]:.0e}", "; at rest it is the hand:", np.allclose(sgn*M(np.zeros(3)), g5), "; its values run from", round(min(np.linalg.eigvalsh(M(k)).min() for k in K), 3), "to", round(max(np.linalg.eigvalsh(M(k)).max() for k in K), 3))
print("    off the balance by 0.1 of a step they miss by", round(max(abs(M(k)@H(k, .1) - H(k, .1)@M(k)).max() for k in K), 3))
