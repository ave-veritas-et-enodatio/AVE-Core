"""Q2612. Two halves of a vacuum that meet at one wall and nowhere else: does the flicker lie lowest, on the mean of the two, if each has its mirror image
across the wall (plus and minus traded for electron-like waves, plain for light)? Random halves. Also, to see that the test can fail: the same without the trade,
and with a contact that is not made of a level and its own mirror place. Part: free, light or pushes. Writes out/wall_<part>.json."""
import sys
import numpy as np
from scipy.linalg import sqrtm
from wi_net import save

part = sys.argv[1]
rng = np.random.default_rng({'free': 1, 'light': 2, 'pushes': 3}[part])
cx = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)


def herm(n):
    a = cx(n, n)
    return a + a.conj().T


def verdict(gaps, scale):
    gaps, scale = np.array(gaps), np.array(scale)
    r = gaps / scale
    return {'pairs': len(gaps), 'exceptions beyond 1e-9': int((r < -1e-9).sum()), 'least, middle and most of what the mirror images gain, against the energy':
            [float(r.min()), float(np.median(r)), float(r.max())]}


if part == 'free':
    def E(A, B, P):
        return -np.abs(np.linalg.eigvalsh(np.block([[A, P], [P.conj().T, B]]))).sum() / 2

    out = {}
    for label in ('mirror image with plus and minus traded', 'mirror image without the trade', 'traded, but a contact of any kind'):
        gaps, scale = [], []
        for _ in range(2000):
            n = rng.integers(2, 9)
            w = cx(n, rng.integers(1, n + 1))
            P = w @ w.conj().T * rng.uniform(.1, 1)
            if label.endswith('kind'):
                P = cx(n, n)
            A, B = herm(n) * 10 ** rng.uniform(-1, 1), herm(n) * 10 ** rng.uniform(-1, 1)
            s = 1 if label.endswith('without the trade') else -1
            whole = E(A, B, P)
            gaps.append(whole - (E(A, s * A, P) + E(s * B, B, P)) / 2)
            scale.append(abs(whole))
        out[label] = verdict(gaps, scale)

elif part == 'light':
    def E(Q, J):
        """Half a beat a wave: half the sum of the frequencies of the quadratic form Q in places and speeds."""
        r = np.real(sqrtm(Q))
        return np.abs(np.linalg.eigvalsh(1j * r @ J @ r)).sum() / 4

    def half(n, m):
        a = rng.normal(size=(2 * n + m, 2 * n + m))
        return a @ a.T / (2 * n + m) * 10 ** rng.uniform(-1, 1) + .05 * np.eye(2 * n + m)

    def join(L, R, n, m, stiff, light):
        """n places and n speeds on each side, m shared places on the wall (and their speeds), and springs between a place and its mirror place."""
        N = 4 * n + 2 * m
        Q = np.zeros((N, N))
        l, r, q, p = np.arange(2 * n), np.arange(2 * n, 4 * n), np.arange(4 * n, 4 * n + m), np.arange(4 * n + m, N)
        a, b = np.concatenate([l, q]), np.concatenate([r, q])
        Q[np.ix_(a, a)] += L
        Q[np.ix_(b, b)] += R
        Q[p, p] += light
        for i, c in enumerate(stiff):                               # c (x_left - x_right)^2 / 2
            Q[l[i], l[i]] += c
            Q[r[i], r[i]] += c
            Q[l[i], r[i]] -= c
            Q[r[i], l[i]] -= c
        J = np.zeros((N, N))
        for x, y in ((l[:n], l[n:]), (r[:n], r[n:]), (q, p)):
            J[x, y], J[y, x] = 1, -1
        return Q, J

    out = {}
    for label in ('plain mirror image', 'the same half again, not mirrored'):
        gaps, scale = [], []
        for _ in range(2000):
            n, m = rng.integers(1, 5), rng.integers(1, 4)
            back = np.diag(np.concatenate([np.ones(n), -np.ones(n), np.ones(m)]))    # a mirror image runs with time turned round: speeds change sign
            if label.startswith('the same'):
                back = np.eye(2 * n + m)
            L, R, stiff, light = half(n, m), half(n, m), rng.exponential(size=n), rng.exponential(size=m) + .05
            e = [E(*join(a, b, n, m, stiff, light)) for a, b in ((L, R), (L, back @ L @ back), (back @ R @ back, R))]
            gaps.append(e[0] - (e[1] + e[2]) / 2)
            scale.append(e[0])
        out[label] = verdict(gaps, scale)

else:
    n = 4
    a1, z1, I1 = np.array([[0, 1], [0, 0.]]), np.diag([1, -1.]), np.eye(2)

    def chain(k, m=n):
        o = np.eye(1)
        for j in range(m):
            o = np.kron(o, z1 if j < k else a1 if j == k else I1)
        return o

    a = [chain(k) for k in range(n)]
    P = np.diag(np.diag(np.linalg.multi_dot([np.eye(16) - 2 * x.T @ x for x in a])))
    U = np.linalg.multi_dot([x + x.T for x in a])                   # trades filled and empty on one side
    even = (np.add.outer(np.diag(P), np.diag(P)) != 0)
    cl, cr = [np.kron(x, np.eye(16)) for x in a], [np.kron(P, x) for x in a]

    def push():
        """Any push at all among four levels, as long as it keeps an even count even: hops, pushes of two, three and four, pairs."""
        h = cx(16, 16) * even
        h = (h + h.conj().T) * 10 ** rng.uniform(-1, .5)
        return h

    def E(hl, hr, t):
        H = np.kron(hl, np.eye(16)) + np.kron(np.eye(16), hr)
        for c, x, y in zip(t, cl, cr):
            hop = c * x.T @ y
            H = H + hop + hop.T
        return np.linalg.eigvalsh(H)[0]

    count = sum(np.diag(x.T @ x) for x in a)
    quarter = np.diag(1j ** count)                                  # so that pairs on the two sides keep step across the wall, as in a Josephson contact
    slip = lambda h: U @ h.conj() @ U.T                             # my first run: the same without it, wrong for pushes that make pairs
    mirror = lambda h: quarter @ slip(h) @ quarter.conj().T
    out = {}
    for label, turn, tries in (('mirror image with plus and minus traded', mirror, 300), ('mirror image without the trade', lambda h: h.conj(), 60),
                               ('traded, but pairs on the two sides out of step', slip, 300)):
        gaps, scale = [], []
        for _ in range(tries):
            L, R, t = push(), push(), rng.exponential(size=n) * 3
            e = [E(L, R, t), E(L, turn(L), t), E(turn(R), R, t)]
            gaps.append(e[0] - (e[1] + e[2]) / 2)
            scale.append(abs(e[0]))
        out[label] = verdict(gaps, scale)

save('wall_' + part, out)
