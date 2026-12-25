"""Q1616, Q1617, Q1619: the whole wave on a cubic net, round a closed layer with the ends of N lines inside.
The wave has four parts. A sign (the hand) turns every rate into its opposite, so the matrix falls into two blocks: H = [[0, W], [W^+, 0]].
A rate is a singular value of W, and a wave near nought is a pair: one vector of one hand and one of the other, joined by that value.
Usage: python3 sh_net.py shells FIRST LAST   (shells drawn at random, bumpy and uneven)
       python3 sh_net.py round LINES         (one round shell: hands, and a quarter turn for the spin)
       python3 sh_net.py slice SEED          (the two waves near nought of a random shell with one line, on a cut through the middle, for the picture)
       python3 sh_net.py open RADIUS         (one round shell with a round opening on the axis, one line, evenly spread)"""
import sys

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import LinearOperator, eigsh

from sh_lib import save

SPIN = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1.0 + 0j, -1])]
ONE = np.eye(2)
TOP = 56.0                              # no rate squared lies above (6 + 1.3)^2 = 53.3


def places(n):
    x = np.arange(n) - (n - 1) / 2
    return np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3)


def solid_angle(n1, n2):
    """Of the triangle north pole, n1, n2, with its sign. Half of it, for each line, is the turn on the way from n1 to n2."""
    num = n1[:, 0] * n2[:, 1] - n1[:, 1] * n2[:, 0]
    return 2 * np.arctan2(num, 1 + n1[:, 2] + n2[:, 2] + (n1 * n2).sum(1))


def wave(n, bias, lines, extra=None):
    """W on a net of n steps a side: bias + 3 on the spot, and a step to a neighbor for each direction, with the lines' turns on the contacts."""
    x = places(n)
    unit = x / np.linalg.norm(x, axis=1)[:, None]
    index = np.arange(n ** 3).reshape(n, n, n)
    W = sp.kron(sp.diags(bias + 3.0), ONE, format="csr").astype(complex)
    for i in range(3):
        here = np.take(index, range(n - 1), axis=i).ravel()
        there = np.take(index, range(1, n), axis=i).ravel()
        turn = 0.5 * lines * solid_angle(unit[here], unit[there])
        if extra is not None:
            turn = turn + extra(0.5 * (x[here] + x[there]))[:, i]
        hop = sp.csr_matrix((np.exp(1j * turn), (there, here)), (n ** 3, n ** 3))
        W = W - sp.kron(hop, (ONE + SPIN[i]) / 2, format="csr") - sp.kron(hop.conj().T, (ONE - SPIN[i]) / 2, format="csr")
    return W.tocsr()


def lowest(A, B, many, seed=0, degree=50, low=0.03):
    """Lowest eigenvalues of A B (= W^+ W or W W^+), with a polynomial that lifts everything under `low`."""
    mid, half = (TOP + low) / 2, (TOP - low) / 2

    def lift(v):
        before, now = v, (A @ (B @ v) - mid * v) / half
        for _ in range(degree - 1):
            before, now = now, 2 * (A @ (B @ now) - mid * now) / half - before
        return now

    size = A.shape[0]
    v0 = np.random.default_rng(seed).normal(size=size) + 0j
    _, V = eigsh(LinearOperator((size, size), matvec=lift, dtype=complex), k=many, which="LA", ncv=max(20, 3 * many), tol=1e-6, v0=v0)      # rates near nought come out better than that, see both()
    V, _ = np.linalg.qr(V)
    e, u = np.linalg.eigh(V.conj().T @ (A @ (B @ V)))
    return np.sqrt(np.abs(e)), V @ u


def share(V, n, middle):
    weight = (np.abs(V) ** 2).reshape(n ** 3, 2, -1).sum(1)
    return weight[np.linalg.norm(places(n), axis=1) < middle].sum(0)


def both(W, lines, n, middle, more=2, seed=0):
    """Rates near nought and the next one, and where the waves of either hand sit."""
    N, back = abs(lines), W.conj().T.tocsr()
    rate, V = lowest(back, W, N + more, seed)
    row = {"near nought": rate[:N].round(6).tolist(), "next": float(rate[N].round(5))}
    if N:
        _, U = lowest(W, back, N + more, seed + 7)
        # sandwiched between waves of either hand, a small error of each only counts multiplied by the other
        near = np.linalg.svd(U[:, :N].conj().T @ (W @ V[:, :N]), compute_uv=False)
        row.update({"near nought": np.sort(near).round(6).tolist(), "largest near over next": float((near.max() / rate[N]).round(5)),
                    "one hand: share inside the middle of the layer": share(V[:, :N], n, middle).round(5).tolist(),
                    "other hand: share inside the middle of the layer": share(U[:, :N], n, middle).round(5).tolist()})
        return row, V[:, :N], U[:, :N]
    return row, None, None


