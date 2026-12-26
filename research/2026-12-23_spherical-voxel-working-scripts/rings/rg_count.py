"""Does re_rule.Ends.exclusion hold the electron alone, or the electron with its positron? All states of two voxels and of one seam, counted.

Usage: rg_count.py
Added after the fixed lines of question 259, when rg_ends.py was found to take the pair twice. Ends that exclude, steps plain, pairs
half-turned, two states of turning each: once with an electron and a positron, once with a kind that is its own opposite.
"""
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl

from rg_common import save

SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
SINGLE = np.array([[0, 1], [-1, 0]])


def takers(m):
    """One operator for each of m places, that takes an end away. They trade places with a minus."""
    out = []
    for k in range(m):
        a = sp.identity(1, format="csr")
        for j in range(m):
            a = sp.kron(a, sp.csr_matrix([[0, 1], [0, 0]]) if j == k else (sp.csr_matrix([[1, 0], [0, -1]]) if j < k else sp.identity(2)), "csr")
        out.append(a)
    return out


def counted(n, walls, price, kinds):
    """Lowest level over all states; kinds 2: electron and positron, 1: a kind that is its own opposite."""
    c = takers(2 * kinds * n)
    at = lambda v, s, q: (2 * v + s) * kinds + q
    H = price * sum(x.getH() @ x for x in c)
    for a, b, way, t in walls:
        T = np.tensordot(way, SIGMA, 1) @ SINGLE
        for q in range(kinds):
            for s in range(2):
                h = c[at(b, s, q)].getH() @ c[at(a, s, q)]
                H = H - t * (h + h.getH())
        for s, r in np.argwhere(np.abs(T) > 1e-14):
            for q in range(kinds):
                p = t * T[s, r] * c[at(a, s, q)].getH() @ c[at(b, r, kinds - 1 - q)].getH()
                H = H + p + p.getH()
    return float(spl.eigsh(H.tocsc(), k=1, which="SA")[0][0])


def summed(n, walls, price):
    """The sum of re_rule.Ends.exclusion for a single box."""
    step, pair = np.zeros((n, n)), np.zeros((n, n, 2, 2), complex)
    for a, b, way, t in walls:
        step[b, a] += t
        pair[b, a] += t * np.tensordot(way, SIGMA, 1)
    p = pair.transpose(0, 2, 1, 3).reshape(2 * n, 2 * n)
    q = price * np.eye(2 * n) - np.kron(step + step.T, np.eye(2)) + p - p.conj().T
    return float(2 * n * price - np.linalg.svd(q, compute_uv=False).sum())


if __name__ == "__main__":
    h = np.sqrt(3) / 2
    cases = [("two voxels", 2, [(0, 1, (0, 0, 1.), 1.)], 14.)]
    cases += [("one seam, last wall %+d" % s, 3, [(0, 1, (1., 0, 0), 1.), (1, 2, (-.5, h, 0), 1.), (2, 0, (-.5, -h, 0), s)], 5.) for s in (1, -1)]
    out = []
    for name, n, walls, price in cases:
        both, own, formula = counted(n, walls, price, 2), counted(n, walls, price, 1), summed(n, walls, price)
        out.append(dict(case=name, price=price, electron_and_positron=both, its_own_opposite=own, formula=formula))
        print("%-22s price %4.1f: electron and positron %.6f, its own opposite %.6f, the sum of re_rule %.6f" % (name, price, both, own, formula))
    save("count.json", out)
