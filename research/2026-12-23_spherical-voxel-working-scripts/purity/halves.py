"""Q1656, Q1657, Q1658, Q1659, Q1663, first half of Q1664, Q1667: the two halves of the electron in a balanced mix, at rest and on the run.
usage: halves.py <mix> [grid] [depths, comma separated]

New half = one of the two pairs of waves that stay at nought.  Its true own half is a 2x2 matrix a0 + i sigma.a at each point
(rows: spin of the true half, columns: spin of the new half); S is the share of a0, V that of a, S' and V' the same for the true other half."""
import os, sys, time
import numpy as np
import scipy.fft as sf

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'loop'))
from walls import Sponge                                                    # noqa: E402
from waves import Wave, SX, SY, SZ                                          # noqa: E402

PAULI = [SX, SY, SZ]; I2 = np.eye(2)
G5 = np.kron(SZ, I2); AL = [np.kron(SZ, q) for q in PAULI]; B0 = np.kron(SX, I2); BQ = 1j * B0 @ G5   # beta and its quarter turn


def inside(U, O):
    return np.einsum('iag,ab,jbg->ij', U.conj(), O, U)


def frame(a):
    """2x2 unitary that brings three matrices u*(rotated Pauli) to +-u*(Pauli); returns it and the sign of the hand"""
    w, C = np.linalg.eigh(a[2]); C = C[:, ::-1]                               # up first
    x = C.conj().T @ a[0] @ C
    C = C @ np.diag([1, np.conj(x[0, 1]) / abs(x[0, 1])])
    y = C.conj().T @ a[1] @ C
    return C, np.sign((y[0, 1] * 1j).real)                                    # +1: Pauli y as it stands


def split(V):
    """the four waves at rest: top speed, new halves in a clean frame, and the four shares of each"""
    n = V.shape[0]; Y = V.reshape(n, 4, -1)
    a = [inside(Y, o) for o in AL]
    u = np.sqrt(np.mean([np.trace(x @ x).real / n for x in a]))
    chi = -1j * a[0] @ a[1] @ a[2] / u ** 3
    w, C = np.linalg.eigh((chi + chi.conj().T) / 2)
    out = {'u': u, 'round': max(np.abs(x @ y + y @ x - 2 * u * u * (i == j) * np.eye(4)).max() for i, x in enumerate(a) for j, y in enumerate(a))}
    for tag, cols, own in (('R', C[:, w > 0], slice(0, 2)), ('L', C[:, w < 0], slice(2, 4))):
        part = np.einsum('js,jag->sag', cols, Y)
        f, _ = frame([inside(part, o) * (1 if tag == 'R' else -1) for o in AL])
        part = np.einsum('ts,tag->sag', f, part)
        other = slice(2, 4) if tag == 'R' else slice(0, 2)
        sh = []
        for block in (own, other):
            m = np.einsum('sag->gas', part[:, block])                         # 2x2 at each wave number: rows spin, columns new spin
            a0 = np.einsum('gaa->g', m) / 2
            av = [np.einsum('ab,gba->g', p, m) / 2 for p in PAULI]
            sh += [float((abs(a0) ** 2).sum()), float(sum((abs(v) ** 2).sum() for v in av))]
        out[tag] = sh; out['wave' + tag] = part
        out['g' + tag] = float(np.trace(inside(part, G5)).real / 2) * (1 if tag == 'R' else -1)
    return out


def run(S, M, k, U0):
    """levels and true purity on the run: four waves nearest nought at wave number k"""
    W = Wave(S.A, M, k)
    e, U, r = W.lowest(4, it=200, tol=1e-10, strict=4, start=U0)
    Y = U.reshape(4, 4, -1); HY = W.H(U).reshape(4, 4, -1)
    h = np.einsum('iag,jag->ij', Y.conj(), HY); w, C = np.linalg.eigh((h + h.conj().T) / 2)
    up = np.einsum('js,jag->sag', C[:, 2:], Y)                                # the two that run forward
    return w, np.linalg.eigvalsh(inside(up, G5)), U


if __name__ == '__main__':
    name = sys.argv[1]; S = Sponge(name, int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] != '-' else None)
    depths = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [0.25, 0.5, 1, 2, 3, 6, 12]
    print(f"mix {name}, grid {S.N}^3, wall {S.w:.3f} s wide")
    for m in depths:
        t = time.time(); z = S.balanced(m); r = split(S.V0); u = r['u']; g = (r['gR'] + r['gL']) / 2
        s, v, s1, v1 = np.mean([r['R'], r['L']], 0); acc = s - v / 3 + v1 / 3 - s1
        Y = S.V0.reshape(4, 4, -1); q = np.abs(np.linalg.eigvalsh(inside(Y, BQ)))
        d = 0.05                                                              # an offset a quarter turn out of phase: H^2 grows by its square
        ratio = 10 * np.log10((1 + g) / (1 - g))
        print(f"  {m:5.2f} depths: at rest {z:.0e}; u = {u:.6f} (round to {r['round']:.0e}); purity {g:.5f} (halves differ by {abs(r['gR']-r['gL']):.0e}); shares own {s:.5f} {v:.5f} other {s1:.5f} {v1:.5f}, account {acc-u:+.1e}, (2+g)/3 - u = {(2+g)/3-u:.5f};"
              f" front to back {ratio:.2f} dB, r = {(1-g)/(1+g):.5f}; (1-u)/m^2 = {(1-u)/m**2:.5f}; quarter-turn offset passes {q.min():.12f}..{q.max():.12f}, in phase {S.f0:.4f}", flush=True)
        M = m * S.sign(); line = '        on the run: '
        for tag, n in (('100', (1, 0, 0)), ('110', (1, 1, 0)), ('111', (1, 1, 1))):
            n = np.array(n, float) / np.linalg.norm(n); U0 = S.V0.copy()
            for ks in (0.1, 0.3):
                w, p, U0 = run(S, M, ks * n, U0)
                line += f"[{tag}] {ks}: d = {((w[2]+w[3])/2/(u*ks)-1)/ks**2:+.5f}, forward pair apart {(w[3]-w[2])/(u*ks)/ks**2:.5f}, purity {abs(p).mean()/g-1:+.1e}; "
        print(line + f"  [{time.time()-t:.0f} s]", flush=True)