def bumps(rng, unit, most):
    """A smooth uneven number for every direction, at most `most` either way."""
    x, y, z = unit.T
    shapes = [x, y, z, x * y, y * z, z * x, x * x - y * y, 3 * z * z - 1, x * y * z, x ** 3 - 3 * x * y * y, z * (x * x - y * y), 5 * z ** 3 - 3 * z]
    f = sum(c * s for c, s in zip(rng.normal(size=len(shapes)), shapes))
    return most * f / np.abs(f).max()


def lumpy(seed, n=28, a=5.0, w=5.0):
    """A shell drawn at random: its bias, how unevenly the lines leave, and the two faces."""
    rng = np.random.default_rng(1000 + seed)
    x = places(n)
    r = np.linalg.norm(x, axis=1)
    unit = x / r[:, None]
    inner = a * (1 + bumps(rng, unit, 0.2))
    outer = inner + w * (1 + bumps(rng, unit, 0.1))
    bias = np.where((r > inner) & (r < outer), -1.0, 1.0) * (1 + rng.uniform(-0.3, 0.3, n ** 3))
    k, c, p = rng.normal(size=(6, 3)) * 0.35, rng.normal(size=(6, 3)) * 0.03, rng.uniform(0, 2 * np.pi, 6)
    return bias, lambda y: np.cos(y @ k.T + p) @ c, inner, outer


def shells(first, last, n=28):
    out = {}
    for seed in range(first, last):
        bias, uneven, inner, outer = lumpy(seed)
        out[seed] = {"%d lines" % lines: both(wave(n, bias, lines, uneven), lines, n, 0.5 * (inner + outer), seed=seed)[0] for lines in (0, 1, 2)}
    save("net_shells_%d_%d" % (first, last), out)


def cut(seed, n=28):
    bias, uneven, inner, outer = lumpy(seed)
    _, V, U = both(wave(n, bias, 1, uneven), 1, n, 0.5 * (inner + outer), seed=seed)
    flat = lambda f: f.reshape(n, n, n)[:, :, n // 2 - 1:n // 2 + 1].mean(2).round(7).tolist()
    where = lambda X: flat((np.abs(X[:, 0]) ** 2).reshape(n ** 3, 2).sum(1))
    r = np.linalg.norm(places(n), axis=1)
    save("net_slice", {"seed": seed, "steps a side": n, "one hand": where(V), "other hand": where(U),
                       "distance beyond the inner face": flat(r - inner), "distance beyond the outer face": flat(r - outer)})


def round_shell(lines, n=28, a=5.0, w=5.0):
    r = np.linalg.norm(places(n), axis=1)
    W = wave(n, np.where((r > a) & (r < a + w), -1.0, 1.0), lines)
    row, V, U = both(W, lines, n, a + w / 2, more=abs(lines) + 2)     # the next sort of wave whole
    if lines:
        # a quarter turn about the axis from which the turns are counted: (x, y) -> (-y, x), with the wave's own half unit turned along
        back = np.rot90(np.arange(n ** 3).reshape(n, n, n), k=1, axes=(0, 1)).ravel()
        pull = sp.csr_matrix((np.ones(n ** 3), (np.arange(n ** 3), back)), (n ** 3, n ** 3))
        R = sp.kron(pull, np.diag(np.exp([-0.25j * np.pi, 0.25j * np.pi])), format="csr")
        row["quarter turn: largest change of the wave's matrix"] = float(abs(W @ R - R @ W).max())
        for name, S in (("one hand", V), ("other hand", U)):
            t = np.linalg.eigvals(S.conj().T @ (R @ S))
            t = t[np.argsort(np.angle(t))]
            row["quarter turn, " + name + ": size, and angle to the first in degrees"] = [[round(float(abs(s)), 5), round(float(np.degrees(np.angle(s / t[0])) % 360), 3)] for s in t]
    save("net_round_%d" % lines, row)


def opened(d, n=28, a=5.0, w=5.0):
    """A second way for the opening. The layer is as thick as its inner radius, so the opening is a pipe."""
    x = places(n)
    r = np.linalg.norm(x, axis=1)
    pipe = (x[:, 2] > 0) & (np.hypot(x[:, 0], x[:, 1]) < d)
    W = wave(n, np.where((r > a) & (r < a + w) & ~pipe, -1.0, 1.0), 1)
    rate, _ = lowest(W.conj().T.tocsr(), W, 4)
    save("net_open_%g" % d, {"opening": d, "rates": rate.round(6).tolist(), "face to face by head: d / (2 a b) exp(-w / 2 d)": float(d / (2 * a * (a + w)) * np.exp(-w / (2 * d)))})


if __name__ == "__main__":
    if sys.argv[1] == "round":
        round_shell(int(sys.argv[2]))
    elif sys.argv[1] == "slice":
        cut(int(sys.argv[2]))
    elif sys.argv[1] == "open":
        opened(float(sys.argv[2]))
    else:
        shells(int(sys.argv[2]), int(sys.argv[3]))
