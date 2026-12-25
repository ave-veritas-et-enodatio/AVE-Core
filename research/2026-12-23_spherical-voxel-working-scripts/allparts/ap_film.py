"""After the lines: the same noise in smooth time (a film). There every chance is above nought, there are two
copies, and the electron sits on voxels and seams, its opposite on contacts and corners. What does light's
noise do to the levels at rest and to the top speeds?

Light in two choices of what its phase leaves free (all waves alike, or only the sideways ones plus the
field of the charge at once): what can be measured must not depend on it.

Usage: ap_film.py cubic N [N ..] | layer N [N ..]
"""
import itertools
import os
import sys
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

import ap_nets as nets
from ap_noise import E2, Hops, box, hop_of

H = 2e-4


def net_of(name):
    return nets.cubic(3) if name == "cubic" else nets.layer_of_twentyfour()


def corners(net):
    """For each part: its corners as steps from its home."""
    out = []
    for p in range(net.n + 1):
        for s, _ in net.cells[p]:
            out.append(np.array([tuple(c) for c in s], float))
    return out


def half_step(i, forms):
    """Everything moved half a step along i, on waves without end."""
    A = np.zeros((8, 8))
    for x, I in enumerate(forms):
        A[x, forms.index(tuple(sorted(set(I) ^ {i})))] = (-1) ** sum(j > i for j in I)
    return A


def dress(H0, P, Q):
    if Q.shape[1] == 0:
        return P.astype(complex), P.astype(complex)
    X = np.linalg.inv(Q.T @ H0 @ Q)
    return P - Q @ (X @ (Q.T @ H0 @ P)), P - (P.T @ H0 @ Q @ X @ Q.T).T


