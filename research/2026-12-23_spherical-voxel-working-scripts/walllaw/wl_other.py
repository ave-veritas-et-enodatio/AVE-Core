"""Q2529: does any other foam cost less than Kelvin's under a grip or a favorite room, and does the cost rise in the end when a foam is drawn, pressed or finely divided?
Light with whole lines; the laws are set so that Kelvin's foam rests at level nought with that noise. Every foam is taken at its best size: least cost for each room.
usage: wl_other.py ordered LAWS | wl_other.py chance LAW FROM TO [VOXELS]"""
from wl_lib import *
from scipy.optimize import minimize, minimize_scalar
from scipy.spatial import QhullError
import wl_run as wr
import wl_run2 as w2

NW = KEL['F'].lightw(hd.grid(10, KEL['F'].L), tol=1e-10) / 2


class RoomW(Room):
    def cost(s, F): v = F.V - 1; return NW * (-1 + v / 3 + s.k * v * v / 2).sum()
    def parts(s, F): return dict(EV=NW * (1 / 3 + s.k * (F.V - 1)))
    def rooms(s, V): return NW * (-1 + (V - 1) / 3 + s.k * (V - 1) ** 2 / 2)


class GripW(Grip):
    def parts(s, F): return dict(EA=s.sig(F.l), El=F.A * s.dsig(F.l))


class Bubble:
    """liquid and vapor, added after the fixed lines: a film round each voxel that pulls with a N / A1 for each area, and in each voxel the same share of vapor that can not leave.
    q says how the vapor pushes back: 0 at one temperature, 1/3 a wave trapped in the voxel, 2/3 a cold gas of plain atoms (the last two swap no heat). The price b makes the level nought.
    A vapor that comes and goes knows only the whole room: that is the soap film law Soap((1 - 2a)/3, a, 0, (4 + a)/3)"""
    def __init__(s, a, q=0.): s.a, s.q, s.T, s.b = a, q, (2 * a - 1) / 3, a + 1
    def push(s, V): return s.T * (np.expm1(-s.q * np.log(V)) / s.q if s.q else -np.log(V))
    def at(s, F, x): return NW * (s.a * F.A.sum() / A1 * x * x + s.push(F.V * x ** 3).sum() - s.b * F.n)
    def cost(s, F): return s.at(F, 1.)
    def parts(s, F): return dict(EA=NW * s.a / A1, EV=-NW * s.T * F.V ** (-s.q - 1))


LAW = {**{'bubble%g' % a: Bubble(a) for a in (.8, .9, 1., 2., 5.)}, 'wave1': Bubble(1., 1 / 3), 'cold1': Bubble(1., 2 / 3), 'grip86': GripW(8, 6, NW), 'grip126': GripW(12, 6, NW), 'grip97': GripW(9, 7, NW), 'room10': RoomW(10.), 'room3': RoomW(3.), **{'spring%g' % k: Tether(k, NW) for k in (0., 1., 2., 3., 4., 5., 6., 7., 10., 15., 20.)}}


def at_size(law, F, phi, x):
    """cost of the box when all lengths are x times as long; phi is its noise at x = 1"""
    if hasattr(law, 'at'): return law.at(F, x) + phi / x
    if hasattr(law, 'sig'): return (F.A * law.sig(F.l * x)).sum() * x * x + phi / x
    return law.rooms(F.V * x ** 3).sum() + phi / x


def best(law, F, phi):
    """best size and what a voxel costs there, for each unit of room (the level), by a search over sizes. A film's cost for each room dies out as voxels are blown up without end: there only near sizes count"""
    xs = np.geomspace(*((.7, 1.45) if hasattr(law, 'at') else (.25, 120)), 900); c = [at_size(law, F, phi, x) / F.n / x ** 3 * F.n / F.V.sum() for x in xs]; i = int(np.argmin(c)); lo, hi = xs[max(i - 1, 0)], xs[min(i + 1, 899)]
    r = minimize_scalar(lambda x: at_size(law, F, phi, x) / x ** 3 / F.V.sum(), bounds=(lo, hi), method='bounded'); return r.x, r.fun, i in (0, 899)


