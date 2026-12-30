"""Kelvin's foam, lines free to settle (one pattern of signs, two voxels to a cell): the vacuum's energy per voxel for rows with half units,
with exclusion read from the lines (steps real) and without (steps i times a direction). Pairs half-turned, as strong as the steps.
Neutral ends (one kind); charged ones count twice.
"""
import itertools
import sys
import numpy as np

S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
IY = np.array([[0, 1], [-1, 0]], complex)
eight = np.array(list(itertools.product((-.5, .5), repeat=3)))
six = np.eye(3)
u8 = eight / np.linalg.norm(eight, axis=1)[:, None]
sg8 = np.array(list(itertools.product((1, -1), repeat=7)))
sg3 = np.array(list(itertools.product((1, -1), repeat=3)))
m = int(sys.argv[1]) if len(sys.argv) > 1 else 6
g = (np.arange(m) + .5) * 2 * np.pi / m
K = np.array(list(itertools.product(g, repeat=3)))


def blocks(X8, XA, XB, k, exclude):
    """step and pair tables, voxels A, B times two spin states.
    exclude: the sign on a wall is the same from both sides (X8, XA, XB as they are), steps real, pair f+_i (n_ij.sigma i sigma_y) f+_j, the same from both sides for things that exclude.
    otherwise: the sign turns round with the direction: from A to B X8, along +x, +y, +z XA and XB; steps i times it, pairs with it."""
    nk = len(k)
    step, pair = np.zeros((nk, 2, 2, 2, 2), complex), np.zeros((nk, 2, 2, 2, 2), complex)
    ph8 = np.exp(1j * k @ eight.T)                      # amplitude to come from the neighbor at +d
    ph6 = np.exp(1j * k @ six.T)
    Q8 = np.einsum("wa,aij->wij", u8, S @ IY)
    Q6 = np.einsum("wa,aij->wij", six, S @ IY)
    one = np.eye(2)
    # H = sum over walls, directed i -> j = i + d:  steps  s_ij c+_j c_i + h.c.;  pairs  X c+_i Q(d) c+_j + h.c.
    s = 1. if exclude else 1j
    def add(a, b, X, ph, Qd):
        # step: c+_b(k) c_a(k) e^{-ik d}
        step[:, b, :, a, :] += s * X * (ph.conj())[:, None, None] * one
        step[:, a, :, b, :] += np.conj(s) * X * ph[:, None, None] * one
        # pair: c+_{a,k} Q c+_{b,-k} e^{+-}: c+_i = sum e^{-ik i} c+_k ; c+_j = sum e^{-ik'(i+d)} c+_k', k' = -k -> e^{+ik d}
        eps = -1. if exclude else 1.
        pair[:, a, :, b, :] += X * ph[:, None, None] * Qd
        pair[:, b, :, a, :] += eps * X * ph.conj()[:, None, None] * Qd.T
    for w in range(8):
        add(0, 1, X8[w], ph8[:, w], Q8[w])
    for w in range(3):
        add(0, 0, XA[w], ph6[:, w], Q6[w])
        add(1, 1, XB[w], ph6[:, w], Q6[w])
    return step.reshape(nk, 4, 4), pair.reshape(nk, 4, 4)


def energy(E, X8, XA, XB, exclude, k=K):
    """H = E n - steps - pairs (one amplitude each); per voxel"""
    step, pair = blocks(X8, XA, XB, k, exclude)
    stepm, _ = blocks(X8, XA, XB, -k, exclude)
    h, hm = E * np.eye(4) - step, (E * np.eye(4) - stepm).transpose(0, 2, 1)
    D = -pair
    if exclude:
        M = np.block([[h, D], [D.conj().transpose(0, 2, 1), -hm]])
        e = np.linalg.eigvalsh(M)
        return (-np.abs(e).sum(1) / 4 + np.trace(h, axis1=1, axis2=2).real / 2).mean() / 2, np.abs(e).min()
    M = np.block([[h, D], [D.conj().transpose(0, 2, 1), hm]])
    low = np.linalg.eigvalsh(M).min()
    if low <= 1e-9:
        return np.nan, low
    # bosons: size of the levels of eta M
    L = np.linalg.cholesky(M)
    eta = np.diag([1.] * 4 + [-1.] * 4)
    e = np.linalg.eigvalsh(L.conj().transpose(0, 2, 1) @ eta @ L)
    return (np.abs(e).sum(1) / 4 - np.trace(h, axis1=1, axis2=2).real / 2).mean() / 2, low


if __name__ == "__main__":
    # checks: pair tables have the right symmetry
    st, pa = blocks(np.ones(8), np.ones(3), np.ones(3), K, True)
    stm, pam = blocks(np.ones(8), np.ones(3), np.ones(3), -K, True)
    assert np.abs(pa + pam.transpose(0, 2, 1)).max() < 1e-9 and np.abs(st - st.conj().transpose(0, 2, 1)).max() < 1e-9
    st, pa = blocks(np.ones(8), np.ones(3), np.ones(3), K, False)
    stm, pam = blocks(np.ones(8), np.ones(3), np.ones(3), -K, False)
    assert np.abs(pa - pam.transpose(0, 2, 1)).max() < 1e-9 and np.abs(st - st.conj().transpose(0, 2, 1)).max() < 1e-9
    rng = np.random.default_rng(0)
    pats = [(np.r_[1, a], b, c) for a in sg8 for b in sg3 for c in sg3]
    some = [pats[i] for i in rng.permutation(len(pats))[:600]]
    for E in (60., 30., 20., 16., 14.):
        F0, gap = energy(E, np.ones(8), np.ones(3), np.ones(3), True)
        F = [energy(E, *q, True)[0] for q in some[:200]]
        B = [energy(E, *q, False) for q in some]
        b = np.array([x[0] for x in B])
        i = int(np.nanargmin(b)) if np.isfinite(b).any() else -1
        print("price %4.0f second order %.5f | exclusion: all signs alike %.5f (least level %.3f), best of 200 others %.5f | no exclusion: best of 600 %.5f, patterns that hold %d, pattern %s | difference %.5f (x price^2 %.3f)" % (
            E, -14 * 2 / 2 / (2 * E) * 1., F0, gap, np.min(F), np.nanmin(b) if i >= 0 else np.nan, np.isfinite(b).sum(), [np.array(z).astype(int).tolist() for z in some[i]] if i >= 0 else None, (np.nanmin(b) - F0) if i >= 0 else np.nan, ((np.nanmin(b) - F0) * E * E) if i >= 0 else np.nan), flush=True)
