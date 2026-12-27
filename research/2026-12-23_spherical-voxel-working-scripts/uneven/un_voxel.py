"""Lines Q2600 and Q2601. One voxel's hand from four strengths, and the whole net's hand. Writes out/voxel.json."""
import itertools
import numpy as np
import sympy as sp
from un_net import D, S, S0, SD, save


def sign(p):
    return (-1) ** sum(p[a] > p[b] for a in range(4) for b in range(a + 1, 4))


# ---- Q2600: count the numbers that turns leave alone, and those that mirrors leave alone too, order by order
t = sp.symbols('t')


def count(group):
    """Molien's sum: how many independent numbers of each order the group leaves alone."""
    total = 0
    for p in group:
        m = sp.zeros(4)
        for a in range(4):
            m[p[a], a] = 1
        total += 1 / (sp.eye(4) - t * m).det()
    return [int(c) for c in sp.Poly(sp.series(sp.together(total / len(group)), t, 0, 9).removeO(), t).all_coeffs()[::-1]]


every = list(itertools.permutations(range(4)))
turns = [p for p in every if sign(p) == 1]
kept, plain = count(turns), count(every)
x = sp.symbols('x0:4')
diffs = sp.prod(x[a] - x[b] for a in range(4) for b in range(a + 1, 4))
swapped = all(sp.expand(diffs.subs(dict(zip(x, [x[p[a]] for a in range(4)])), simultaneous=True) - sign(p) * diffs) == 0 for p in every)
one = {'numbers left alone by turns, by order': kept, 'by turns and mirrors': plain, 'reversed by mirrors': [a - b for a, b in zip(kept, plain)],
       'product of six differences: kept by turns, reversed by mirrors': bool(swapped)}

# ---- Q2601a: like meets like, all voxels the same way: the mirror about a contact's middle
rng = np.random.default_rng(310)
worst = 0
for _ in range(200):
    u, k = rng.uniform(0.1, 2, 4), rng.normal(size=3) * 3
    step = lambda k: np.einsum('j,jab->ab', 1j * u * np.exp(1j * D @ k), SD)
    H = lambda k: np.block([[0 * S0, step(k)], [step(k).conj().T, 0 * S0]])
    P = np.kron(S[1], S0)
    worst = max(worst, abs(P @ H(-k) @ P - H(k)).max())

# ---- Q2601b: every way to lay four strengths on small cells so that like meets like and all voxels have one hand
A = [np.array(v) for v in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))]          # B's cell that port j of the A voxel in cell 0 reaches: d_j - d_0


def cells(n):
    """Coarser lattices of n cells, as triangular whole-number tables."""
    for a in range(1, n + 1):
        for b in range(1, n + 1):
            for c in range(1, n + 1):
                if a * b * c == n:
                    for p in range(b):
                        for q in range(c):
                            for r in range(c):
                                yield np.array([[a, p, q], [0, b, r], [0, 0, c]])


def home(v, h):
    v = np.array(v)
    for i in range(3):
        v = v - (v[i] // h[i, i]) * h[i]
    return tuple(v)


found = {}
for n in (1, 2):
    good = tried = 0
    for h in cells(n):
        places = sorted({home(v, h) for v in itertools.product(range(n), repeat=3)})
        assert len(places) == n
        for laid in itertools.product(every, repeat=n):
            tried += 1
            if len({sign(p) for p in laid}) > 1:
                continue
            a = dict(zip(places, laid))
            ok = True
            for b in places:                                                       # port j of the B voxel in cell b meets the A voxel in cell b - A[j]
                c = [a[home(np.array(b) - A[j], h)][j] for j in range(4)]
                if len(set(c)) < 4 or sign(c) != -sign(laid[0]):                   # its contacts point the other way, so one hand means the other order
                    ok = False
                    break
            good += ok
    found['%d voxels in a cell' % (2 * n)] = {'ways tried': tried, 'one hand throughout': good}

# ---- Q2601c: levels of the left and the right wave on the four-voxel cell
K = np.array([2 * np.pi / (4 / np.sqrt(3)), 0, 0])                                # K.(d_1 - d_3) = half a turn


def blocks(k, x, y):
    """The step from B to A in the two foldings: rows a_0, a_K; columns b_0, b_K."""
    m = np.array([x, -x, y, -y])
    D0 = np.einsum('j,jab->ab', 1j * np.exp(1j * D @ k), SD)
    DK = np.einsum('j,jab->ab', 1j * np.exp(1j * D @ (k + K)), SD)
    M0 = np.einsum('j,jab->ab', 1j * m * np.exp(1j * D @ k), SD)
    MK = np.einsum('j,jab->ab', 1j * m * np.exp(1j * D @ (k + K)), SD)
    return np.block([[D0, MK], [M0, DK]])


def level(k, x, y):
    B = blocks(k, x, y)
    return np.linalg.eigh(np.block([[0 * B, B], [B.conj().T, 0 * B]]))


def hand(x, which, r=2e-4, n=24):
    """Flux of the lower wave of a pair through a small ball round long waves: the pair's hand."""
    th, ph = np.linspace(0, np.pi, n + 1), np.linspace(0, 2 * np.pi, n + 1)
    v = np.array([[level(r * np.array([np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), np.cos(a)]), x, x)[1][:, which] for b in ph[:-1]] for a in th])
    v = np.concatenate([v, v[:, :1]], 1)
    lk = lambda a, b: (a.conj() * b).sum(-1)
    f = lk(v[:-1, :-1], v[1:, :-1]) * lk(v[1:, :-1], v[1:, 1:]) * lk(v[1:, 1:], v[:-1, 1:]) * lk(v[:-1, 1:], v[:-1, :-1])
    return float(np.angle(f).sum() / (2 * np.pi))


rows = []
for x, y in ((.05, .05), (.02, .02), (.01, .01), (.05, .02), (.05, .01), (.03, -.04), (.05, 0)):
    B = blocks(np.zeros(3), x, y)
    eff = B[:2, :2] - B[:2, 2:] @ np.linalg.inv(B[2:, 2:]) @ B[2:, :2]              # the zone's edge taken out exactly, at level nought
    e = level(np.zeros(3), x, y)[0]
    rows.append({'x': x, 'y': y, 'levels at long waves': e[2:6].tolist(), 'apart, by the part that has a hand': float(np.trace(eff).real),
                 'over xy': float(np.trace(eff).real / (x * y)) if y else None})
hands = {'upper pair': hand(.05, 4), 'lower pair': hand(.05, 2)}
save('voxel', {'Q2600': one, 'Q2601 like meets like, the mirror misses by': worst, 'Q2601 cells': found, 'Q2601 levels': rows,
               'Q2601 hands of the two pairs at x = y = 0.05': hands, 'by hand, 8 / sqrt 3': 8 / np.sqrt(3)})
