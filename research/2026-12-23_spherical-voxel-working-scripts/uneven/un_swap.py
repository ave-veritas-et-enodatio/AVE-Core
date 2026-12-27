"""Line Q2602. Which ports and pushes keep plus and minus alike, and what that does to the twin. Small nets worked in full: 256 states each.
one cell    two voxels, four contacts, two spins, two labels, closed on itself with a twist
one hand    the four-voxel cell of Q2601, every voxel with four unlike strengths and one hand, two spins, no label
For every voxel and spin: the answer G to adding or taking out one wave, at beats i w. Re G is nought if the two are mirror images (the swap),
G(A, up) = G(B, down) if the mirror holds, and G(A, up) = -conj G(B, down) if only both together do. Writes out/swap.json."""
import numpy as np
from un_net import D, S, S0, SD, save

BETA, BEATS = 10., np.array([.1, .3, 1., 3.])
N = 8
Z, up, one = np.diag([1., -1.]), np.array([[0, 1.], [0, 0]]), np.eye(2)


def many(ops):
    m = np.ones((1, 1))
    for o in ops:
        m = np.kron(m, o)
    return m


C = np.array([many([Z] * i + [up] + [one] * (N - 1 - i)) for i in range(N)]).astype(complex)
CD = C.conj().transpose(0, 2, 1)
PAIR = np.einsum('iab,jbc->ijac', CD, C)


def bilinear(rows, T, cols):
    return np.einsum('ij,ijab->ab', T, PAIR[np.ix_(rows, cols)])


