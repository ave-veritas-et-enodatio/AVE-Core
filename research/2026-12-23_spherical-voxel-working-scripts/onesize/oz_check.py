"""Checks for the oz_ scripts, each by another way than the sum itself.

rest       light on the body-centered foam against the independent check's figures; on a cubic net, where the slowing is 1/24 along an edge
sum        the sum of second order against one trembling voxel and two waves with all their states kept
quick      the quick end of the sum against plain matrices: a voxel jumps to and fro much faster than all waves (mean of stores' inverse and of springs, with the
           values carried by the rule), less the mean of the two foams at rest. Held, least change, best rule
electron   the quick end of the electron's sum against plain matrices, the same way
carried    a long wave's fields carried by the least change against the wave's true fields after the move
rules      the rule that serves long waves best, by one big table (oz_best.py) and by conjugate gradients (oz_spare.py)

oz_check.py"""
import itertools

import oz_lib as oz                                                                                           # first: it holds numpy to one core each
import numpy as np
import oz_electron as el
from oz_drag import still
from oz_spare import Voxel


def slow(net, u, K=(0.1, 0.2)):
    v = [np.array([1 - w / q for w in net.light_waves(q * u)[0][:2]]) / q ** 2 for q in K]
    p = [(1 - net.plain_waves(q * u)[0][0] / q) / q ** 2 for q in K]
    ext = lambda a, b: a + (a - b) * K[0] ** 2 / (K[1] ** 2 - K[0] ** 2)
    return ext(*v), ext(*p)


def rest():
    net = oz.Net(*oz.kelvin(54, 3))
    for name, u in (("edge", (1, 0, 0)), ("face", (1, 1, 0)), ("body", (1, 1, 1))):
        l, p = slow(net, np.array(u) / np.linalg.norm(u))
        print(f"body-centered, along the {name}: light {l.round(5)}, plain {p:.5f}")
    for shake in (1e-2, 1e-3):
        pts = np.array(list(itertools.product(range(4), repeat=3)), float) + 0.3 + shake * np.random.default_rng(4).standard_normal((64, 3))
        l, p = slow(oz.Net(pts, 4.0), np.array([1.0, 0, 0]))
        print(f"cubic, shaken by {shake}, along an edge: light {l.round(5)}, plain {p:.5f}; 1/24 = {1 / 24:.5f}")


def every_state():
    """H = p^2/2M + M rate^2 x^2/2 + sum (P^2 + w^2 Q^2)/2 + x (P al P + Q be Q)/2 + x^2 (P al2 P + Q be2 Q)/4"""
    rng = np.random.default_rng(2)
    w, rate, M = np.array([0.3, 2.0]), 4.0, 20.0
    u2 = 1 / (2 * M * rate)
    be, cp = rng.standard_normal((2, 2)), rng.standard_normal((2, 2))
    be, cp = (be + be.T) / 2, 0.5 * (cp + cp.T) / 2
    be[0, 0] = cp[0, 0] = 0                                                  # the sums leave out what the long wave does to itself
    al, al2, be2 = -cp, 2 * cp @ cp, np.zeros((2, 2))
    nx, nq = 7, 9
    a = lambda n: np.diag(np.sqrt(np.arange(1, n)), 1)
    I, Iq = np.eye(nx), np.eye(nq)
    x = np.kron(np.kron(np.sqrt(u2) * (a(nx) + a(nx).T), Iq), Iq)
    osc = np.kron(np.kron(np.diag(rate * np.arange(nx)), Iq), Iq)
    lad = [np.kron(np.kron(I, a(nq)), Iq), np.kron(np.kron(I, Iq), a(nq))]
    Q = [(b + b.T) / np.sqrt(2 * w[j]) for j, b in enumerate(lad)]
    P = [np.sqrt(w[j] / 2) * (b - b.T) for j, b in enumerate(lad)]                                      # P = -i times this; products carry a minus sign
    many = [b.T @ b for b in lad]
    H = osc + sum(w[j] * many[j] for j in range(2))
    for i in range(2):
        for j in range(2):
            H = H + 0.5 * x @ (-al[i, j] * P[i] @ P[j] + be[i, j] * Q[i] @ Q[j]) + 0.25 * x @ x @ (-al2[i, j] * P[i] @ P[j] + be2[i, j] * Q[i] @ Q[j])
    e, v = np.linalg.eigh((H + H.T) / 2)
    n0, nx_ = (np.einsum("ij,ij->j", v, many[0] @ v)), np.einsum("ij,ij->j", v, (many[1] + osc / rate) @ v)
    one = np.nonzero((abs(n0 - 1) < 0.3) & (nx_ < 0.3))[0][0]
    exact = (e[one] - e[0]) ** 2 - w[0] ** 2
    Kp, Cp = be[:1].astype(complex), cp[:1].astype(complex)
    quick = u2 * oz.second_order(w, 0, Kp, Cp, rate, (0,))
    lam = lambda s: np.linalg.eigvals(np.linalg.solve(np.linalg.inv(np.eye(2) + s * al + s * s * al2 / 2), np.diag(w ** 2) + s * be + s * s * be2 / 2)).real.min()
    h = 1e-3                                                                 # the slow part: the mean of the rate's square over still foams
    still = u2 * (lam(h) + lam(-h) - 2 * lam(0)) / (2 * h * h)
    print(f"all states kept: the square of the wave's rate moves by {exact:.6e}; the sum gives {quick + still:.6e} (quick part {quick:.6e}, slow part {still:.6e})")


