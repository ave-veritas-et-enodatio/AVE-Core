"""added after the lines were fixed: is the balance of plus and minus a rest point for the electron's own filled sea, and of which kind?
Energy of the sea against the imbalance, walls moved, strength and cut-off the same."""
import numpy as np
from waves import sponge, grid, depth_in
from sea import H
for name, N in (('D', 9), ('K1', 9)):
    A, P, Q = sponge(name); X = grid(A, N); h = abs(np.linalg.det(A))**(1/3)/N; x = depth_in(A, P, Q, X); nv = len(P)+len(Q); B = 2*np.pi*np.linalg.inv(A).T
    for m in (1., 3., 6.):
        r = []
        for sh in (-.04, -.02, 0, .02, .04):
            s = np.clip(2*(x + sh)/(2.5*h), -1, 1); s = s/np.sqrt((s**2).mean())                  # the same mean square of the bias every time
            r.append((s.mean(), sum(-np.abs(np.linalg.eigvalsh(H(A, m*s, np.array(k) @ B)[0])).sum()/2/nv for k in ((.25,.25,.25), (.25,.25,-.25)))/2))
        r = np.array(r); d = r[:,1] - r[2,1]
        print(f"sponge {name}, {m:g} depths: imbalance " + ", ".join(f"{a:+.3f}: {b:+.4f}" for a, b in zip(r[:,0], d)) + f" beats a voxel; {d[4]/d[3]:.2f} times for {r[4,0]/r[3,0]:.2f} times the imbalance; per imbalance squared {d[3]/r[3,0]**2:+.1f}", flush=True)
