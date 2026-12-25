"""Q850. Pairs that a pull at one voxel puts together: where does their ripple lie, and how near to the threshold does the pull have to sit?

Two nets. Cubic: one two-part wave for each hand on every place, and a contact turns the spin by its own direction. This net has eight light waves, one electron and seven copies.
Four-port: the voxel of section 9HA in hop form. On every place a two-part wave that is alike at all ports and one that carries the port's direction; a contact joins what comes out of its two ports. At one setting of the level between the two there is just one light wave, at long lengths.
Two kinds of pair: the two hands joined on one place (a weight), and two loads joined on one place (a superconductor's pair).
Nothing is put in about the answer: levels and matrix elements come from the matrices, the gap from a sum over all waves, the ripple from where one minus pull times answer has its lowest zero."""
import json, os
import numpy as np
from scipy.optimize import brentq

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
E2 = np.eye(2, dtype=complex)
PORTS = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)       # directions of the four ports; contact length 1
PRIM = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]]) * 2 / np.sqrt(3)                       # steps from voxel to voxel of the four-port net
SLOPE = {"cubic": 1., "four-port": 4 / 3}                                                 # hops x contact length
ROOM = {"cubic": 1., "four-port": abs(np.linalg.det(PRIM))}                               # room of one cell
LIGHT = {"cubic": 8, "four-port": 1}                                                      # light waves with both hands


def grid(n, net, shift=.5):
    q = (np.stack(np.meshgrid(*[np.arange(n)] * 3, indexing="ij"), -1).reshape(-1, 3) + shift) / n * 2 * np.pi
    return q if net == "cubic" else q @ np.linalg.inv(PRIM).T


def free(k, net, level=4.):
    """The net's own matrix for each wave; hop 1."""
    if net == "cubic":
        s = np.einsum("ka,aij->kij", np.sin(k), S)
        return np.einsum("ab,kij->kaibj", S[2], s).reshape(len(k), 4, 4)
    ph = np.exp(1j * k @ PORTS.T); n = np.einsum("ja,abc->jbc", PORTS, S)
    T = np.zeros((4, 4, 4), complex); T[:, :2, :2] = E2; T[:, :2, 2:] = T[:, 2:, :2] = -1j * n; T[:, 2:, 2:] = -E2     # out of a port comes (1, i n.s) on one side and (1, -i n.s) on the other
    H = np.zeros((len(k), 8, 8), complex); B = np.einsum("kj,jab->kab", ph, T)
    H[:, :4, 4:] = B; H[:, 4:, :4] = np.conj(np.swapaxes(B, 1, 2)); own = np.kron(S[2], E2) * level
    H[:, :4, :4] = own; H[:, 4:, 4:] = own
    return H


