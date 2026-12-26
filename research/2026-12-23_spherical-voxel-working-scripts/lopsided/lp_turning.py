"""Q2077, first half: from what strength on does a voxel that turns along with the leans of its ends bring a filling, and is it lopsided?

A voxel that turns along makes two ends on it win if their leans are opposite where they sit on opposite sides, and lose where they sit
together: the strength times the cosine of the angle between the two places as seen from the voxel's middle. That is a push on the spot and
a pull across. The first filling is looked for among all ties, whatever they do in the film or under turns.
Usage: lp_turning.py kelvin | <seed of a foam without order with 16 voxels>, then prices"""
import sys
import time

import numpy as np
import scipy.sparse.linalg as spla

import lp_common as lp


def least(net, price, K, seed=0, many=6):
    """The least strengths, in order, and the first filling."""
    lev = net.levels(price)
    shape = net.free.shape
    size = int(np.prod(shape))
    rng = np.random.default_rng(seed)
    if net.nk > 1:                                                            # the part acts inside a voxel only: one table for all waves
        small = shape[1:]

        def act(y):
            P = net.answer(lev, np.broadcast_to(y.reshape(small), shape)).mean(0)
            return -(net.sign[:, None] * K[0].real[np.ix_(two, two)] * net.sign * P).ravel()
        two = np.r_[np.arange(net.n), np.arange(net.n)]
        size = small[0] ** 2
        shape = small
    else:
        def act(y):
            return -net.spread(K, net.answer(lev, y.reshape(shape))).ravel()
    v0 = act(rng.normal(size=size) + 1j * rng.normal(size=size))
    op = spla.LinearOperator((size, size), matvec=act, dtype=complex)
    many, tol = (many, 1e-6) if net.nk > 1 else (1, 1e-3)                     # large tables: only the first one, to 1 part in 1,000
    w, v = spla.eigs(op, k=many, which="LR", v0=v0, tol=tol, ncv=30, maxiter=200)
    order = np.argsort(-w.real)
    return 1 / w[order].real, v[:, order[0]].reshape(shape)


def main():
    which = sys.argv[1]
    net = lp.Net(which)
    K = net.shared("turning")
    out = {"places": net.n, "voxels": net.voxels, "waves": net.nk}
    t0 = time.time()
    for price in map(float, sys.argv[2:]):
        g, Y = least(net, price, K)
        Y = Y if Y.ndim == 3 else Y[None]
        size = np.linalg.norm(Y) ** 2
        same = net.voxel[:, None] == net.voxel[None, :]
        cos = np.where(same, net.x @ net.x.T, 1.)
        two = np.r_[np.arange(net.n), np.arange(net.n)]
        weight = (np.abs(Y) ** 2).sum(0)
        film = -net.trade(Y.transpose(0, 2, 1))                               # one table for all waves, or one wave: minus the wave is the same
        row = {"least strength": g[0], "the next ones": g[1:].tolist(), "share of the weight on one place": weight[np.eye(net.n, dtype=bool)[np.ix_(two, two)]].sum() / size,
               "share more than a quarter turn apart": weight[cos[np.ix_(two, two)] < -1e-9].sum() / size,
               "share that the film keeps": float(np.linalg.norm(Y + film) ** 2 / 4 / size)}
        if which == "kelvin":
            import lp_far
            kinds = lp_far.Kinds(net)
            row["share that points nowhere"] = float(np.linalg.norm(kinds.nowhere(Y[0])) ** 2 / size)
            one = net.levels(price)
            for kind in ("right", "right late", "image", "like"):
                p = kinds.keep(kind)
                rng = np.random.default_rng(1)
                y = p(rng.normal(size=Y[0].shape) + 1j * rng.normal(size=Y[0].shape))
                for _ in range(400):                                          # the largest answer in size, made positive by a shift
                    y /= np.linalg.norm(y)
                    a = -p(net.sign[:, None] * K[0].real[np.ix_(two, two)] * net.sign * net.answer(one, np.broadcast_to(y, net.free.shape)).mean(0))
                    last, y = np.vdot(y, a).real, a + .2 * y
                row["least strength, " + kind] = 1 / last if last > 0 else None
        out["price %.1f" % price] = row
        print(which, price, {q: (np.round(v, 4) if v is not None and not isinstance(v, list) else v) for q, v in row.items()}, "%.0f s" % (time.time() - t0), flush=True)
    lp.save("turning_%s.json" % "_".join(sys.argv[1:]), out)


if __name__ == "__main__":
    main()
