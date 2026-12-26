"""Added after an independent check of 26 December (its points N1 and N2): the net with 24 neighbors, with an electron's halves on the net's OWN wires.
(a) bare wires: how many weightless kinds; (b) what the pattern of three phases does there: tie at rest, tie of slow waves, tie at the other weightless kinds;
(c) wires that mix the two halves, plainly or with the three phases: levels of a wave in time, and the sign of each level's weight (mirror test).
Slow and fast waves, small signal, nothing stepped in time."""
import itertools, sys
import numpy as np
from numpy.linalg import eig, eigvals, eigvalsh, inv, norm, svd
om = np.exp(2j*np.pi/3); I2 = np.eye(2); s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
Q24 = np.array([a*np.eye(4)[i] for i in (3, 0, 1, 2) for a in (1, -1)] + [np.array(b)/2 for b in itertools.product((1, -1), repeat=4)])   # x, y, z, beat; the first two are the own next and last beat
phase24 = np.array([0]*8 + [1 if np.prod(q) > 0 else 2 for q in Q24[8:]]); w24 = om**phase24
Q8 = np.array([a*np.eye(4)[i] for i in (3, 0, 1, 2) for a in (1, -1)])
_v = np.array([[np.cos(2*np.pi*k/5), np.sin(2*np.pi*k/5), np.cos(4*np.pi*k/5), np.sin(4*np.pi*k/5)] for k in range(5)])/np.sqrt(2)*np.sqrt(4/5)    # five directions with sum nought
_d = np.array([_v[i]-_v[j] for i in range(5) for j in range(5) if i != j]); _d /= norm(_d[0]); _k = [int(np.argmax([np.allclose(d, _d[0]) for d in _d])), int(np.argmax([np.allclose(d, -_d[0]) for d in _d]))]
_T, _ = np.linalg.qr(np.column_stack([_d[0]] + [np.random.default_rng(1).normal(size=4) for _ in range(3)])); _T *= np.sign(_T[:, 0] @ _d[0]); Q20 = _d @ _T[:, [1, 2, 3, 0]]                        # first wire laid along the beat
G = [np.kron(np.array([[0, -1j], [1j, 0]]), m) for m in s] + [np.kron(np.array([[0, 1], [1, 0]]), I2)]; G5 = np.kron(np.diag([1, -1]), I2).astype(complex); PL, PR = (np.eye(4)+G5)/2, (np.eye(4)-G5)/2
slash = lambda q: sum(q[i]*G[i] for i in range(4))
assert all(np.allclose(G[i]@G[j]+G[j]@G[i], 2*np.eye(4)*(i == j)) for i in range(4) for j in range(4))

def flow(p, Q=Q24): return np.sin(p @ Q.T) @ Q                       # bare wires: the half's law is quaternion sum of e sin(p.e)
def tie(p, w=w24, Q=Q24): return np.cos(p @ Q.T) @ w                 # three phases on the walls, every voxel alike

def zeros(Q=Q24, n=4000, seed=1):
    """points p of one repeat where the bare law is nought, by Newton from many starts"""
    rng = np.random.default_rng(seed); B = 2*np.pi*inv(np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [.5, .5, .5, .5]])).T if len(Q) == 24 else 2*np.pi*np.eye(4)
    P = rng.random((n, 4)) @ B; found = []
    for p in P:
        for _ in range(60):
            f = flow(p, Q); J = (np.cos(p @ Q.T)[:, None, None]*Q[:, :, None]*Q[:, None, :]).sum(0)
            st = np.linalg.lstsq(J, f, rcond=1e-9)[0]; p = p - st*min(1, 1/max(norm(st), 1e-12))
            if norm(st) < 1e-13: break
        if norm(flow(p, Q)) > 1e-11: continue
        c = (p @ inv(B)) % 1; c = np.where(c > 1-1e-7, 0, c)
        if not any(np.all(np.abs((c-d+.5) % 1-.5) < 1e-6) for d in found): found.append(c)
    return np.array(found) @ B

