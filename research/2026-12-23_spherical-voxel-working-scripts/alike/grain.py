"""Seen on the way: does the pattern itself show a state of rest to waves with energy near a beat?  Levels E of one winding at wave number p, from the four-direction rule: eigenvalues of (i q4 + H)."""
import time
import numpy as np
from beats import tie, waves, sig, rms
t = time.time(); H = waves(8); n = len(H); one = np.eye(2); k = np.arange(n)
def level(shape, x, p, n0):
    T = np.kron(tie(H[:, None] - H[None], shape)/n0*x, one); Td = np.kron(tie(H[None] - H[:, None], shape).conj()/n0*x, one); M = np.zeros((4*n, 4*n), complex); q = 2*np.pi*H; q = q + np.append(p, 0)
    for j in range(2):
        g = 1j*q[:, 3, None, None]*one + (1 - 2*j)*np.einsum('gi,iab->gab', q[:, :3], sig)
        for a in range(2):
            for b in range(2): M[2*n*j + 2*k + a, 2*n*j + 2*k + b] = g[:, a, b]
    M[:2*n, 2*n:] = T; M[2*n:, :2*n] = Td; e = np.linalg.eigvals(M); P = np.linalg.norm(p); e = e[np.argsort(np.abs(e - P))[:2]]; return e.real.mean()/P - 1, np.abs(e.imag).max()
for name, sh in (('acts once a beat (smoothest)', ('smooth', 0.)), ('at rest (its steady part)', ('smooth', -1.))):
    for x in (.0657, .996):
        for P in (.5, 1., 2.):
            r = [level(sh, x, P*np.array(d)/np.linalg.norm(d), 1.) for d in ((0, 0, 1.), (1., 1, 0), (1., 1, 1))]
            print(f"{name}, swing {x}, p = {P} (energy {P} beats): E/p - 1 along the edge, the face diagonal, the body diagonal {r[0][0]:+.2e}, {r[1][0]:+.2e}, {r[2][0]:+.2e}; imaginary part up to {max(q[1] for q in r):.0e}   [{time.time()-t:.0f} s]", flush=True)