def with_pairs(k, net, kind):
    """The full matrix without pairs, and the matrix that the pairs add per unit of gap."""
    H = free(k, net)
    if kind == "hands":
        return H, (np.kron(S[0], E2) if net == "cubic" else np.kron(E2, np.kron(S[2], E2)))
    minus = np.conj(free(-k, net)); n = H.shape[1]
    B = np.zeros((len(k), 2 * n, 2 * n), complex); B[:, :n, :n] = H; B[:, n:, n:] = -minus
    D = np.kron(np.eye(n // 2), 1j * S[1]); O = np.zeros((2 * n, 2 * n), complex); O[:n, n:] = D; O[n:, :n] = D.conj().T
    return B, O


def answer(H, O, gap):
    """For a given gap: how far the sea leans to pair by itself, and its answer to a small extra push as a function of the rate."""
    w, U = np.linalg.eigh(H - gap * O); n = w.shape[1] // 2
    A = np.einsum("kia,ij,kjb->kab", U.conj(), O, U)
    lean = np.real(np.einsum("kaa->ka", A))[:, :n].sum() / len(w)
    up = (w[:, n:, None] - w[:, None, :n]).reshape(-1); size = (np.abs(A[:, n:, :n]) ** 2).reshape(-1)
    return lean, (lambda rate: float((size * 2 * up / (up ** 2 - rate ** 2)).sum() / len(w))), up[size > 1e-14].min(), up.min()


def ripple(k, net, kind, gap):
    H, O = with_pairs(k, net, kind)
    lean, chi, first, edge = answer(H, O, gap)
    if net == "four-port" and kind == "hands":                                          # this net tells the hands apart a little, so the sea leans even without a gap; only what the gap adds counts
        lean -= answer(H, O, 0.)[0]
    pull = gap / lean                                                                    # gap = pull x lean
    f = lambda r: 1 - pull * chi(r); top = first * (1 - 1e-9)
    return pull, (brentq(f, 0, top, xtol=1e-15, rtol=1e-14) if f(0) * f(top) < 0 else None), edge


def other_lights(net, n=36):
    """Lowest level of the net away from its light waves, to see that there is no other."""
    k = grid(n, net, 0.); w = np.abs(np.linalg.eigvalsh(free(k, net))).min(1)
    if net == "cubic":
        far = np.sqrt((np.sin(k) ** 2).sum(1)) > .3
    else:
        shifts = np.stack(np.meshgrid(*[np.arange(-1, 2)] * 3, indexing="ij"), -1).reshape(-1, 3) @ (2 * np.pi * np.linalg.inv(PRIM).T)
        far = np.min(np.linalg.norm(k[:, None] - shifts[None], axis=2), axis=1) > .3
    return {"waves with no energy at all": int((w < 1e-9).sum()), "lowest level further than 0.3 from them": float(w[far].min())}


def small_gap(net, n=60):
    """1 - threshold/pull = C g^2 ln(K/g) for pairs of loads and a small gap g in hops. C from the slope of the light waves, K from the sum at g = 0.1."""
    e = np.concatenate([np.abs(np.linalg.eigvalsh(free(grid(n, net, s), net))).ravel() for s in (.5, .25, .75)])
    base = float((1 / e).mean()); levels = 4 if net == "cubic" else 8
    C = LIGHT[net] * 4 / levels * ROOM[net] / (4 * np.pi ** 2 * SLOPE[net] ** 3) / base
    share = lambda g: 1 - float((1 / np.sqrt(e * e + g * g)).mean()) / base
    K = [g * np.exp(share(g) / (C * g * g)) for g in (.15, .2, .25)]
    return {"mean of 1/energy": base, "C": C, "K, hops, from gaps of 0.15, 0.2 and 0.25": K}


def trim(net, fit, weight, spacing=5e-28):
    """How near to the threshold: for a gap of `weight` GeV when light waves run at light's speed on contacts of that length."""
    hop = 1.973269804e-16 / spacing / SLOPE[net]
    g = weight / hop; K = fit["K, hops, from gaps of 0.15, 0.2 and 0.25"][0]
    return {"hop, GeV": hop, "gap, hops": g, "pull over threshold, less 1": fit["C"] * g * g * np.log(K / g)}


if __name__ == "__main__":
    out = {}
    for net in ("cubic", "four-port"):
        out[net + ": light waves"] = other_lights(net)
        for kind in ("hands", "loads"):
            row, odd = {}, net == "four-port" and kind == "hands"
            for gap in (.01, .03, .1, .3, 1.) + ((-.03, -.1, -.3, -1.) if odd else ()):
                pull, r, edge = ripple(grid(24, net) if odd else grid(10, net, .3), net, kind, gap)
                row[gap] = {"pull, hops": pull, "ripple over twice the gap, less 1": r / (2 * abs(gap)) - 1 if r else "none, the balance does not hold", "lowest pair of loose parts over twice the gap": edge / 2 / abs(gap)}
            out["%s, %s" % (net, kind)] = row
        fit = small_gap(net); out[net + ": small gaps"] = fit
        out[net + ": trim at 5e-28 m"] = {"top quark's weight": trim(net, fit, 172.57), "half the ripple": trim(net, fit, 62.565)}
    json.dump(out, open(os.path.join(OUT, "pairs.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))