def quick_end():
    x, side = oz.foams("liquid", 24, 1, 11)[0]
    net = oz.Net(x, side)
    k = 0.15 * np.array([0.48, 0.6, 0.64])
    W = net.light_waves(k)
    R, quiet = W[2], still(net)
    h = 3e-4
    for name in ("held", "alike", "energy", "best, reach 1", "best, reach 2"):
        for i, d in ((3, 0), (8, 2)):
            if name == "held":
                tau = np.zeros((net.ne,) * 2, complex)
                rules = None
            else:
                q = net.around_voxel(i)
                S = net.rule(i, name)[1] if name[:4] != "best" else Voxel(net, i, int(name[-1]), [(k, W)], quiet).best(1e7)[0]
                Sk = np.zeros((net.ne, net.nf), complex)
                np.add.at(Sk, (q["e"][:, None], q["f"][None, :]), S[:, :, d] * np.exp(1j * ((q["ctr"][None] - q["mid"][:, None]) @ k)))
                tau = Sk @ R
                rules = [(q, S if j == i else 0 * S, 0) if j == i else (q, 0 * S, 0) for j in range(net.n)]
            inv, spr, at_rest = 0, 0, 0
            for s in (1, -1):
                y = x.copy()
                y[i, d] += s * h
                f = oz.Net(y, side)
                assert np.array_equal(f.c["e_of_t"], net.c["e_of_t"]) and np.array_equal(f.c["f_of_t"], net.c["f_of_t"])
                t = np.eye(net.ne) + s * h * tau + 0.5 * h * h * tau @ tau
                C, B = t.conj().T @ (f.S0[:, None] * t), R @ t
                inv = inv + 0.5 * np.linalg.inv(C)
                spr = spr + 0.5 * B.conj().T @ (f.K[:, None] * B)
                g = np.linalg.eigvals(np.linalg.solve(C, B.conj().T @ (f.K[:, None] * B))).real
                at_rest += 0.5 * np.sort(g)[net.n:net.n + 2].mean()
            g = np.sort(np.linalg.eigvals(inv @ spr).real)[net.n:net.n + 2].mean()
            T = oz.light_turns(net, W, rules, k)
            row = 3 * i + d
            by_sum = np.mean([oz.second_order(W[0], o, T[o][0][[row]], T[o][1][[row]], 1e7, (0, 1)) for o in (0, 1)])
            print(f"quick end, {name:13s} voxel {i}, way {d}: plain matrices {(g - at_rest) / h ** 2:.6e}, the sum {by_sum:.6e}")


