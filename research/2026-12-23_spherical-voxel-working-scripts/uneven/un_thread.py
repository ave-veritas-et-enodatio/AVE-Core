"""Line Q2603. An inner state on every voxel of the four-port net, at +E0 on A and -E0 on B, with threaded ports. Order of the states: wave on A, wave on B,
inner state of A, inner state of B, two spins each. Writes out/thread.json. The part 'unlike strengths' was added after the lines."""
import numpy as np
from scipy.optimize import brentq
from un_net import D, S, S0, SD, screw, save


def net(k, g=0., E0=4., a=0., b=0., delta=0., trim=True, inner=None, slope=None):
    """a, b: threads on A and on B. delta: a screw of the contacts, alike everywhere. inner: 4 matrices in place of g exp(i a s) and its partner.
    slope = c gives the derivative along axis c in place of the levels' matrix."""
    f = np.exp(1j * D @ k) * (1 if slope is None else 1j * D[:, slope])
    fc = np.exp(-1j * D @ k) * (1 if slope is None else -1j * D[:, slope])
    direct = np.einsum('j,jab->ab', f, 1j * np.einsum('jab,jbc->jac', SD, screw(delta)))
    TA = g * screw(a) if inner is None else inner[0]                                   # into A's inner state from the wave on B
    TB = g * screw(-b) if inner is None else inner[1]                                  # into B's, whose ports point the other way
    CA, CB = np.einsum('j,jab->ab', f, TA), np.einsum('j,jab->ab', fc, TB)
    H = np.zeros((8, 8), complex)
    H[0:2, 2:4], H[4:6, 2:4], H[6:8, 0:2] = direct, CA, CB
    H = H + H.conj().T
    if slope is None:
        H[4:6, 4:6], H[6:8, 6:8] = E0 * S0, -E0 * S0
        if trim:
            C0, C1 = TA.sum(0), TB.sum(0)
            H[2:4, 2:4] += C0.conj().T @ C0 / E0
            H[0:2, 0:2] -= C1.conj().T @ C1 / E0
    return H


def speeds(**o):
    """At long waves: the four levels nearest nought, and the first-order speeds a rho_x s.k + w s.k on them; what is left over is the unevenness by direction."""
    e, U = np.linalg.eigh(net(np.zeros(3), **o))
    i = np.argsort(abs(e))[:4]
    # sort the four into a pair on A and a pair on B: they do not mix at long waves
    P = U[:, i] @ U[:, i].conj().T
    base = np.zeros((8, 4), complex)
    for n, w in enumerate((0, 1, 2, 3)):
        v = P[:, w].copy()
        base[:, n] = v / np.linalg.norm(v)
    V = [base.conj().T @ net(np.zeros(3), slope=c, **o) @ base for c in range(3)]
    r = np.array([[0, 1], [1, 0]])
    w = sum(np.trace(np.kron(S0, S[c]) @ V[c]).real for c in range(3)) / 12
    a = sum(np.trace(np.kron(r, S[c]) @ V[c]).real for c in range(3)) / 12
    left = max(abs(V[c] - w * np.kron(S0, S[c]) - a * np.kron(r, S[c])).max() for c in range(3))
    return {'levels': np.sort(e[i]).tolist(), 'first hand': w + a, 'second hand': w - a, 'uneven by direction': float(left)}


