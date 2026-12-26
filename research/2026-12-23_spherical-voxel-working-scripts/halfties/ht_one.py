"""Q1859 and the first part of Q1860, the vacuum: how much of the ring energy of bare lines is left, and do all ring moves pull the same way?
Q1858, one electron held on one voxel: are its two spin states lowest, and how far up is the next state?
Use: ht_one.py vacuum size make | ht_one.py held size make"""
from ht_common import *
import time
what, size, make = sys.argv[1], int(sys.argv[2]), sys.argv[3]; t0 = time.time()
def ladder(H, n):
    """the n lowest levels one after the other, each with all states before it taken out, so that twins at one level can not hide"""
    if H.shape[0] < 500: return np.linalg.eigvalsh(H.toarray())[:n]
    D = H.shape[0]; V = np.zeros((D, 0), complex); out = []; up = None
    for k in range(n):
        op = H if k == 0 else sl.LinearOperator((D, D), matvec=lambda x: H@x.ravel()+up*(V@(V.conj().T@x.ravel())), dtype=complex)
        e, v = sl.eigsh(op, k=1, which='SA', v0=np.random.default_rng(k).normal(size=D).astype(complex), tol=1e-7, ncv=24); out.append(e[0]); up = 4*abs(out[0]); V = np.column_stack([V, v])
    return np.array(out)
if what == 'vacuum':
    F = Foam(size, make).space([(0,)*len(PIECES[size])]).build(steps=False); n = len(F.se)
    e = ladder(F.H(), 1)[0]; a = ladder(F.H(absolute=True), 1)[0]
    print('%d voxels, make %s: vacuum, %d states, %d seams: %.4f of the bare lines\' ring energy left; %.4f of what all signs alike would give | %.0f s' % (size, make, F.D, n, -e/n, e/a, time.time()-t0), flush=True)
    save('vacuum_%d%s' % (size, make), dict(states=F.D, seams=n, lowest=e, left=-e/n, all_signs_alike=a, share=e/a))
if what == 'held':
    # the electron on voxel 0; its line leaves the piece through a wall of the voxel farthest from it, by the port that points away most
    F = Foam(size, make); far = max(range(1, F.V), key=lambda v: np.linalg.norm(F.P[v]-F.P[0])); u = F.P[far]-F.P[0]; p = max((p for p in range(Z) if p not in F.lp[far]), key=lambda q: U[q]@u)
    F.ext = {v: ((p,) if v == far else ()) for v in range(F.V)}; F.space([tuple(int(v == 0) for v in range(F.V))]).build(steps=False); e = ladder(F.H(), 3)
    print('%d voxels, make %s: electron held on a voxel with %d ports, %d states: levels %s above the lowest | %.0f s' % (size, make, len(F.at[0]), F.D, np.round(e-e[0], 4).tolist(), time.time()-t0), flush=True)
    save('held_%d%s' % (size, make), dict(states=F.D, ports=len(F.at[0]), levels=e))
