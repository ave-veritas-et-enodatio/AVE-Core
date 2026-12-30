"""Numbers that a net of equal links fixes by itself: what one link reads, the voltage on a part that holds one unit, light's noise on cubes.
Lumped and lossless, small signal, bulk of an endless net. Units: conductance (or capacitance) of one link 1."""
import numpy as np, itertools
from math import pi, sqrt
from mpmath import mp, mpf, gamma as G, pi as PI, sqrt as S
from ours import places, R
mp.dps = 20
def net(name):
    r = R[name]; P, cell = r['P'], r['cell']; out = []
    for i, p in enumerate(P):
        for s in itertools.product((-1, 0, 1), repeat=3):
            for j, q in enumerate(P):
                v = q+np.array(s)@cell-p
                if abs(np.linalg.norm(v)-r['d']) < 1e-9 and (v[0] > 1e-9 or (abs(v[0]) < 1e-9 and (v[1] > 1e-9 or (abs(v[1]) < 1e-9 and v[2] > 0)))): out.append((i, j, v))
    return len(P), out, cell, r
def table(n, links, cap, K):
    M = np.zeros((len(K), n, n), complex); X = np.arange(n)
    for (i, j, v), c in zip(links, cap):
        ph = np.exp(1j*K@v); M[:, i, i] += c; M[:, j, j] += c; M[:, i, j] -= c*ph; M[:, j, i] -= c*np.conj(ph)
    return M
def held(n, links, cap, cell, N):
    """mean voltage on a part that holds one unit, and what each link reads (conductance x resistance), on an N^3 set of waves"""
    k1 = (np.arange(N)+0.5)/N; rec = 2*pi*np.linalg.inv(cell); g = 0; rl = np.zeros(len(links))
    for a in k1[:(N+1)//2]:
        w = 2 if abs(a-0.5) > 1e-12 else 1
        U = np.stack(np.meshgrid([a], k1, k1, indexing='ij'), -1).reshape(-1, 3); K = U@rec.T
        I = np.linalg.inv(table(n, links, cap, K)); g += w*np.einsum('kii->', I).real/n
        for l, (i, j, v) in enumerate(links): rl[l] += w*np.sum(I[:, i, i]+I[:, j, j]-2*(np.exp(1j*K@v)*I[:, j, i])).real
    return g/N**3, rl/N**3
def limit(f, Ns):
    """take the 1/N and 1/N^3 errors out"""
    A = np.array([[1, 1/N, 1/N**3] for N in Ns]); return np.linalg.solve(A, np.array([f(N) for N in Ns]))[0]
if __name__ == '__main__':
    exact = {'cubes': S(6)/(32*PI**3)*G(mpf(1)/24)*G(mpf(5)/24)*G(mpf(7)/24)*G(mpf(11)/24)/6, 'bcc': G(mpf(1)/4)**4/(4*PI**3)/8, 'fcc': 3*G(mpf(1)/3)**6/(2**(mpf(14)/3)*PI**4)*3/12}
    exact['diamond'] = exact['fcc']*4
    print('net       each link reads (2/ports)    voltage on a held unit: here, closed form          stored in its field, times alpha hbar c / step')
    for name in ('srs', 'diamond', 'cubes', 'bcc', 'fcc'):
        n, links, cell, r = net(name); z = 2*len(links)/n; Ns = (12, 24, 48) if n > 2 else (24, 48, 96)
        res = [held(n, links, np.ones(len(links)), cell, N) for N in Ns]; A = np.array([[1, 1/N, 1/N**3] for N in Ns])
        g = np.linalg.solve(A, np.array([x[0] for x in res]))[0]; rl = np.linalg.solve(np.array([[1, 1/N**3, 1/N**5] for N in Ns]), np.array([x[1] for x in res]))[0]
        print(f"{name:9s} {rl.min():.9f} to {rl.max():.9f} ({2/z:.9f})   {g:.8f}  {mp.nstr(exact[name], 12) if name in exact else 'none known to us'}    2 x ports x share x voltage = {2*z*r['share']*g:.6f}")
    def noise(N):
        s = np.sin(pi*(np.arange(N)+0.5)/N)**2; return np.sqrt(4*(s[:, None, None]+s[None, :, None]+s[None, None, :])).mean()
    v = [noise(N) for N in (40, 80, 160)]; a = np.linalg.solve(np.array([[1, N**-4., N**-6.] for N in (40, 80, 160)]), v)[0]
    print("light's noise on cubes, hbar c / step (two waves, half a quantum each):", '%.8f' % a, ' on ever finer sets', ['%.8f' % x for x in v])
