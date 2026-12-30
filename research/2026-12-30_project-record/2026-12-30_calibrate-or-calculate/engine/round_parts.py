"""From the gas-proof thread of this project (/mnt/project-files/gas-proof/scripts/round_parts.py), taken over as it stands.
What comes out of round hard parts alone. Told: two balls meet, bounce so that motion and energy are kept, and bounce off to all sides alike
(that is what round and hard means). Nothing about a fluid is told. Out come how sticky the gas is, how well it carries heat, and pure numbers.
Way: the linearized Boltzmann equation, solved with P patterns (Chapman and Enskog). All averages over two parts are done exactly (Gauss points).
Units: parts' own weight m, pace sqrt(kT/m), and pi d^2."""
import numpy as np
from math import pi, sqrt
def laguerre(p, a, x):
    if p == 0: return np.ones_like(x)
    l0, l1 = np.ones_like(x), 1 + a - x
    for k in range(1, p): l0, l1 = l1, ((2*k + 1 + a - x)*l1 - (k + a)*l0)/(k + 1)
    return l1
def solve(P=6, nh=14, nl=14, nc=14):
    h, wh = np.polynomial.hermite.hermgauss(nh); x, wx = np.polynomial.laguerre.laggauss(nl); c, wc = np.polynomial.legendre.leggauss(nc)
    G = np.stack(np.meshgrid(h, h, h, indexing='ij'), -1).reshape(-1, 3); WG = (wh[:, None, None]*wh[None, :, None]*wh[None, None, :]).ravel()/pi**1.5
    S = np.zeros((P, P)); H = np.zeros((P, P))
    for xi, wi in zip(x, wx):
        g = 2*sqrt(xi)
        for cj, wj in zip(c, wc):
            e = np.array([0, 0, 1.0]); n = np.array([sqrt(1 - cj*cj), 0, cj])
            v = [G + g*e/2, G - g*e/2, G + g*n/2, G - g*n/2]; ds = np.zeros((P, len(G), 3, 3)); dh = np.zeros((P, len(G), 3))
            for s, u in zip((1, 1, -1, -1), v):
                q = (u**2).sum(1)/2; T = u[:, :, None]*u[:, None, :] - np.eye(3)*(2*q/3)[:, None, None]
                for p in range(P): ds[p] += s*T*laguerre(p, 2.5, q)[:, None, None]; dh[p] += s*u*laguerre(p + 1, 1.5, q)[:, None]
            w = 0.25*(4/sqrt(pi))*wi*xi*0.5*wj*WG
            S += np.einsum('g,pgij,qgij->pq', w, ds, ds)/10; H += np.einsum('g,pgi,qgi->pq', w, dh, dh)/3
    out = []
    for k in range(1, P + 1): out.append((np.linalg.inv(S[:k, :k])[0, 0], 6.25*np.linalg.inv(H[:k, :k])[0, 0]))
    return out
if __name__ == '__main__':
    r = solve(); b1, d1 = r[0]
    print("patterns   stickiness/sqrt(m kT)*(pi d^2)   heat/(k sqrt(kT/m))*(pi d^2)   share against 1 pattern     Prandtl")
    for k, (b, d) in enumerate(r, 1): print("%5d      %.6f                        %.6f                      %.6f  %.6f       %.5f" % (k, b, d, b/b1, d/d1, 2.5*b/d))
    print("known for one pattern: (5/16) sqrt(pi) = %.6f and (75/64) sqrt(pi) = %.6f" % (5/16*sqrt(pi), 75/64*sqrt(pi)))
    b, d = r[-1]; R = 8.314462618; k = 1.380649e-23
    print("\nheat capacity ratio: a ball that can't take up spin holds energy in 3 directions: (3+2)/3 = %.6f. If it could: (6+2)/6 = %.4f" % (5/3, 8/6))
    print("real gases, thinned out to nothing, 300 K (Kestin and others 1984, https://srd.nist.gov/jpcrdreprint/1.555703.pdf, whose heat conduction is worked out from the stickiness by theory; argon's is read directly, PMC4872688):")
    for nm, M, eta, lam in (("helium", 4.002602e-3, 20.04e-6, 156.66e-3), ("argon", 39.948e-3, 22.83e-6, 17.61e-3)):
        m = M/6.02214076e23; size = sqrt(b*sqrt(m*k*300)/(pi*eta)); from_eta = 2.5*R/M*eta/(2.5*b/d); pr = 2.5*R/M*eta/lam
        print("  %-7s size read from its stickiness %.3e m; heat conduction then %.5f, measured %.5f W/(m K), off %+.2f %%; Prandtl measured %.4f, round parts %.4f" % (nm, size, from_eta, lam, 100*(from_eta/lam - 1), pr, 2.5*b/d))
