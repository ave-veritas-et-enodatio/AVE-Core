"""Q2074: small vacua worked out state by state. Is any tie stronger than the one of each place with its own image?

A state of both wires is a table W: rows are the states of wire 1, columns the images of the states of wire 2. What goes on inside a wire
is drawn by chance: prices, walking, cutting, pushes and pulls between ends. The wires are coupled by one to six shared parts, each of which
notices some mark O of wire 1 and the image of the same mark in wire 2 and gives -pull O x image(O). With "room" both wires' ends on some
places push each other whatever their sign. A tie is any turn Y of the 2n kinds of a wire (n places, plus ends and holes of minus ends); its
strength is that of all changes of wires and foursomes it holds, in the lowest state, over that of Y = 1.
Usage: lp_exact.py <places> <vacua> <seed> pull | room"""
import sys

import numpy as np
import scipy.sparse.linalg as spla

import lp_common as lp


def ladder(m):
    """Operators that take one thing away, for m kinds of which each excludes its like."""
    out = []
    for i in range(m):
        a = np.array([[1.]])
        for j in range(m):
            a = np.kron(a, np.diag([1., -1.]) if j < i else np.array([[0, 1.], [0, 0]]) if j == i else np.eye(2))
        out.append(a)
    return np.array(out)


def vacuum(n, rng, coupling, low):
    m = 2 * n
    mark = np.r_[np.ones(n), -np.ones(n)]
    h = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))
    h = (h + h.conj().T) / 2 * rng.uniform(.2, 2.)
    h[range(m), range(m)] = mark * rng.uniform(.5, 8., size=m)
    up = low.conj().transpose(0, 2, 1)
    pair = lambda t: np.einsum("ij,iab,jbc->ac", t, up, low, optimize=True)
    ends = np.array([up[i] @ low[i] if i < n else low[i] @ up[i] for i in range(m)])        # how many ends, of plus and of minus kind
    H = pair(h)
    push = np.triu(rng.uniform(-3., 6., size=(m, m)), 1)
    H = H + np.einsum("ij,iab,jbc->ac", push, ends, ends, optimize=True)
    parts, size = [], []
    for _ in range(rng.integers(1, 7)):
        if coupling == "room":
            some = rng.random(n) < .7
            some[rng.integers(n)] = True
            O = ends[np.r_[some, some]].sum(0)
        else:
            kind = rng.integers(4)
            if kind == 0:                                               # how many ends, of any sign
                O = np.tensordot(np.tile(rng.random(n), 2), ends, 1)
            elif kind == 1:                                             # their charge
                O = np.tensordot(np.tile(rng.random(n), 2) * mark, ends, 1)
            else:                                                       # steps, cuts, or anything
                t = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))
                O = pair((t + t.conj().T) / 2 / np.sqrt(m))
        parts.append(O)
        size.append(10 ** rng.uniform(-2, 2) * (1 if coupling == "room" else -1))
    return H, np.array(parts), np.array(size)


def lowest(H, parts, size):
    D = len(H)

    def act(w):
        W = w.reshape(D, D)
        out = H @ W + W @ H
        for O, s in zip(parts, size):
            out = out + s * (O @ W @ O)
        return out.ravel()

    if D <= 16:
        full = np.kron(H, np.eye(D)) + np.kron(np.eye(D), H.T) + sum(s * np.kron(O, O.T) for O, s in zip(parts, size))
        e, v = np.linalg.eigh(full)
        return v[:, 0].reshape(D, D), e[1] - e[0]
    op = spla.LinearOperator((D * D,) * 2, matvec=act, dtype=complex)
    e, v = spla.eigsh(op, k=2, which="SA", tol=1e-10, v0=np.eye(D).ravel() + 1e-3 * np.random.default_rng(1).normal(size=D * D), ncv=40, maxiter=4000)
    i = np.argsort(e)
    return v[:, i[0]].reshape(D, D), e[i[1]] - e[i[0]]


def strongest(W, low, rng, starts=6):
    """The strength of the best tie found, uphill from some starts, over that of each place with its own image."""
    m = len(low)
    up = low.conj().transpose(0, 2, 1)
    A = np.einsum("iab,bc,jcd->ijad", up, W, low, optimize=True).reshape(m * m, -1)
    B = np.einsum("iab,bc,jcd->ijad", low, W, up, optimize=True).reshape(m * m, -1)
    C = A.conj() @ A.T + (B.conj() @ B.T).conj()
    worth = lambda Y: np.vdot(Y.ravel(), C @ Y.ravel()).real
    base, best = worth(np.eye(m)), 0.
    for s in range(starts):
        Y = np.linalg.qr(rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m)))[0]
        if s == 0:
            Y = np.diag(np.r_[np.ones(m // 2), -np.ones(m // 2)]).astype(complex)              # the plain foursome that the film keeps
        for _ in range(200):
            u, _, w = np.linalg.svd((C @ Y.ravel()).reshape(m, m))
            new = u @ w
            if np.abs(new - Y).max() < 1e-10:
                break
            Y = new
        best = max(best, worth(Y))
    return best / base


if __name__ == "__main__":
    n, count, seed, coupling = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    low = ladder(2 * n)
    rng = np.random.default_rng(seed)
    most, negative, over, gaps = [], [], 0, []
    for _ in range(count):
        W, gap = lowest(*vacuum(n, rng, coupling, low))
        t = np.trace(W)
        W = W * (abs(t) / t if abs(t) > 1e-12 else 1.)
        most.append(strongest(W, low, rng))
        W2 = (W + W.conj().T) / 2
        negative.append(np.abs(W - W2).max() + max(0., -np.linalg.eigvalsh(W2)[0]))
        gaps.append(gap)
    most = np.array(most)
    out = {"vacua": count, "best other tie over the image tie, largest": most.max(), "middle": float(np.median(most)),
           "vacua where another tie is stronger by more than 1e-6": int((most > 1 + 1e-6).sum()),
           "negative weight in the lowest state, worst": max(negative), "least gap over the lowest state": min(gaps)}
    lp.save("exact_%s.json" % "_".join(sys.argv[1:]), out)
    print(sys.argv[1:], out)