def levels(Q, mix, M, p, tau=3):
    """D(z) = M + sum over wires K_e exp(i p.e) z^n, z a factor per layer; roots inside the unit circle with their weight matrices R gamma_t"""
    t = Q[:, tau]; layer = min(x for x in np.abs(t) if x > 1e-9); n = np.rint(t/layer).astype(int); N = n.max(); space = np.delete(Q, tau, 1)
    A = np.zeros((2*N+1, 4, 4), complex); A[N] += M
    for q, k, e, K in zip(Q, n, space, mix): A[k+N] += K*np.exp(1j*(p @ e))
    d = 2*N; C = np.zeros((4*d, 4*d), complex); E = np.eye(4*d, dtype=complex); C[:4*(d-1), 4:] = np.eye(4*(d-1)); E[4*(d-1):, 4*(d-1):] = A[d]
    for j in range(d): C[4*(d-1):, 4*j:4*(j+1)] = -A[j]
    from scipy.linalg import eig as geig
    a, b = geig(C, E, right=False, homogeneous_eigvals=True); z = np.array([x/y for x, y in zip(a, b) if abs(y) > 1e-10*abs(x)]); return z, A, N, layer

def weights(A, N, z0, group, gt):
    """residue of D^-1 / z round a cluster of roots, times gamma_t: for a sound law it is a table with no value under nought"""
    r = min([abs(z0-x) for x in group if abs(z0-x) > 1e-5*abs(z0)] + [abs(z0)])*.4; th = np.exp(2j*np.pi*(np.arange(64)+.5)/64); R = 0
    for x in th:
        z = z0 + r*x; D = sum(A[k]*z**(k-N) for k in range(2*N+1)); R = R + inv(D)/z*(r*x)
    return R/64 @ gt

def examine(name, Q, mix, M, waves, tau=3):
    gt = G[tau]; bad = comp = 0; low = []; top = []
    for p in waves:
        z, A, N, layer = levels(Q, mix, M, p, tau); z = z[(np.abs(z) < 1-1e-9) & (np.abs(z) > 1e-4)]; real = np.abs(z.imag) < 1e-6*np.abs(z); comp += (~real).any()
        done = []; neg = []
        for z0 in z[real]:
            if any(abs(z0-y) < 1e-5*abs(z0) for y in done): continue
            done.append(z0); W = weights(A, N, z0.real, z, gt); h = eigvalsh((W+W.conj().T)/2)
            if h.min() < -1e-7*max(abs(h).max(), 1e-12) and abs(h).max() > 1e-12: neg.append(-np.log(abs(z0))/layer)
        bad += bool(neg); low += [min(neg)] if neg else []; e = -np.log(np.abs(z))/layer; top.append(e.min())
    print(f"   {name}: waves {len(waves)}, with a level that is not real {comp}, with a level of negative weight {bad}" + (f", the lowest of those between {min(low):.2f} and {max(low):.2f} beats" if low else ''))
    return comp, bad