def main():
    out = {}
    o = dict(g=.6, E0=4., a=np.pi / 4, b=-np.pi / 4)
    r = speeds(**o)
    r['by hand, w and a before the share of the inner state'] = [16 / 3 * o['g'] ** 2 / o['E0'], -4 / 3]
    r['share of the wave that is not on the inner state'] = 1 / (1 + 16 * o['g'] ** 2 * np.cos(np.pi / 4) ** 2 / o['E0'] ** 2)
    out['opposite threads, 45 degrees, g 0.6, E0 4'] = r
    stops = []
    rng = np.random.default_rng(2603)
    for _ in range(12):
        chi, E0 = rng.uniform(.15, 1.4), rng.uniform(1, 8)
        f = lambda g: speeds(g=g, E0=E0, a=chi, b=-chi)['first hand']
        g = brentq(f, 1e-3, 20, xtol=1e-13)
        r = speeds(g=g, E0=E0, a=chi, b=-chi)
        fast = r['second hand']
        # the levels themselves, small wave numbers in 20 directions
        w = []
        for _ in range(20):
            n = rng.normal(size=3)
            n *= 1e-4 / np.linalg.norm(n)
            e = np.sort(abs(np.linalg.eigvalsh(net(n, g=g, E0=E0, a=chi, b=-chi))))[:4] / 1e-4
            w.append(e)
        w = np.array(w)
        stops.append({'thread in degrees': np.degrees(chi), 'E0': E0, 'g at the stop': g, 'g^2 sin 2chi / (E0 u / 4)': g * g * np.sin(2 * chi) / (E0 / 4),
                      'largest of the four levels at long waves': max(abs(v) for v in r['levels']), 'speed of the fast hand': fast,
                      'slow over fast, from the levels': float(w[:, :2].max() / w[:, 2:].min()), 'fast hand, spread over 20 directions': float(np.ptp(w[:, 2:]) / w[:, 2:].mean()),
                      'trim that keeps left wave and twin from pairing, in steps': 16 * g * g * np.cos(chi) ** 2 / E0})
    out['stops'] = stops
    alike = []
    for delta in (.05, .2, .5):
        e = np.linalg.eigvalsh(net(np.zeros(3), delta=delta))
        e = np.sort(e[np.argsort(abs(e))])
        low = np.sort(np.linalg.eigvalsh(net(np.zeros(3), delta=delta)[:4, :4]))
        n = 1e-5 * np.array([.3, -.5, np.sqrt(1 - .34)])
        q = np.sort(np.linalg.eigvalsh(net(n, delta=delta)[:4, :4]))
        alike.append({'screw': delta, 'levels apart': low[2] - low[1], '8 sin': 8 * np.sin(delta), 'speed of the one hand': (q[3] - q[2]) / 2e-5, 'of the other': (q[1] - q[0]) / 2e-5})
    out['contact screw alike everywhere'] = alike
    r = speeds(g=.6, E0=4., a=np.pi / 4, b=np.pi / 4)
    out['threads alike on plus and minus, for comparison'] = r

    # added after the lines: Grant's own form, four unlike strengths, like meets like, with plus and minus voxels in turn and no thread
    rows = []
    for eps in (.4, .2, .1):
        c = 1 + eps * np.array([1., .4, -.3, -1.1])
        inner = [c[:, None, None] * 1j * SD * .8, c[:, None, None] * -1j * SD * .8]
        o = dict(E0=4., inner=inner)
        d = []
        x = rng.normal(size=(400, 3))
        x = np.concatenate([x, -x, x[:, [1, 2, 0]], -x[:, [1, 2, 0]], x[:, [2, 0, 1]], -x[:, [2, 0, 1]]])
        for n in x / np.linalg.norm(x, axis=1)[:, None] * 1e-4:
            e, U = np.linalg.eigh(net(n, **o))
            i = np.argsort(abs(e))[:4]
            i = i[np.argsort(e[i])][2:]                                                    # the two rising levels
            s = [float((U[:, j].conj() @ np.kron(np.eye(4), np.einsum('c,cab->ab', n / 1e-4, S)) @ U[:, j]).real) for j in i]
            v = e[i] / 1e-4
            d.append((v[np.argmax(s)] - v[np.argmin(s)]) / v.mean())
        rows.append({'unevenness': eps, 'speeds of the two hands differ by, at most': float(max(np.abs(d))), 'mean over directions': float(np.mean(d)),
                     'levels': speeds(**o)['levels']})
    out['unlike strengths, plus and minus in turn, no thread (added)'] = rows
    save('thread', out)


if __name__ == '__main__':
    main()