class Net:
    def __init__(self, voxels, contacts, label):
        """contacts: list of (A, B, port)."""
        self.v, self.w = voxels, N // voxels
        self.contacts, self.label = contacts, label
        L = np.eye(self.w // 2)
        self.at = lambda x: list(range(x * self.w, (x + 1) * self.w))
        self.grow = lambda m: np.kron(m, L)
        self.n = [bilinear(self.at(x), np.eye(self.w), self.at(x)) for x in range(voxels)]
        self.Q = sum(self.n) - N / 2 * np.eye(2 ** N)
        self.s = [[bilinear(self.at(x), self.grow(S[c]) / 2, self.at(x)) for c in range(3)] for x in range(voxels)]
        self.t = [[bilinear(self.at(x), np.kron(S0, S[c]) / 2, self.at(x)) for c in range(3)] for x in range(voxels)] if label else None

    def steps(self, k):
        """The plain step h and the spinless step s through each contact."""
        h, s = [], []
        for a, b, j in self.contacts:
            f = np.exp(1j * D[j] @ k)
            for T, out in ((1j * SD[j], h), (S0, s)):
                m = bilinear(self.at(a), self.grow(T) * f, self.at(b))
                out.append(m + m.conj().T)
        return h, s

    def answer(self, H):
        e, U = np.linalg.eigh(H)
        w = np.exp(-BETA * (e - e[0]))
        w /= w.sum()
        gap = e[None] - e[:, None]
        G = np.zeros((self.v, 2, len(BEATS)), complex)
        for x in range(self.v):
            for sp in range(2):
                for l in range(self.w // 2):
                    m = abs(U.conj().T @ C[x * self.w + sp * (self.w // 2) + l] @ U) ** 2 * (w[:, None] + w[None])
                    G[x, sp] += [(m / (1j * b - gap)).sum() for b in BEATS]
        return G / (self.w // 2)


def sym(a, b):
    return (a @ b + b @ a) / 2


def push(net, h, s, rng, blind_to_mirror):
    """A random push that doesn't know plus from minus. If blind_to_mirror, one that a mirror leaves alone as well."""
    I, n0 = np.eye(2 ** N), net.w / 2
    q = [m - n0 * I for m in net.n]
    U = rng.normal(size=net.v)
    if blind_to_mirror:
        U[:] = U[0]
    H = sum(U[x] * q[x] @ q[x] for x in range(net.v))
    for c, (a, b, j) in enumerate(net.contacts):
        H = H + rng.normal() * q[a] @ q[b] + rng.normal() * sum(net.s[a][i] @ net.s[b][i] for i in range(3))
        if net.label:
            H = H + rng.normal() * sum(net.t[a][i] @ net.t[b][i] for i in range(3))
    m = len(h)
    X, Y, W = (rng.normal(size=(m, m)) for _ in range(3))
    for a in range(m):
        ha, sa = sum(X[a, b] * h[b] for b in range(m)), sum(Y[a, b] * s[b] for b in range(m))
        H = H + sym(h[a], ha) / m + sym(s[a], sa) / m
        if not blind_to_mirror:
            H = H + sym(h[a], sum(W[a, b] * s[b] for b in range(m))) / m
    return H / 2


def misses(G, net):
    swap = abs(G.real).max()
    if net.v != 2:
        return swap, None, None
    return swap, abs(G[0, 0] - G[1, 1]).max(), abs(G[0, 0] + G[1, 1].conj()).max()


one_cell = Net(2, [(0, 1, j) for j in range(4)], True)
# the four-voxel cell of Q2601: A0, A1 = voxels 0, 1; B0, B1 = 2, 3; ports 0, 1 stay in their cell, 2, 3 go to the other
hand_contacts = [(a, 2 + (a + (j > 1)) % 2, j) for a in range(2) for j in range(4)]
one_hand = Net(4, hand_contacts, False)


def strengths(e):
    """Strength of each contact of the four-voxel cell: colors 0 1 2 3 at A0, 1 0 3 2 at A1."""
    return [e[[0, 1, 2, 3][j]] if a == 0 else e[[1, 0, 3, 2][j]] for a, b, j in hand_contacts]


rng = np.random.default_rng(2602)
rows = []
AX = rng.normal(size=(40, 3))
for i in range(40):                                                                  # 1. blind to plus and minus: any ports, any push
    V, k = [0, 1, 3, 10][i % 4], AX[i]
    for name, net in (('one cell', one_cell), ('one hand', one_hand)):
        h, s = net.steps(k)
        if net is one_cell:
            a, b = rng.uniform(.5, 1.5, 4), rng.uniform(-1, 1, 4)
        else:
            a, b = strengths(rng.uniform(.3, 1.7, 4)), np.zeros(8)
        H = sum(x * m for x, m in zip(a, h)) + sum(x * m for x, m in zip(b, s)) + V * push(net, h, s, rng, False)
        G = net.answer(H)
        rows.append({'kind': 'blind to plus and minus', 'net': name, 'push': V, 'swap': misses(G, net)[0], 'mirror': misses(G, net)[1], 'size': abs(G).max()})
for i in range(24):                                                                  # 2. knows plus from minus, not left from right; 3. the screw follows the charge
    V, k = [0, 1, 3, 10][i % 4], AX[i]
    h, s = one_cell.steps(k)
    a = rng.uniform(.5, 1.5, 4)
    base = sum(x * m for x, m in zip(a, h)) + V * push(one_cell, h, s, rng, True)
    c = rng.normal(size=4)
    c /= abs(c).mean()
    for kind, st in (('knows plus from minus only', h), ('screw follows the charge', s)):
        G = one_cell.answer(base + sum(x * sym(one_cell.Q, m) for x, m in zip(c, st)))
        m = misses(G, one_cell)
        rows.append({'kind': kind, 'net': 'one cell', 'push': V, 'swap': m[0], 'mirror': m[1], 'both': m[2], 'size': abs(G).max()})
out = {}
for kind in dict.fromkeys(r['kind'] for r in rows):
    for net in dict.fromkeys(r['net'] for r in rows if r['kind'] == kind):
        for what in ('swap', 'mirror', 'both'):
            v = [r[what] for r in rows if r['kind'] == kind and r['net'] == net and r.get(what) is not None]
            if v:
                out['%s, %s, %s misses by' % (kind, net, what)] = {'least': min(v), 'median': float(np.median(v)), 'most': max(v), 'draws': len(v)}
save('swap', {'summary': out, 'rows': rows})
