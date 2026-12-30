"""The cure in B taken at its word: exclusion on the charges, the arrow turned round with the charge. Kelvin's foam, lines settle on one pattern.
Electron's step i times a direction, the positron's minus that (so its place in the table is again the electron's), pairs half-turned.
Against: the same arrow for both and exclusion read from the lines (all steps real)."""
import itertools
import sys
import numpy as np
from scipy.optimize import minimize
from kelvin_vacuum import S, u8, six, eight, sg8, sg3

def tables(X8, XA, XB, k, real):
    nk = len(k)
    st, pa = np.zeros((nk, 2, 2, 2, 2), complex), np.zeros((nk, 2, 2, 2, 2), complex)
    one = np.eye(2)
    def add(a, b, X, d, n):
        ph = np.exp(1j * k @ d)[:, None, None]
        sn = np.tensordot(n, S, 1)
        s = 1. if real else 1j
        st[:, b, :, a, :] += s * X * ph.conj() * one
        st[:, a, :, b, :] += np.conj(s) * X * ph * one
        # electron on b, missing positron on a: n from a to b
        pa[:, b, :, a, :] += X * ph.conj() * sn
        pa[:, a, :, b, :] += (-1. if real else 1.) * X * ph * sn
    for w in range(8):
        add(0, 1, X8[w], eight[w], u8[w])
    for w in range(3):
        add(0, 0, XA[w], six[w], six[w])
        add(1, 1, XB[w], six[w], six[w])
    return st.reshape(nk, 4, 4), pa.reshape(nk, 4, 4)

def levels(E, q, k, real):
    st, pa = tables(*q, k, real)
    h = E * np.eye(4) - st
    M = np.block([[h, pa], [pa.conj().transpose(0, 2, 1), -h]])
    return np.linalg.eigvalsh(M), np.trace(h, axis1=1, axis2=2).real

if __name__ == "__main__":
    m = 6
    g = (np.arange(m) + .5) * 2 * np.pi / m
    K = np.array(list(itertools.product(g, repeat=3)))
    rng = np.random.default_rng(0)
    pats = [(np.r_[1, a], b, c) for a in sg8 for b in sg3 for c in sg3]
    some = [pats[i] for i in rng.permutation(len(pats))[:1200]]
    plain = (np.ones(8), np.ones(3), np.ones(3))
    def vac(E, q, real):
        e, tr = levels(E, q, K, real)
        return (-np.abs(e).sum(1) / 2 + tr).mean() / 2, np.abs(e).min()
    for E in (30., 20., 16., 14., 12., 10., 8.):
        F = vac(E, plain, True)
        B = [vac(E, q, False) for q in some]
        i = int(np.argmin([b[0] for b in B]))
        # least level of that pattern over all waves
        kk = rng.uniform(0, 4 * np.pi, (4000, 3))
        e, _ = levels(E, some[i], kk, False)
        lv = np.sort(np.abs(e), 1)
        j = int(np.argmin(lv[:, 0]))
        r = minimize(lambda k: np.sort(np.abs(levels(E, some[i], k[None], False)[0][0]))[0], kk[j], method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-9))
        e0 = np.sort(np.abs(levels(E, plain, np.zeros((1, 3)), True)[0][0]))
        print("price %4.0f | same arrow, exclusion from the lines: vacuum %.4f, lowest levels at rest %s | turned arrow: best vacuum of %d patterns %.4f, its least level at any wave %.4f, there %s" % (
            E, F[0], np.round(e0[:5], 3), len(some), B[i][0], r.fun, np.round(np.sort(np.abs(levels(E, some[i], r.x[None], False)[0][0]))[:5], 3)), flush=True)
