"""Q1695, second way: the same rule taken beat by beat.  Ordinary space with three-dimensional waves, thin slices of time, no use of the four directions being alike.
U carries the waves from the middle of one flash to the middle of the next, half a beat; one whole beat is U^+ U because the pattern reads the same backward.  So it is symmetric and positive, and the levels are E = -2 ln(singular values of U)."""
import sys, time
import numpy as np
from beats import tie, waves, row, speed, tie_between, rms, sig, om
one = np.eye(2)

def space(top):
    r = np.arange(-int(top**.5), int(top**.5)+1); H = np.stack(np.meshgrid(r, r, r, indexing='ij'), -1).reshape(-1, 3); H = H[(H**2).sum(1) <= top]; return H[np.argsort((H**2).sum(1), kind='stable')]

def half_beat(shape, x, halves, p, top, cut, n0, tmax=6):
    """time-ordered product over half a beat, from t = 0 to t = 1/2, in `cut` slices: exp(-K dt/2) exp(-W dt) exp(-K dt/2)"""
    H = space(top); n = len(H); dt = .5/cut; K = np.zeros((2*n*halves,)*2, complex); D = H[:, None] - H[None]
    ek = np.zeros_like(K); at = lambda j: slice(2*n*j, 2*n*(j+1)); k = np.arange(n); q = 2*np.pi*H + p; a = np.linalg.norm(q, axis=1); un = np.divide(q, a[:, None], out=np.zeros_like(q), where=a[:, None] > 0); ps = np.einsum('gi,iab->gab', un, sig)
    for j in range(halves):
        s = 1 if j % 2 == 0 else -1; g = np.cosh(a*dt/2)[:, None, None]*one - s*np.sinh(a*dt/2)[:, None, None]*ps
        for u in range(2):
            for w in range(2): ek[2*n*j + 2*k + u, 2*n*j + 2*k + w] = g[:, u, w]
    ts = np.arange(-tmax, tmax+1); co = {h: tie(np.concatenate([D, np.full(D.shape[:-1] + (1,), h)], -1), shape)/n0*np.where((D.sum(-1) + h) % 2 == 0, 1, 0) for h in ts}; U = np.eye(2*n*halves, dtype=complex)
    for i in range(cut):
        tt = (i + .5)*dt; T = sum(co[h]*np.exp(2j*np.pi*h*tt) for h in ts)*x; # one winding: exp of [[0, T], [T+, 0]]; more halves: the chain
        M = np.zeros((n*halves, n*halves), complex)
        for j in range(halves - 1): M[n*j:n*(j+1), n*(j+1):n*(j+2)] = T; M[n*(j+1):n*(j+2), n*j:n*(j+1)] = T.conj().T
        e, V = np.linalg.eigh(M); X = np.kron((V*np.exp(-e*dt)) @ V.conj().T, one); U = ek @ (X @ (ek @ U))
    return U

def levels(U): s = np.linalg.svd(U, compute_uv=False); E = -2*np.log(s); return E[np.argsort(np.abs(E))]

if __name__ == '__main__':
    t = time.time(); smooth = ('smooth', 0.)
    print("check: one whole beat, symmetric and positive"); n0 = 1.; U = half_beat(smooth, 1., 2, np.zeros(3), 5, 16, n0)
    # the second half of the beat worked by itself, from t = 1/2 to 1, against U^+
    def rest_of_beat(shape, x, top, cut):
        H = space(top); n = len(H); dt = .5/cut; U = None
        import beats
        D = H[:, None] - H[None]; ts = np.arange(-2, 3); co = {h: tie(np.concatenate([D, np.full(D.shape[:-1] + (1,), h)], -1), shape)*np.where((D.sum(-1) + h) % 2 == 0, 1, 0) for h in ts}; q = 2*np.pi*H; a = np.linalg.norm(q, axis=1); un = np.divide(q, a[:, None], out=np.zeros_like(q), where=a[:, None] > 0); ps = np.einsum('gi,iab->gab', un, sig); ek = np.zeros((4*n, 4*n), complex); k = np.arange(n)
        for j in range(2):
            g = np.cosh(a*dt/2)[:, None, None]*one - (1 - 2*j)*np.sinh(a*dt/2)[:, None, None]*ps
            for u in range(2):
                for w in range(2): ek[2*n*j + 2*k + u, 2*n*j + 2*k + w] = g[:, u, w]
        U = np.eye(4*n, dtype=complex)
        for i in range(cut):
            tt = .5 + (i + .5)*dt; T = sum(co[h]*np.exp(2j*np.pi*h*tt) for h in ts)*x; M = np.block([[np.zeros((n, n)), T], [T.conj().T, np.zeros((n, n))]]); e, V = np.linalg.eigh(M); U = ek @ (np.kron((V*np.exp(-e*dt)) @ V.conj().T, one) @ (ek @ U))
        return U
    U2 = rest_of_beat(smooth, 1., 5, 16); print(f"   second half of the beat minus the first half read backward: {np.abs(U2 - U.conj().T).max()/np.abs(U).max():.0e} of the largest entry; so a beat is U^+ U: symmetric, no negative factor")
    print("\nspeed of slow waves at p = 0.05 along z (one winding), by slices"); p = np.array([0, 0, .05])
    for name, sh in (('acts once a beat, smoothest', smooth), ('at rest, its steady part alone', ('smooth', -1.))):
        for x in (.4, 1.):
            out = []
            for top, cut in ((6, 8), (6, 16), (6, 32), (10, 32), (14, 32)):
                E = levels(half_beat(sh, x, 2, p, top, cut, 1.))[:4]; out.append(np.abs(E).mean()/.05)
            print(f"   {name}, swing {x}: " + ", ".join(f"{q:.6f}" for q in out) + f" with 8, 16, 32 slices and 57 waves, then 147 and 251 waves with 32; slices sent to none {(4*out[2]-out[1])/3:.6f}; by four directions {speed(*row(waves(8), sh, 2, x, 1.)[1:], 0):.6f}   [{time.time()-t:.0f} s]", flush=True)
    print("\nthe weight between left 1 and right 2 at rest (two windings), by slices, over x^3")
    for x in (.4, 1.):
        out = []
        for top, cut in ((5, 8), (5, 16), (5, 32), (8, 16)):
            E = levels(half_beat(smooth, x, 4, np.zeros(3), top, cut, 1.))[:8]; out.append(np.sort(np.abs(E))[-4:].mean()/x**3)
        E, A, B = row(waves(10), smooth, 4, x, 1.); print(f"   swing {x}: " + ", ".join(f"{q:.5f}" for q in out) + f"; slices sent to none {(4*out[2]-out[1])/3:.5f}; by four directions {tie_between(E, A, 1, 4)/x**3:.5f}; the partners {np.sort(np.abs(levels(half_beat(smooth, x, 4, np.zeros(3), 5, 16, 1.))[:8]))[:4].max():.0e}   [{time.time()-t:.0f} s]", flush=True)