if __name__ == '__main__':
    rng = np.random.default_rng(5)
    print("(a) bare wires, 24 neighbors"); Z = zeros(); T = tie(Z); J = [(np.cos(p @ Q24.T)[:, None, None]*Q24[:, :, None]*Q24[:, None, :]).sum(0)/6 for p in Z]; sv = np.array([svd(j, compute_uv=False) for j in J]); hand = np.array([np.sign(np.linalg.det(j)) for j in J])
    print(f"   weightless kinds in one repeat: {len(Z)}; hands add up to {hand.sum():+.0f}")
    kinds = {}
    for v, h, t in zip(np.round(sv, 4).tolist(), hand, np.round(np.abs(T), 3)): kinds.setdefault((tuple(v), int(h), float(t)), 0); kinds[(tuple(v), int(h), float(t))] += 1
    for (v, h, t), n in sorted(kinds.items(), key=lambda x: (x[0][2], -x[1])): print(f"   {n:3d} with top speeds {v} (net's own: 1), hand {h:+d}, tie by the three phases {t:.3f} times the tie on one wall")
    print("(b) the three phases on the net's own wires"); print(f"   tie of a half at rest: {abs(tie(np.zeros(4))):.1e}; every voxel has the same pattern, so a half at rest has no other wave to go to, and any number of crossings gives nought")
    for k in (.4, .2, .1, .05):
        P = rng.normal(size=(400, 4)); P *= k/norm(P, axis=1)[:, None]; print(f"   slow wave k = {k}: largest tie {np.abs(tie(P)).max():.3e} = {np.abs(tie(P)).max()/k**4:.4f} k^4; three in a row over the two halves between them: {np.abs(tie(P)**3/norm(flow(P), axis=1)**2).max():.1e}")
    # the older pattern of section 9XF, at rest in Kelvin's foam: windows that face x, y, z with phases 0, 120, 240, one place for each half in a voxel
    K3 = np.vstack([np.eye(3), -np.eye(3)]); w3 = om**np.array([0, 1, 2, 0, 1, 2]); q = rng.normal(size=(400, 3)); q *= .05/norm(q, axis=1)[:, None]
    print(f"   Kelvin's foam at rest (section 9XF) with one place a voxel: tie of a half at rest {abs(w3.sum()):.1e}, of a slow wave up to {np.abs(np.cos(q @ K3.T) @ w3).max()/.05**2:.3f} k^2 times the tie on one window")
    W = rng.normal(size=(300, 3)); W *= (rng.random(300)*np.pi)[:, None]/norm(W, axis=1)[:, None]
    refl = lambda r: np.array([int(np.argmax(np.all(np.isclose(Q24, q - 2*(q @ r)*r), axis=1))) for q in Q24]); dual = [np.eye(4)[i]*a + np.eye(4)[j]*b for i in range(4) for j in range(i+1, 4) for a in (1, -1) for b in (1, -1)]
    has = lambda r: bool(np.any(np.abs(Q24 @ r) > 1-1e-9)); same = lambda r: ('as they are' if np.array_equal(phase24[refl(r)], phase24) else 'turned the other way round' if np.array_equal((-phase24[refl(r)]) % 3, phase24) else 'shifted by a third and turned round')
    for nm, D in (('an own wire', Q24), ('no wire (between two of them)', [d/2**.5 for d in dual])): print(f"   time laid along {nm}: every voxel has an own beat {sorted({has(r) for r in D})}; run backwards the pattern shows its three phases {sorted({same(r) for r in D})}")
    print("(c) wires that mix the two halves, weight set to nought, own beat as the direction of time")
    for r in (1., .5, 2.):
        for nm, Q in (('8 neighbors', Q8), ('20 neighbors', Q20), ('24 neighbors', Q24)): examine(f"mixing {r}, {nm}", Q, [(slash(q) - r*np.eye(4))/2 for q in Q], r*len(Q)/2*np.eye(4), W[:100] if r != 1 else W)
    print("   a wave at rest, full mixing, energies of its levels in beats and the sign of their weight:")
    for nm, Q, tau, B in (('own beat as time', Q24, 3, None), ('time where no voxel has an own wire', Q24, 3, 'turn')):
        P = Q
        if B: c = 2**-.5; R = np.eye(4); R[2, 2] = R[3, 3] = c; R[2, 3], R[3, 2] = -c, c; P = Q @ R.T
        z, A, N, layer = levels(P, [(slash(q) - np.eye(4))/2 for q in P], len(P)/2*np.eye(4), np.array([1e-3, 2e-3, 1.5e-3]), 3); z = z[(np.abs(z) < 1-1e-9) & (np.abs(z) > 1e-4)]; out = []
        for z0 in z:
            if any(abs(z0-y) < 1e-5 for y, _, _ in out): continue
            H = weights(A, N, z0, z, G[3]); h = eigvalsh((H+H.conj().T)/2); out.append((z0, -np.log(abs(z0)), '+' if h.min() > -1e-7*abs(h).max() else '-'))
        print(f"      {nm} (a layer is {layer:.4f} of a wire): " + ", ".join(f"{e:.3f} a layer = {e/layer:.3f} a wire, z {z0:.3f}, {sg}" for z0, e, sg in sorted(out, key=lambda x: x[1])))
    for r in (1., .5, 2.): examine(f"three phases as the mixing {r}, 24 neighbors", Q24, [(slash(q) - r*(x*PL + np.conj(x)*PR))/2 for q, x in zip(Q24, w24)], np.zeros((4, 4)), W[:100])
