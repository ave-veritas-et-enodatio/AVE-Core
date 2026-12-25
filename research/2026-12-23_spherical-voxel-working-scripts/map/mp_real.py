"""Added after Q1003 failed in its second clause: why light that runs along contacts misses at first order, and what a real answer of the voxel changes.
Light's field is a real quantity. A voxel that stores nothing then answers with real numbers. Section 9HA gave the left-over parts the answer i."""
import json
import numpy as np
from mp_lib import *

N6 = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], float)


def parts(n):
    z = len(n)
    P = [np.eye(3) - np.outer(v, v) for v in n]
    X = [np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]) for v in n]
    E = np.linalg.qr(np.vstack(P).astype(complex))[0]; H = np.linalg.qr(np.vstack(X).astype(complex))[0]
    T = np.zeros((3 * z, 3 * z), complex)
    for j in range(z):
        T[3 * j:3 * j + 3, 3 * j:3 * j + 3] = P[j]
    w, u = np.linalg.eigh(T)
    Q = u[:, w > .5]
    return Q.conj().T @ E @ E.conj().T @ Q, Q.conj().T @ H @ H.conj().T @ Q, Q


def step(n, S, Q, k):
    z = len(n); I3 = np.eye(3)
    ph = np.exp(-1j * (n @ k))
    if z == 4:
        Dm = np.kron(np.diag(ph), I3)
        a = Q.conj().T @ Dm.conj() @ Q @ S; b = Q.conj().T @ Dm @ Q @ S
        m = len(a); U = np.zeros((2 * m, 2 * m), complex); U[:m, m:] = a; U[m:, :m] = b
        return U
    M = np.zeros((3 * z, 3 * z), complex)
    for j in range(z):
        op = int(np.argmin(np.linalg.norm(n + n[j], axis=1)))
        M[3 * op:3 * op + 3, 3 * j:3 * j + 3] = ph[j] * I3
    return Q.conj().T @ M @ Q @ S


if __name__ == "__main__":
    out = {}
    dd = np.vstack([dirs(40, 812), [[1, 0, 0]], [[1, 1, 1] / np.sqrt(3)], [[1, 1, 0] / np.sqrt(2)]])
    for z, n in ((4, N4), (6, N6)):
        PE, PH, Q = parts(n)
        one = np.eye(len(PE)); rest = one - PE - PH
        for name, s in (('i', 1j), ('-i', -1j), ('+1', 1.0), ('-1', -1.0)):
            S = PE - PH + s * rest
            rows = {}
            for kd in (0.01, 0.02, 0.04, 0.08):
                fw, extra, split = [], 0, 0
                for u in dd:
                    l = -np.angle(np.linalg.eigvals(step(n, S, Q, kd * u))) / kd
                    l = l[abs(l) < 3]
                    run = l[abs(l) > 0.2]
                    fwd = np.sort(run[run > 0]); bwd = np.sort(-run[run < 0])
                    fw.append([fwd.min(), fwd.max(), bwd.min(), bwd.max()])
                    extra = max(extra, len(run))
                    split = max(split, fwd.max() - fwd.min())
                fw = np.array(fw)
                rows[kd] = dict(forward=[float(fw[:, 0].min()), float(fw[:, 1].max())], backward=[float(fw[:, 2].min()), float(fw[:, 3].max())],
                                running_waves=int(extra), split_of_the_forward_ones=float(split), standing=int(len(l) - len(run)))
            miss = [max(abs(rows[q]['forward'][0] - .5), abs(rows[q]['forward'][1] - .5)) for q in rows]
            out[f'{z} ports, left-over parts answer {name}'] = dict(left_over_parts=int(round(np.trace(rest).real)), at=rows, power_of_miss=slope(list(rows), miss) if min(miss) > 1e-9 else None)
    json.dump(out, open('out/real.json', 'w'), indent=1)
    for q, v in out.items():
        print(q, '| left over', v['left_over_parts'], '| power', v['power_of_miss'])
        for kd in (0.02, 0.08):
            print('    kd', kd, v['at'][kd])
