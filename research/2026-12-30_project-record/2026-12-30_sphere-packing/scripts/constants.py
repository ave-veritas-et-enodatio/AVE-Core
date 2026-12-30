"""The exact numbers of the packing proofs, rebuilt from the arrangements themselves and not copied from the papers.
Pure mathematics: nothing measured goes in, nothing is compared with a measured number."""
from mpmath import mp, mpf, pi, sqrt, gamma, factorial, acos, log, asin, quad, cos, sin, tan, atan
import numpy as np, itertools
mp.dps = 30
def ball(n): return pi**(mpf(n)/2)/gamma(mpf(n)/2+1)
def share(n, minnorm, det): return ball(n)*(sqrt(mpf(minnorm))/2)**n/sqrt(mpf(det))

def gram_A(n): return 2*np.eye(n, dtype=int)-np.eye(n, k=1, dtype=int)-np.eye(n, k=-1, dtype=int)
def gram_D(n):
    G = gram_A(n).copy(); G[n-1, n-2] = G[n-2, n-1] = 0; G[n-1, n-3] = G[n-3, n-1] = -1; return G
def gram_E(n):                                   # chain of n-1 with a branch at the third from one end
    G = np.zeros((n, n), int); G[:n-1, :n-1] = gram_A(n-1); G[n-1, n-1] = 2; G[n-1, 2] = G[2, n-1] = -1; return G