def electron():
    x, side = oz.foams("liquid", 24, 1, 11)[0]
    r, h, k, d, i = 0.81, 3e-4, 0.15 * np.array([0.48, 0.6, 0.64]), 1, 5

    def rows(pts):
        net = oz.Net(pts, side)
        root, G = np.sqrt(net.V[net.a] * net.V[net.b]), 0.5 * r * net.A / net.L
        whole = np.bincount(net.a, G / net.V[net.a], net.n) + np.bincount(net.b, G / net.V[net.b], net.n)
        return el.table(net, net.Avec / root[:, None], (G / root, whole), k)
    H, two = rows(x), []
    for s in (1, -1):
        y = x.copy()
        y[i, d] += s * h
        t = np.eye(24, dtype=complex)
        t[i, i] = np.exp(-1j * s * h * k[d])                                 # the twist sits on the lines from middle to middle: held means that the value stays
        t = np.kron(np.eye(2), np.kron(t, np.eye(2)))
        two.append(t.conj().T @ rows(y) @ t)
    up = 2 * 24
    E, v = np.linalg.eigh(H)
    level = lambda m: np.linalg.eigvalsh(m)[up:up + 2].mean()
    quick = (level((two[0] + two[1]) / 2) - (level(two[0]) + level(two[1])) / 2) / h ** 2
    D = (two[0] - two[1]) / (2 * h)
    g2 = np.abs(v[:, up:up + 2].conj().T @ D @ v) ** 2
    keep = np.ones(4 * 24, bool)
    keep[[up - 2, up - 1, up, up + 1]] = False
    by_sum = -np.mean([(g2[o][keep] / (E[up + o] - E[keep])).sum() for o in (0, 1)])
    print(f"electron, quick end: plain matrices {quick:.6e}, the sum {by_sum:.6e}")


def rules():
    net = oz.Net(*oz.kelvin(54, 1))
    longs = [(0.1 * d, net.light_waves(0.1 * d)) for d in oz.ways(np.random.default_rng(1001), 9)]
    a = oz.best_rule(net, longs, 0, (0.9,), 1)[2][0.9][0]
    b = Voxel(net, 0, 1, longs, still(net)).best(1e7)[1]
    print(f"best rule over the near reach on Kelvin's foam, taken off at 0.9: one big table {54 * a:.6f}, conjugate gradients {54 * b:.6f}")


def carried():
    x, side = oz.foams("liquid", 32, 1, 12)[0]
    net = oz.Net(x, side)
    i, h = 4, 1e-4
    q, S, _ = net.rule(i)
    e, f = q["e"], q["f"]
    for K in (0.2, 0.1, 0.05):
        k = K * np.array([0.48, 0.6, 0.64])
        el = np.cross(k, [1.0, 0, 0])
        el /= np.linalg.norm(el)
        mag = 1j * np.cross(k, el)
        t = np.polynomial.legendre.leggauss(6)
        ph = lambda p: np.exp(1j * (p @ k))
        ctr = q["ctr"] - x[i]
        b = (mag @ net.F[f].T) * ph(ctr)                                     # flux through each triangle, to the first order beyond an even field
        for d in range(1):
            v = np.eye(3)[d]
            true = np.zeros(len(e), complex)                                 # - v x B along the lines that end at i, i's end moving
            at, L = q["mid"] - x[i], net.Lvec[e]
            for s, g in zip(*t):
                p = at + 0.5 * s * L
                near = np.where(np.linalg.norm(at - 0.5 * L, axis=1) < np.linalg.norm(at + 0.5 * L, axis=1), 0.5 * (1 - s), 0.5 * (1 + s))
                true += 0.5 * g * near * q["touch"] * -(np.cross(v, mag) @ L.T) * ph(p)
            print(f"wave number {K}: the change of a that is missed, over the change itself: least change {np.linalg.norm(S[:, :, d] @ b - true) / np.linalg.norm(true):.4f}")


if __name__ == "__main__":
    rest()
    every_state()
    quick_end()
    electron()
    rules()
    carried()
