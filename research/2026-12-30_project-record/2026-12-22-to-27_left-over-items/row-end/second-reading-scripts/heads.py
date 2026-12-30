"""The one other way out: no exclusion, but every wall has a head and a tail (a step along the head counts plus, against it minus, when it puts a line).
That sign undoes the rows' own: steps are real again, and a pair is made along the head. Kelvin's foam, lines settled, best pattern of heads.
Neutral ends, one amplitude each for steps and pairs, against exclusion with walls whose two sides are alike."""
import itertools
import numpy as np
from kelvin_vacuum import S, IY, u8, six, eight, energy, sg8, sg3

def blocks(H8, HA, HB, Y8, YA, YB, k):
    """H: heads (+ along d), Y: the line's own sign. Steps Y real; pairs Y c+_i Q(H d) c+_j"""
    nk = len(k)
    st, pa = np.zeros((nk, 2, 2, 2, 2), complex), np.zeros((nk, 2, 2, 2, 2), complex)
    one = np.eye(2)
    def add(a, b, h, y, d, n):
        ph = np.exp(1j * k @ d)[:, None, None]
        Qd = np.tensordot(n, S, 1) @ IY
        st[:, b, :, a, :] += y * ph.conj() * one
        st[:, a, :, b, :] += y * ph * one
        pa[:, a, :, b, :] += h * y * ph * Qd
        pa[:, b, :, a, :] += h * y * ph.conj() * Qd.T
    for w in range(8):
        add(0, 1, H8[w], Y8[w], eight[w], u8[w])
    for w in range(3):
        add(0, 0, HA[w], YA[w], six[w], six[w])
        add(1, 1, HB[w], YB[w], six[w], six[w])
    return st.reshape(nk, 4, 4), pa.reshape(nk, 4, 4)

def bosons(E, q, k):
    st, pa = blocks(*q, k)
    sm, _ = blocks(*q, -k)
    h, hm = E * np.eye(4) - st, (E * np.eye(4) - sm).transpose(0, 2, 1)
    M = np.block([[h, -pa], [-pa.conj().transpose(0, 2, 1), hm]])
    lo = np.linalg.eigvalsh(M).min()
    if lo <= 1e-9:
        return np.nan
    L = np.linalg.cholesky(M)
    eta = np.diag([1.] * 4 + [-1.] * 4)
    e = np.linalg.eigvalsh(L.conj().transpose(0, 2, 1) @ eta @ L)
    return (np.abs(e).sum(1) / 4 - np.trace(h, axis1=1, axis2=2).real / 2).mean() / 2

m = 6
g = (np.arange(m) + .5) * 2 * np.pi / m
K = np.array(list(itertools.product(g, repeat=3)))
coarse = K[np.random.default_rng(3).permutation(len(K))[:40]]
rng = np.random.default_rng(0)
plain8, plain3 = np.ones(8), np.ones(3)
allp = [(np.r_[1, a], b, c) for a in sg8 for b in sg3 for c in sg3]
some = [allp[i] for i in rng.permutation(len(allp))[:700]]
for E in (60., 30., 20., 18., 17., 16., 14.):
    F = energy(E, plain8, plain3, plain3, True)[0]
    e = np.array([bosons(E, (*h, plain8, plain3, plain3), K) for h in some])
    ok = np.isfinite(e)
    i = int(np.nanargmin(e)) if ok.any() else -1
    # let the lines' own signs settle too, from the best heads
    extra = []
    if i >= 0:
        for j in rng.permutation(len(allp))[:150]:
            extra.append(bosons(E, (*some[i], *allp[j]), K))
    print("price %4.0f | exclusion, walls alike %.5f | no exclusion, walls with heads: patterns that hold %d of %d, best %.5f, worst %.5f (x price^2 against exclusion %+.2f); other line signs at best %.5f" % (
        E, F, ok.sum(), len(e), np.nanmin(e) if i >= 0 else np.nan, np.nanmax(e) if i >= 0 else np.nan, (np.nanmin(e) - F) * E * E if i >= 0 else np.nan, np.nanmin(extra) if extra else np.nan), flush=True)
