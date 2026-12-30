"""Does a line of whole units close round a small ring of voxels, or do the ways of closing it cancel?   python3 -I ring_of_three.py   (15 s)

The build being tested (question 258): each voxel on a line has S whole units of turning, half of them toward each neighbor on the line, so the row
ends in S/2. A contact at a wall ties the S/2 on its two sides after half a turn about the wall's own direction n (rolling, no slip). A wall hands
a voxel its units pointing straight through the wall, the same way for both kinds of ends. A pair is made at one wall, its two ends take the other
walls one by one, and the last wall closes the ring. One "order" is one such sequence.
Exclusion = a minus whenever two walls that share a voxel are taken the other way round.
What is printed: size of the sum over all orders, divided by the sum of their sizes. 1 = all add, 0 = they cancel."""
import itertools
from math import sqrt
import numpy as np
from scipy.linalg import expm
rng = np.random.default_rng(1)


def spin(j):
    d = int(round(2*j)) + 1; m = j - np.arange(d); up = np.zeros((d, d), complex)
    for a in range(d - 1): up[a, a + 1] = sqrt(j*(j + 1) - m[a + 1]*(m[a + 1] + 1))
    return np.array([(up + up.conj().T)/2, (up - up.conj().T)/2j, np.diag(m).astype(complex)])


def half_turn(j, n): return expm(-1j*np.pi*np.tensordot(n, spin(j), 1))


def singlet(j):                                             # two spins j that add up to nought
    d = int(round(2*j)) + 1; e = np.zeros((d, d))
    for a in range(d): e[a, d - 1 - a] = (-1)**a
    return e


def two_halves(S):                                          # states of S whole units, written in its two halves of S/2 each
    s = spin(S/2); d = S + 1; one = np.eye(d); T = [np.kron(a, one) + np.kron(one, a) for a in s]; low = T[0] - 1j*T[1]
    v = np.zeros(d*d, complex); v[0] = 1; out = [v]
    for _ in range(2*S): v = low@out[-1]; out.append(v/np.linalg.norm(v))
    return np.array(out).reshape(2*S + 1, d, d)


def straight(S, n):                                         # S units with no turn about n (for S = 1 the arrow n itself)
    s = spin(S); z = np.zeros(2*S + 1, complex); z[S] = 1
    return expm(-1j*np.arctan2(n[1], n[0])*s[2])@expm(-1j*np.arccos(np.clip(n[2], -1, 1))*s[1])@z


def share(S, n, walls):
    """n[i] runs from voxel i to voxel i+1. walls = the order in which the walls are taken; None if the line would not stay in one piece."""
    N = len(n); f = walls[0]; g = (f + 1) % N; arrow = [None]*N; arrow[f], arrow[g] = -n[f], n[f]; lo, hi = f, g
    for w in walls[1:-1]:
        if w == hi: hi = (w + 1) % N; arrow[hi] = n[w]
        elif (w + 1) % N == lo: lo = w; arrow[lo] = -n[w]
        else: return None
    C = two_halves(S); e = singlet(S/2); M = np.eye(S + 1, dtype=complex)
    for i in range(N): M = M@np.einsum('m,mab->ab', straight(S, arrow[i]), C).conj()@(half_turn(S/2, n[i])@e)
    return np.trace(M)


def exclusion(walls):
    N = len(walls); s = 1
    for i in range(N):
        if walls.index((i + 1) % N) < walls.index(i): s = -s
    return s


def ring(N, widest=81):                                     # N voxels at random, no angle at a voxel wider than this
    while True:
        P = rng.normal(size=(N, 3)); n = np.roll(P, -1, 0) - P; n /= np.linalg.norm(n, axis=1)[:, None]
        if min(-n[i - 1]@n[i] for i in range(N)) > np.cos(np.radians(widest)): return n


print("sum over sum of sizes, 12 rings of random shape each")
for N in (3, 4, 5):
    for S in (1, 2, 3):
        if N > 3 and S == 3: continue
        no, ex = [], []
        for _ in range(12):
            n = ring(N); a = [(share(S, n, list(p)), exclusion(list(p))) for p in itertools.permutations(range(N))]; a = [x for x in a if x[0] is not None]
            v = np.array([x[0] for x in a]); s = np.array([x[1] for x in a]); t = abs(v).sum(); no.append(abs(v.sum())/t); ex.append(abs((v*s).sum())/t)
        print(f"  {N} voxels, row ends in {S}/2, {len(a):2d} orders:  no exclusion {min(no):.3f} to {max(no):.3f}   exclusion {min(ex):.3f} to {max(ex):.3f}", flush=True)

print("\nby hand, one unit a voxel: wall f first, then forward -2 n(f).n(f-1), then backward +2 n(f).n(f+1)")
n = ring(3); q = [share(1, n, list(p))/(-2*n[p[0]]@n[p[0] - 1] if p[1] == (p[0] + 1) % 3 else 2*n[p[0]]@n[(p[0] + 1) % 3]) for p in itertools.permutations(range(3))]
print("  full sum over hand formula, order by order:", np.round(np.array(q)/q[0], 6).real)

print("\nthree unlike voxels: an end costs D(i) on voxel i, spread by 30 percent, and each order is divided by the two prices it passes")
left = []
for _ in range(3000):
    n = ring(3); D = np.clip(1 + 0.3*rng.normal(size=3), 0.3, None); no = ex = 0
    for f in range(3):
        v, w, x = f, (f + 1) % 3, (f + 2) % 3
        on = -2*n[f]@n[f - 1]/((D[v] + D[w])*(D[v] + D[x])); back = 2*n[f]@n[(f + 1) % 3]/((D[v] + D[w])*(D[w] + D[x])); no += on + back; ex += on - back
    left.append(abs(no/ex))
print(f"  left without exclusion, as a share of what exclusion gives: at most {max(left):.1e}")
