"""Q2076: can limited room bring a filling? A push between the ends of the two wires inside one voxel, whatever their sign.

Two ends that push each other hard go round each other. All their repeated meetings are summed up (the ladder sum), for two plus ends and for
two minus ends each by itself. What is left acts like a finite push. Foursomes lose by a push, so only changes of wires are asked for here;
that can only make the answer larger. A filling comes where the answer reaches one.
Usage: lp_room.py kelvin | <seed of a foam without order with 16 voxels>, then prices; "bare" at the end counts no knocks, at a push of 1.
"kinds" at the end (Kelvin's foam only, added after the tests): which kinds of filling answer most strongly, and the right sign among them."""
import sys
import time

import numpy as np
import scipy.sparse.linalg as spla

import lp_common as lp

LIMIT = 1e6                                                          # a push without limit


def meetings(net, lev, points=28):
    """For each voxel: two plus ends (and two minus ends), one in each wire, anywhere in it: how much they win by being there together."""
    e, v = lev
    n = net.n
    x, w = np.polynomial.legendre.leggauss(points)
    lo, hi = np.log(.01), np.log(1000.)
    om = np.exp(lo + (hi - lo) * (x + 1) / 2)
    dw = w * (hi - lo) / 2 * om / (2 * np.pi)
    out = []
    for u in range(net.voxels):
        at = np.nonzero(net.voxel == u)[0]
        both = []
        for off in (0, n):
            part = v[:, off + at]                                    # waves x places x levels
            m = len(at)
            P = np.zeros((m * m, m * m), complex)
            for q, d in zip(om, dw):
                G = np.einsum("kin,kn,kjn->ij", part, 1 / (1j * q - e), part.conj(), optimize=True) / net.nk
                P += d * (np.kron(G, G.conj()) + np.kron(G.conj().T, G.T))
            both.append(P)
        out.append((at, both))
    return out


def search(net, price, push=LIMIT, knocks=True, many=2, tol=1e-5):
    """The strongest answers and their fillings."""
    lev = net.levels(price)
    n, nk = net.n, net.nk
    size = []
    T = []
    for at, both in meetings(net, lev) if knocks else [(np.nonzero(net.voxel == u)[0], None) for u in range(net.voxels)]:
        m = len(at)
        t = []
        for off in (0, 1):
            if knocks:
                full = np.linalg.inv(np.eye(m * m) / push + both[off])
                t.append(full.reshape(m, m, m, m).transpose(0, 3, 2, 1).reshape(m * m, m * m))
            else:
                t.append(None)
        T.append((at, t))
        size += [m * m, m * m]
    cut = np.cumsum([0] + size)

    def tie(y):
        Y = np.zeros((2 * n, 2 * n), complex)
        for i, (at, _) in enumerate(T):
            m = len(at)
            Y[np.ix_(at, n + at)] = y[cut[2 * i]:cut[2 * i + 1]].reshape(m, m)                    # plus ends change wires
            Y[np.ix_(n + at, at)] = y[cut[2 * i + 1]:cut[2 * i + 2]].reshape(m, m)                # minus ends change wires
        return Y

    def act(y):
        P = net.answer(lev, np.broadcast_to(tie(y), (nk, 2 * n, 2 * n))).mean(0)
        out = []
        for at, t in T:
            for off, p in ((0, P[np.ix_(at, n + at)]), (1, P[np.ix_(n + at, at)])):
                out.append(t[off] @ p.ravel() if knocks else push * p.ravel())
        return np.concatenate(out)

    rng = np.random.default_rng(2)
    op = spla.LinearOperator((cut[-1],) * 2, matvec=act, dtype=complex)
    w, v = spla.eigs(op, k=many, which="LR", tol=tol, v0=rng.normal(size=cut[-1]) + 0j, ncv=max(16, 5 * many // 2), maxiter=200)
    order = np.argsort(-w.real)
    return w[order].real, [tie(v[:, i]) for i in order]


def by_kind(net, price):
    """The first answers one after the other: how strong, how many alike, what they look like."""
    import lp_far
    kinds = lp_far.Kinds(net)
    w, Y = search(net, price, many=24, tol=1e-7)
    out, i = [], 0
    while i < len(w):
        j = i
        while j + 1 < len(w) and w[i] - w[j + 1] < 1e-4:
            j += 1
        s = kinds.shares(Y[i])
        flip = np.linalg.norm(Y[i] + kinds.flip(Y[i])) ** 2 / 4 / np.linalg.norm(Y[i]) ** 2
        right = s["points nowhere"] > .999 and s["kept by the film"] > .999 and flip > .999
        out.append({"answer": w[i], "alike": j - i + 1, **{q: float(np.round(x, 4)) for q, x in s.items()}, "right sign": bool(right)})
        i = j + 1
    return out[:-1]                                                                               # the last set may be cut short


if __name__ == "__main__":
    which = sys.argv[1]
    mode = sys.argv[-1] if sys.argv[-1] in ("bare", "kinds") else ""
    net = lp.Net(which)
    out = {}
    t0 = time.time()
    for price in map(float, sys.argv[2:-1] if mode else sys.argv[2:]):
        if mode == "bare":
            out["price %.2f, least push without knocks" % price] = 1 / search(net, price, 1., False)[0][0]
        elif mode == "kinds":
            rows = out["price %.2f" % price] = by_kind(net, price)
            for r in rows[:1] + [r for r in rows if r["right sign"]]:
                print(price, r)
        else:
            out["price %.2f, answer to a push without limit" % price] = search(net, price)[0][0]
        if mode != "kinds":
            print(which, list(out.items())[-1], "%.0f s" % (time.time() - t0), flush=True)
    lp.save("room_%s.json" % "_".join(sys.argv[1:]), out)