def share(job):
    name, N, gauge, part, of = job
    net = net_of(name)
    hop = hop_of(net).with_factor(1j)
    st = net.start
    beta = (-1.0) ** net.degree
    P = net.even_waves()
    Q = np.linalg.svd(P, full_matrices=True)[0][:, P.shape[1]:]
    C = corners(net)
    q = box(N, 3)[part::of]
    b = net.basis
    # each case: wave in room, weight, and s = i times the frequency
    cases = {"0": (0, 0, 0), "s+": (0, 0, H), "s-": (0, 0, -H), "m+": (0, H, 0), "m-": (0, -H, 0), "k+": (H, 0, 0), "k-": (-H, 0, 0)}
    out = {c: 0 for c in cases}
    trem = 0
    w1 = np.sqrt(np.asarray(net.stores[1]))
    w0 = np.sqrt(np.asarray(net.stores[0]))
    fun = {}
    for c, (k, m, s) in cases.items():
        K = b @ np.array([k, 0, 0])
        H0 = hop.bare(K)[0]
        R, L = dress(H0, P, Q)
        fun[c] = K, R, L, hop.left(K, L), hop.right(K, R)
    for x in np.array_split(q, max(1, len(q) // 64)):
        K3 = net.bloch(x)
        up, down = K3[:, st[2]:st[3], st[1]:st[2]], K3[:, st[1]:st[2], st[0]:st[1]]
        ct = lambda a: np.conj(np.swapaxes(a, 1, 2))
        D1 = ct(up) @ up + down @ ct(down)
        D0 = (ct(down) @ down)[:, 0, 0].real
        w2, e = np.linalg.eigh(D1)
        om = np.sqrt(w2)
        if gauge == "sideways":
            # drop the one lengthwise wave
            g = down[:, :, 0] / np.linalg.norm(down[:, :, 0], axis=1)[:, None]
            T = np.eye(D1.shape[1]) - g[:, :, None] * g[:, None, :].conj()
            w2, e = np.linalg.eigh(T @ D1 @ T + 1e6 * g[:, :, None] * g[:, None, :].conj())
            om = np.sqrt(w2)
            e = e * (w2 < 1e5)[:, None, :]
        pol = e / w1[None, :, None]                                           # the ties' phases in each wave of light
        Dt = np.einsum("qaj,qj,qbj->qab", pol, 1 / (2 * om), pol.conj())
        trem = trem + hop.trembling(x, Dt)
        rho = np.array([np.exp(-1j * (x @ c.T)).mean(1) for c in C]).T / w0[0]   # a part feels the mean of its corners (wave -q)
        for c, (k, m, s) in cases.items():
            K, R, L, left, right = fun[c]
            h = hop.bare(K - x) + m * np.diag(beta)
            eps, v = np.linalg.eigh(h)
            U, F = left(x), right(-x)
            # the wave of light j: phases pol[:, a, j]; out with it, back in with its mirror
            Fj = np.einsum("qaj,qacx->qjcx", pol.conj(), F, optimize=True)
            Uj = np.einsum("qbj,qbcy->qjcy", pol, U, optimize=True)
            Fn = np.einsum("qcn,qjcx->qjnx", v.conj(), Fj, optimize=True)
            Un = np.einsum("qcn,qjcy->qjny", v, Uj, optimize=True)
            den = 1 / (2 * om)[:, :, None] / (s + eps[:, None, :] + np.sign(eps)[:, None, :] * om[:, :, None])
            out[c] = out[c] + np.einsum("qjny,qjn,qjnx->yx", Un, den, Fn, optimize=True)
            # the charge's own field, from the voxels
            f = np.einsum("qcn,qc,cx->qnx", v.conj(), rho, R, optimize=True)
            u = np.einsum("qcn,qc,cy->qny", v, rho.conj(), L, optimize=True)
            if gauge == "sideways":
                d0 = 0.5 * np.sign(eps) / D0[:, None]
            else:
                o0 = np.sqrt(D0)[:, None]
                d0 = 1 / (2 * o0) / (s + eps + np.sign(eps) * o0)
            out[c] = out[c] + np.einsum("qny,qn,qnx->yx", u, d0, f, optimize=True)
    out["t"] = trem
    return out


def work(pool, name, N, gauge):
    res = pool.map(share, [(name, N, gauge, i, 16) for i in range(16)], chunksize=1)
    tot = {k: sum(r[k] for r in res) / N**3 for k in res[0]}
    net = net_of(name)
    hop = hop_of(net).with_factor(1j)
    P = net.even_waves()
    Q = np.linalg.svd(P, full_matrices=True)[0][:, P.shape[1]:]
    trem = hop.with_factor(-0.5 * tot["t"])
    for c, k in (("0", 0), ("k+", H), ("k-", -H)):
        K = net.basis @ np.array([k, 0, 0])
        R, L = dress(hop.bare(K)[0], P, Q)
        tot[c] = tot[c] + L.T @ trem.bare(K)[0] @ R
    # a push of the frequency or the weight also reaches the long waves through the heavy ones they drag along: none at a wave of nought
    S, C, V = ((tot[a + "+"] - tot[a + "-"]) / (2 * H) for a in "smk")
    forms = [I for p in range(4) for I in itertools.combinations(range(3), p)]
    deg = np.array([len(I) for I in forms])
    bet = (-1.0) ** deg
    e = np.array([H, 0, 0])
    slope = P.T @ ((hop.bare(net.basis @ e) - hop.bare(-net.basis @ e))[0] / (2 * H)) @ P
    # |E| / m - 1 for each kind: a level E = beta m (1 + shift)
    shift = np.array([(bet[i] * C[i, i] - S[i, i]).real for i in range(8)])
    off = max(np.abs(S - np.diag(np.diag(S))).max(), np.abs(C - np.diag(np.diag(C))).max())
    v = V - 0.5 * (S @ slope + slope @ S)
    lev, u = np.linalg.eigh(slope)
    w = u[:, lev > 0.5]
    top = np.linalg.eigvalsh(w.conj().T @ v @ w)
    say = lambda x: ", ".join(f"{a * E2:+.6f}" for a in x)
    kinds = ["voxels", "contacts", "seams", "corners"]
    print(f"{name}, box of {N}, light {gauge}: weight given to a weightless one {np.abs(tot['0']).max() * E2:.0e}; "
          + "; ".join(f"{kinds[p]} {say(shift[deg == p])}" for p in range(4)) + f"  (joined across by {off * E2:.0e})")
    print(f"   top speeds against light's, less one: {say(top)}", flush=True)
    if gauge == "sideways":
        kev = lambda x: f"{x * E2 * 510998.95:.0f} eV"
        by = [shift[deg == p].mean() for p in range(4)]
        line = f"   the electron's two kinds at rest (voxels, seams) are apart by {kev(by[0] - by[2])}, its opposite's (contacts, corners) by {kev(by[1] - by[3])}"
        if name == "cubic":
            # lift the second copy by its tie of two half steps, along x and y: what is left of the first one's levels at rest
            one, two = half_step(0, forms), half_step(1, forms)
            first = 0.5 * (np.eye(8) + 1j * one @ two)
            even = deg % 2 == 0
            w, u = np.linalg.eigh(first[np.ix_(even, even)])
            u = u[:, w > 0.5]
            left = np.linalg.eigvalsh(u.conj().T @ np.diag(shift[even]) @ u)
            line += f"; once the second electron is lifted, the first one's two levels, spin along the tie's axis and against it, are apart by {kev(np.ptp(left))}"
        print(line, flush=True)
    return shift, top


if __name__ == "__main__":
    name = sys.argv[1]
    with Pool(4) as pool:
        for N in [int(x) for x in sys.argv[2:]]:
            for gauge in ("all waves alike", "sideways"):
                work(pool, name, N, gauge)