def tcp(kind):
    if kind == 'A15': X = [(0, 0, 0), (.5, .5, .5), (.25, 0, .5), (.75, 0, .5), (.5, .25, 0), (.5, .75, 0), (0, .5, .25), (0, .5, .75)]; big = 2
    else:
        fcc = np.array([(0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0)])
        X = np.vstack([p + fcc for p in np.array([(0, 0, 0), (.25, .25, .25), (.625, .625, .625), (.625, .875, .875), (.875, .625, .875), (.875, .875, .625)])]) % 1; big = 8
    X = np.array(X, float); a = len(X) ** (1 / 3); return X * a, np.eye(3) * a, big


def ordered(names):
    out = []; say(out, 'noise on Kelvin\'s foam with whole lines %.4f beats a voxel; the laws rest at level nought there' % NW)
    H = {}
    F = KEL['F']; H['Kelvin'] = (F, NW * 2)
    L = np.linalg.inv(np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1.]])) * 4 ** (1 / 3); L = L @ (np.eye(3) + 1e-5 * wr.HAIR); L /= abs(np.linalg.det(L)) ** (1 / 3)
    F = hd.Foam(np.zeros((1, 3)), np.zeros(1), L, rng=2); H['twelve walls'] = (F, F.lightw(hd.grid(8, L), tol=1e-9))
    for kind in ('A15', 'C15'):
        X, L, big = tcp(kind); n = len(X); ks = hd.grid(2, L); low = None
        for w in np.linspace(-.15, .15, 13):                                    # one size against the other
            ww = np.r_[np.full(big, w), np.zeros(n - big)]; F = hd.Foam(X, ww, L); H['%s w %+.3f' % (kind, w)] = (F, F.lightw(ks, tol=1e-8))
    say(out, '%-16s %7s %7s %7s | level under each law, beats a room (best size)' % ('foam', 'walls', 'seams', 'noise'), *['%-18s' % k for k in names])
    for k, (F, phi) in H.items():
        r = [best(LAW[z], F, phi) for z in names]
        if ' w ' not in k: say(out, '%-16s %7.4f %7.4f %7.3f |' % (k, F.A.sum() / F.n, F.le.sum() / F.n, phi / F.n), *['%+8.3f (%.3f)%s ' % (x[1], x[0], '!' if x[2] else '') for x in r])
        else: low = low or {}; low.setdefault(k.split()[0], []).append((k, F, phi, r))
    for kind, rows in low.items():
        for j, z in enumerate(names):
            k, F, phi, r = min(rows, key=lambda t: t[3][j][1]); say(out, '%-16s %7.4f %7.4f %7.3f | %s: %+8.3f (%.3f), rooms %.3f and %.3f' % (k, F.A.sum() / F.n, F.le.sum() / F.n, phi / F.n, z, r[j][1], r[j][0], F.V.max(), F.V.min()))
    c = sum(np.sqrt(4 * sum(np.sin(np.array(q) / 2) ** 2)) for q in itertools.product((np.arange(24) + .5) * np.pi / 12, repeat=3)) / 24 ** 3
    class Cube: pass
    F = Cube(); F.A = np.ones(3); F.l = np.ones(3); F.V = np.ones(1); F.n = 1
    say(out, '%-16s %7.4f %7.4f %7.3f |' % ('exact cubes', 3, 3, c), *['%+8.3f (%.3f) ' % best(LAW[z], F, c)[1::-1] for z in names], ' set apart, see the test note')
    say(out, 'drawn or pressed, each at its best size: level under each law')
    for tag, fun, fs in (('edge', w2.edge, (1.1, 1.2, 1.26, 1.4, 1.8, 3., 6., 10., 20.)), ('corner line', wr.shape, (.05, .1, .2, .5, .8, 1.3, 2., 2.52, 4., 7., 12., 20.))):
        for f in fs:
            row = []
            if tag == 'edge':
                a, cc = 2 ** (1 / 3) / np.sqrt(f), 2 ** (1 / 3) * f; L = np.array([[a, 0, 0], [0, a, 0], [a / 2, a / 2, cc / 2]])
            else: X, L = hd.abc(f)
            L = L @ (np.eye(3) + 1e-5 * wr.HAIR); L = L / abs(np.linalg.det(L)) ** (1 / 3); F = hd.Foam(np.zeros((1, 3)), np.zeros(1), L, rng=(3, 3, 4)); phi = F.lightw(hd.grid(6, L), tol=1e-8)
            r = [best(LAW[z], F, phi) for z in names]; say(out, '%-11s %6.2f noise %7.3f |' % (tag, f, phi), *['%+8.3f (%.3f)%s ' % (x[1], x[0], '!' if x[2] else '') for x in r])
    keep(out, 'wl_other_ordered_%s.txt' % names[0])


