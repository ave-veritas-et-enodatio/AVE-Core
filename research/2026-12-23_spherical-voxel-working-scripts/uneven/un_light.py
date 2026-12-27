"""Line Q2604. The part of light's answer that would turn its plane, from all filled levels: J_x to A_y less J_y to A_x, at wave number q along z and rate w.
Light is tied to every step by the line integral along the contact, so that nothing depends on the gauge (checked). Writes out/light.json."""
import sys
import numpy as np
from un_net import D, S, S0, SD, lattice, save, screw



def answer(H0, V, k, q, rates, half, weight=None):
    """Odd and even parts for each rate. H0(k) and V(k, i) over arrays of wave numbers; k is the middle of the two, so that a grid with -k for each k
    keeps every likeness of the net exactly."""
    k = k - q / 2
    weight = np.full(len(k), 1 / len(k)) if weight is None else weight
    e, U = np.linalg.eigh(H0(k))
    e2, U2 = np.linalg.eigh(H0(k + q))
    v = [np.einsum('kan,kab,kbm->knm', U2.conj(), V(k, i, q), U, optimize=True) for i in range(2)]   # <n, k+q | V_i | m, k>
    f = np.arange(e.shape[1]) < half
    df = f[None, None, :].astype(float) - f[None, :, None]                                          # filled at k less filled at k+q
    out = []
    for w in rates:
        with np.errstate(divide='ignore', invalid='ignore'):
            den = np.where(df != 0, df / (w + e[:, None, :] - e2[:, :, None]), 0)
        P = np.array([[weight @ (v[i].conj() * v[j] * den).sum((1, 2)) for j in range(2)] for i in range(2)])
        out.append(((P[0, 1] - P[1, 0]) / 2, (P[0, 0] + P[1, 1]) / 2))
    return np.array(out), float((e2[:, half].min() - e[:, half - 1].max()))


# ---- the cubic net
TX, TZ = S[0], S[2]


def cubic(m, b, w):
    G = [np.kron(TX, S[c]) + w * np.kron(S0, S[c]) for c in range(3)]
    H0 = lambda k: (sum(np.sin(k[:, c])[:, None, None] * G[c] for c in range(3)) + (m + (1 - np.cos(k)).sum(1))[:, None, None] * np.kron(TZ, S0) + b * np.kron(TX, S0))
    V = lambda k, i, q: np.cos(k[:, i])[:, None, None] * G[i] + np.sin(k[:, i])[:, None, None] * np.kron(TZ, S0)   # q along z does not enter for x, y
    return H0, V


def grid(n, dense):
    """n^3 points, drawn together round long waves: spacing smaller there by the factor 1 - dense."""
    x = (np.arange(n) + .5) * 2 * np.pi / n - np.pi
    y, w = x - dense * np.sin(x), (1 - dense * np.cos(x)) / n
    return (np.stack(np.meshgrid(y, y, y, indexing='ij'), -1).reshape(-1, 3), np.einsum('i,j,k->ijk', w, w, w).ravel())


def closed(w, q, m):
    s = np.emath.sqrt(w * w - q * q) / (2 * m)
    if abs(s) < 1e-9:
        return 0.
    th = 2 * np.arcsin(s + 0j)
    return float((th / np.sin(th) - 1).real / (2 * np.pi ** 2))


def run_cubic(n, m):
    """b and all rates go with m, so that nothing but the grain is left to change."""
    b, (k, p) = .08 * m, grid(n, .9)
    rates = [0., .4 * m, .8 * m, 1.2 * m, 1.6 * m]
    out = {'points a side': n, 'm': m, 'b': b}
    H0, V = cubic(m, b, 0.)
    odd, _ = answer(H0, V, k, np.array([0, 0, .08 * m]), rates, 2, p)
    slow = [o[0].imag / (b * .08 * m) for o in odd]
    out['screw kind, a field that hardly runs, q = 0.08 m'] = [
        {'rate over m': w / m, 'odd part over b q': float(abs(o)), 'closed form': abs(closed(w, .08 * m, m)), 'ratio': float(abs(o) / abs(closed(w, .08 * m, m)))}
        for w, o in zip(rates, slow)]
    run, top = [], np.sqrt(1 + m)                                                    # the electron's own top speed on this net
    for w, r in zip(rates[1:], slow[1:]):
        for name, c in (('1', 1.), ('the electron\'s own', top)):
            o, _ = answer(H0, V, k, np.array([0, 0, w / c]), [w], 2, p)
            run.append({'rate over m': w / m, 'speed': name, 'over a field that hardly runs': float(o[0][0].imag / (b * w / c) / r)})
    out['screw kind, light that runs'] = run
    H0, V = cubic(m, 0., .5)
    o, _ = answer(H0, V, k, np.array([0, 0, 1.2 * m]), rates[1:], 2, p)
    out['turnbuckle kind, w = 0.5: largest odd part over even part'] = float(max(abs(o[:, 0]) / abs(o[:, 1])))
    return out