def idet(G):
    from fractions import Fraction
    M = [[Fraction(int(x)) for x in r] for r in G]; n = len(M); d = Fraction(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None: return 0
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
        d *= M[i][i]
        for r in range(i+1, n):
            f = M[r][i]/M[i][i]
            if f: M[r] = [a-f*b for a, b in zip(M[r], M[i])]
    assert d.denominator == 1; return int(d)
def short(G, bound):
    """all integer combinations with norm up to bound (Fincke-Pohst), counted by norm. Works in exact integers at the end."""
    G = np.array(G, float); n = len(G); L = np.linalg.cholesky(G).T; q = np.diag(L)**2; mu = L/np.diag(L)[:, None]
    out = {}; x = np.zeros(n)
    def rec(i, left):
        if i < 0:
            v = x.astype(int); N = round(sum((L@x)**2)); out[N] = out.get(N, 0)+1; return
        c = -np.dot(mu[i, i+1:], x[i+1:]); r = np.sqrt(max(left, 0)/q[i])
        for t in range(int(np.ceil(c-r-1e-9)), int(np.floor(c+r+1e-9))+1):
            x[i] = t; rec(i-1, left-q[i]*(t-c)**2+1e-12)
        x[i] = 0
    rec(n-1, bound+1e-6); return out

print('PACKING SHARES, from the lattice: shortest step, room for each ball, share, touching neighbors')
rows = [('plane, hexagons', 2, gram_A(2)), ('3, stacked oranges (fcc)', 3, gram_A(3)), ('4, D4', 4, gram_D(4)), ('5, D5', 5, gram_D(5)),
        ('6, E6', 6, gram_E(6)), ('7, E7', 7, gram_E(7)), ('8, E8', 8, gram_E(8))]
for name, n, G in rows:
    s = short(G, 2); m = min(k for k in s if k > 0); d = idet(G)
    print(f'  {name:26s} shortest step squared {m}, room squared {d}, share {mp.nstr(share(n, m, d), 16)}, touching {s[m]}')
print('  closed forms: pi/sqrt12', mp.nstr(pi/sqrt(12), 16), ' pi/sqrt18', mp.nstr(pi/sqrt(18), 16), ' pi^2/16', mp.nstr(pi**2/16, 16), ' pi^4/384', mp.nstr(pi**4/384, 16))

# ---- the Leech lattice from the Golay code
def golay():
    g = [1,0,1,0,1,1,1,0,0,0,1,1]              # generator polynomial x^11+x^9+x^7+x^6+x^5+x+1, written from the low power up below
    poly = [1,1,0,0,0,1,1,1,0,1,0,1]
    rows = []
    for s in range(12):
        r = [0]*23
        for i, b in enumerate(poly): r[s+i] = b
        rows.append(r+[sum(r) % 2])
    return np.array(rows)
C = golay(); words = np.array([(np.array(b)@C) % 2 for b in itertools.product((0, 1), repeat=12)])
w = {int(k): int(v) for k, v in zip(*np.unique(words.sum(1), return_counts=True))}
print('GOLAY CODE, words by weight:', w)
# generators, in units of 1/sqrt8: 2*(octads), 4e_i - 4e_j, (-3,1,...,1), 8 e_0
gens = [2*r for r in words if r.sum() == 8]+[4*(np.eye(24, dtype=int)[0]+np.eye(24, dtype=int)[i]) for i in range(1, 24)]+[4*(np.eye(24, dtype=int)[0]-np.eye(24, dtype=int)[i]) for i in range(1, 24)]+[np.array([-3]+[1]*23)]
def hnf(rows):                                   # a basis by integer elimination
    M = [list(map(int, r)) for r in rows]; B = []; c = 0
    for c in range(24):
        M = [r for r in M if any(r)]
        while True:
            nz = [r for r in M if r[c]]
            if len(nz) <= 1: break
            p = min(nz, key=lambda r: abs(r[c]))
            M = [r if r is p or not r[c] else [a-(r[c]//p[c])*b for a, b in zip(r, p)] for r in M]
        nz = [r for r in M if r[c]]
        if nz: B.append(nz[0]); M = [r for r in M if r is not nz[0]]
    return np.array(B, dtype=object)
B = hnf(gens); dt = 1
for i in range(24): dt *= abs(int(B[i][i]))
print('LEECH: basis of', len(B), 'steps, room =', dt, '/ 8^12 =', mpf(dt)/mpf(8)**12)
mins = 0
mins += 4*len(list(itertools.combinations(range(24), 2)))      # (+-4, +-4, 0...)
mins += 24*4096                                               # (-+3, +-1, ...)
mins += w[8]*128                                              # (+-2 on an octad, even number of minus signs)
print('   touching neighbors 1104 + 98304 + 97152 =', mins, '; shortest step squared 4 (32/8)')
print('   share pi^12/12! =', mp.nstr(share(24, 4, 1), 16), mp.nstr(pi**12/factorial(12), 16))

print('THREE DIMENSIONS, local against bulk')
phi = (1+sqrt(5))/2
# regular dodecahedron round a unit ball: volume = 10 * inradius^3 * sqrt(130-58 sqrt5)
Vd = 10*sqrt(130-58*sqrt(5)); print('  one ball, its own room at least the regular dodecahedron:', mp.nstr(Vd, 16), ' share', mp.nstr(4*pi/3/Vd, 16))
th = acos(mpf(1)/3); rog = sqrt(18)*(th-pi/3); print('  four balls touching (regular tetrahedron):', mp.nstr(rog, 16))
print('  bulk:', mp.nstr(pi/sqrt(18), 16))
print('  tetrahedra round an edge 2pi/acos(1/3) =', mp.nstr(2*pi/th, 12), '; five leave a gap of', mp.nstr((2*pi-5*th)*180/pi, 8), 'degrees; walls if they did fit 12/(6-q) =', mp.nstr(12/(6-2*pi/th), 10))
print('WALLS OF A FOAM, wall area / room^(2/3), flat walls')
def iso(A, V): return A/V**(mpf(2)/3)
print('  truncated octahedron (Kelvin)', mp.nstr(iso(6+12*sqrt(3), 8*sqrt(2)), 12), ' = 3(1+2 sqrt3)/4^(2/3) =', mp.nstr(3*(1+2*sqrt(3))/mpf(4)**(mpf(2)/3), 12))
print('  rhombic dodecahedron', mp.nstr(iso(12*sqrt(2)/2, mpf(2)), 12), '(12 walls of sqrt2/2 each, room 2); wall over the square of the ball inside', mp.nstr(12*sqrt(2)/2/(sqrt(2)/2)**2, 10), '= 12 sqrt2')
print('  cube', 6, '  hexagonal prism, best height', mp.nstr(3*mpf(2)**(mpf(2)/3)*mpf(3)**(mpf(1)/6), 12), '  ball', mp.nstr((36*pi)**(mpf(1)/3), 12))
print('  Kelvin: 14 walls (8 of six corners, 6 of four), corners round a wall', mp.nstr(mpf(8*6+6*4)/14, 8))
print('WIRE OF A NET, (length per repeat)^3 / room per repeat, all links alike')
print('  three ports (srs) 27/sqrt2 =', mp.nstr(27/sqrt(2), 12), '  four ports (diamond) 12 sqrt3 =', mp.nstr(12*sqrt(3), 12), '  six ports (cubes) 27')