def settle(law, seed, n=16, it=150, start=None):
    """a foam as it fell, let slide downhill in places, sizes and box: least cost for each room"""
    X0, L0 = hd.dart(n, .75, seed) if start is None else start; n = len(X0); k0 = np.array([.25, .25, .25]); last = {}
    def f(p):
        u, w, e = p[:3 * n].reshape(n, 3), p[3 * n:4 * n], p[4 * n:]; M = np.eye(3) + np.array([[e[0], e[3], e[4]], [e[3], e[1], e[5]], [e[4], e[5], e[2]]])
        L = L0 @ M
        try:
            F = hd.Foam((X0 + u) @ M, w, L)
            if F.V.min() < 1e-4: raise AssertionError
        except (AssertionError, KeyError, ValueError, QhullError, np.linalg.LinAlgError): return 1e3, np.zeros_like(p)
        E, EC, EK = noise_quick(F, k0 @ (2 * np.pi * np.linalg.inv(L)))
        E += law.cost(F); part = law.parts(F)
        gX, gw, T = slopes(F, EA=EC / F.l + part.get('EA', 0), El=-EC * F.A / F.l ** 2 + part.get('El', 0), Ele=EK / F.ar, Ear=-EK * F.le / F.ar ** 2, EV=part.get('EV'), box=True)
        V = abs(np.linalg.det(L)); inv = np.linalg.inv(M); T = inv.T @ T; T = .5 * (T + T.T); T = T / V - E / V * .5 * (inv + inv.T); last['F'] = F
        return E / V * n, np.r_[(gX @ M.T).ravel() / V, gw / V, T[0, 0], T[1, 1], T[2, 2], 2 * T[0, 1], 2 * T[0, 2], 2 * T[1, 2]] * n
    p = np.zeros(4 * n + 6); nf = 0; J = None; far = [(-2, 2)] * (3 * n) + [(-1, 1)] * n + [(-.6, 1.5)] * 3 + [(-.8, .8)] * 3
    for turn in range(4):                                                        # started anew a few times, for walls that open and shut leave creases
        r = minimize(f, p, jac=True, method='L-BFGS-B', bounds=far, options=dict(maxiter=it, maxfun=it, maxcor=15)); p = r.x; nf += r.nfev
        if J is not None and J - r.fun < 1e-3 * n: break
        J = r.fun
    J, _ = f(p); return J / n, last['F'], nf


if __name__ == '__main__':
    if sys.argv[1] == 'ordered': ordered(sys.argv[2:] or list(LAW))
    else:
        name = sys.argv[2]; out = []; n = int(sys.argv[5]) if len(sys.argv) > 5 else 16
        for seed in range(int(sys.argv[3]), int(sys.argv[4])):
            J, F, nf = settle(LAW[name], seed, n); phi = noise(F, hd.grid(2, F.L), tol=1e-7)[0]; b = best(LAW[name], F, phi)
            say(out, '%s seed %2d: level %+.3f beats a room after %d steps; with more waves %+.3f; %.2f walls over 0.02 a voxel, noise %.2f, rooms %.2f to %.2f, room a voxel %.3f'
                % (name, seed, J, nf, b[1], 2 * (F.A > .02).sum() / F.n, phi / F.n, F.V.min(), F.V.max(), F.V.mean()))
        keep(out, 'wl_chance%d_%s_%02d.txt' % (n, name, int(sys.argv[3])))