# ---- the four-port net with inner states
def threaded(a, b, delta, g=.6, E0=3.):
    TA, TB, T0 = g * screw(a), g * screw(-b), 1j * np.einsum('jab,jbc->jac', SD, screw(delta))

    def fill(fA, fB):
        """fA: weights of the four contacts for steps B to A at the incoming wave number, fB: for steps A to B."""
        H = np.zeros((len(fA), 8, 8), complex)
        H[:, 0:2, 2:4] = np.einsum('kj,jab->kab', fA, T0)
        H[:, 4:6, 2:4] = np.einsum('kj,jab->kab', fA, TA)
        H[:, 6:8, 0:2] = np.einsum('kj,jab->kab', fB, TB)
        H[:, 2:4, 0:2] = np.einsum('kj,jab->kab', fB, T0.conj().transpose(0, 2, 1))
        H[:, 2:4, 4:6] = np.einsum('kj,jab->kab', fB, TA.conj().transpose(0, 2, 1))
        H[:, 0:2, 6:8] = np.einsum('kj,jab->kab', fA, TB.conj().transpose(0, 2, 1))
        return H

    def H0(k):
        H = fill(np.exp(1j * k @ D.T), np.exp(-1j * k @ D.T))
        H[:, [4, 5], [4, 5]], H[:, [6, 7], [6, 7]] = E0, -E0
        return H

    def V(k, i, q):
        f = lambda s: np.exp(-.5j * s) * np.sinc(s / (2 * np.pi))                     # line integral along the contact
        return fill(1j * -D[:, i] * np.exp(1j * k @ D.T) * f(-D @ q), 1j * D[:, i] * np.exp(-1j * k @ D.T) * f(D @ q))
    return H0, V


def run_ports(n):
    k, q = lattice(n), np.array([0, 0, .02])
    out = {'points a side': n}
    H0, V = threaded(.6, -.3, .2)                                                     # gauge check on a net with no likeness at all
    p, qq = k[:50], np.array([.3, -.2, .5])
    out['gauge check'] = float(abs(sum(qq[i] * V(p, i, qq) for i in range(3)) - (H0(p) - H0(p + qq))).max())
    for name, a, b, d in (('opposite threads', np.pi / 4, -np.pi / 4, 0.), ('opposite threads, 20 degrees', np.pi / 9, -np.pi / 9, 0.),
                          ('threads alike', np.pi / 4, np.pi / 4, 0.), ('opposite threads and a contact screw of 0.1', np.pi / 4, -np.pi / 4, .1)):
        H0, V = threaded(a, b, d)
        e, e2 = np.linalg.eigvalsh(H0(k)), None
        gap = float(e[:, 4].min() - e[:, 3].max())
        w = [0., .25 * gap, .6 * gap]
        o, _ = answer(H0, V, k, q, w, 4)
        out[name] = {'gap': gap, 'rates': w, 'odd over even part': [float(abs(x[0]) / abs(x[1])) for x in o], 'odd part over q': [float(x[0].imag / .02) for x in o]}
    return out


if __name__ == '__main__':
    what, n = sys.argv[1], int(sys.argv[2])
    if what == 'cubic':
        save('light_cubic_%d_%s' % (n, sys.argv[3]), run_cubic(n, float(sys.argv[3])))
    else:
        save('light_ports_%d' % n, run_ports(n))
