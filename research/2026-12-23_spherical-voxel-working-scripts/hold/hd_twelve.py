"""Added after the independent check, a quick look only: is the foam with 12 walls, which lies some 29 beats a voxel under Kelvin's, held against small pushes with long waves?
There six voxels meet in some corners. Any push that breaks such a corner opens a very narrow wall, and with whole lines each new wall costs in proportion to the push itself. That holds.
What is left are the pushes that keep all six-voxel corners whole ('halfway': with every wall halfway between two middles as well, s = 0). Their second slopes are worked here as in hd_long.py: middles stretched by a n, walls by a n + s n n, with an even
change of shape of the same room added in second order, so that the corners stay whole. Light with springs on the 12 walls and 24 seams that are there."""
from hd_drawn import *
from scipy.linalg import null_space
CUBE = 4 ** (1 / 3) * np.eye(3); FCC = 4 ** (1 / 3) / 2 * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0.]])
class Slid(Foam):
    """one voxel; middles on the lattice L, walls on the lattice L (1 + S)"""
    def __init__(s, L, S, rng=2):
        s.full = None; Foam.__init__(s, np.zeros((1, 3)), np.zeros(1), L, rng); s.full = -np.einsum('pa,ab,pb->p', s.P, S, s.P); q, W = s.P[s.T], s.full[s.T]
        b = .5 * ((q[:, 1:] ** 2).sum(2) - (q[:, :1] ** 2).sum(2) - W[:, 1:] + W[:, :1]); s.y = np.linalg.solve(s.D, b[..., None])[..., 0]; s.measure(); s.want = abs(np.linalg.det(L @ (np.eye(3) + S)))
    measure = Stretched.measure
def state(n, p, kelvin=False):
    n = np.array(n, float); n /= np.linalg.norm(n); a, st = p[:3], p[3]; G = np.eye(3) + np.outer(n, a); S = st / (1 + a @ n) * np.outer(n, n); d = np.zeros(3)
    if not kelvin:
        for _ in range(30):                                  # an even change of shape, room kept, so that the three axes of the cube stay equally long as the walls see them
            M = CUBE @ np.diag(np.exp(d)) @ G; r = np.einsum('ia,ab,ib->i', M, np.eye(3) + S, M) / CUBE[0, 0] ** 2; r -= r.mean()
            if abs(r).max() < 1e-13: break
            d -= r / 2; d -= d.mean()
    L = (PRIM if kelvin else FCC @ (np.eye(3) + 1e-7 * np.random.default_rng(4).normal(size=(3, 3)))) @ np.diag(np.exp(d)) @ G; return Slid(L, S), d
def energies(n, p, m=10, kelvin=False):
    F, d = state(n, p, kelvin); assert abs(F.V[0] - F.want) < 1e-7, (F.V, F.want); ks = grid(m, F.L)
    return np.array([exact(F, ks)[0], F.plain(ks)] + [F.sea(ks, *k) for k in KIN]), d
def slopes(n, d=.01, kelvin=False, m=10, half=False):
    n1 = np.array(n) / np.linalg.norm(n); T = np.eye(4)
    if not kelvin:                                           # pushes that keep the corners whole in first order: 2 a_i n_i + s n_i^2 alike for i = x, y, z
        R = np.array([np.r_[2 * n1[i] * np.eye(3)[i], n1[i] ** 2] for i in range(3)]); T = null_space(np.vstack([R - R.mean(0), [0, 0, 0, 1.]]) if half else R - R.mean(0), rcond=1e-9)
    f = lambda c: energies(n, T @ np.array(c), m, kelvin)[0]; q = T.shape[1]; e = np.eye(q) * d; z = f(np.zeros(q)); one = [(f(x), f(-x)) for x in e]; H = np.zeros((len(z), q, q))
    for i in range(q):
        H[:, i, i] = (one[i][0] + one[i][1] - 2 * z) / d ** 2
        for j in range(i): H[:, i, j] = H[:, j, i] = (f(e[i] + e[j]) + f(-e[i] - e[j]) - f(e[i] - e[j]) - f(e[j] - e[i])) / (4 * d ** 2)
    return z, H, T
if __name__ == '__main__':
    print("check on Kelvin's foam, cube's corner (hd_long.py has 21.1 16.2 11.4 24.8 21.0 17.5): " + ' '.join('%.1f' % borne(12 * H[0] + 4 * H[1], h, range(4))[0] for z, H, T in [slopes((1, 1, 1), kelvin=True, m=8)] for h in H[2:]))
    z = energies((1, 0, 0), np.zeros(4))[0]; print('12 walls: one kind of light, plain, seas: ' + ' '.join('%.3f' % x for x in z))
    ways = (("cube's edge", (1, 0, 0)), ('diagonal of a face', (1, 1, 0)), ("cube's corner", (1, 1, 1)), ('between, 2 1 0', (2, 1, 0)), ('between, 2 1 1', (2, 1, 1)), ('between, 2 2 1', (2, 2, 1)), ('between, 3 2 1', (3, 2, 1)))
    for half in (False, True):
        print('electron-like waves borne by 12 and 4, long waves, corners kept whole%s        ' % (', walls halfway' if half else '') + ' '.join('%7s' % x for x in nm))
        for w, n in ways:
            z, H, T = slopes(n, half=half); D = 12 * H[0] + 4 * H[1]; a = [borne(D, h, range(T.shape[1])) for h in H[2:]] if T.shape[1] else None
            print('%-20s ways left %d; the hold itself %-22s' % (w, T.shape[1], np.round(np.linalg.eigvalsh(D), 1) if a else '-') + ' '.join('%7.1f' % x[0] for x in a or []), flush=True)
