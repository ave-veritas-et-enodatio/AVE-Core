"""Exchanges that turn the whirl, with the sign put in by hand that keeps spin up and down alike (a film run backwards twice counts minus): the four nets.

For walls, seams or every step swapping, and minus ends with like signs or an extra minus: what a line turned round twice counts, whether the mirror
goes with the two together, and how strong a cut is if its two ways (line first, partner line first) weigh the same. Cuts also on foams without order.
And for a light electron alone, four levels, E = k.sigma x: which weights do the film and the turned-round line leave it, for either sign of the latter?"""
import itertools

import numpy as np

import sw_common as sw

E = np.array([[0, -1], [1, 0]])


def weights(twice):
    """Weights that four levels with E = k.sigma x may have: go against all three ways, with the film (twice: minus), against the line turned round."""
    s = [np.eye(2), *sw.jo.PAULI]
    way = [np.kron(p, s[1]) for p in s[1:]]
    film = np.kron(1j * s[2], s[0])
    turn = np.kron(1j * s[2], s[3] if twice < 0 else 1j * s[2])
    for v in way:
        assert np.allclose(film @ v.conj() @ film.conj().T, -v) and np.allclose(turn @ v.conj() @ turn.conj().T, v)
    assert np.allclose(film @ film.conj(), -np.eye(4)) and np.allclose(turn @ turn.conj(), twice * np.eye(4))
    out = []
    for i, j in itertools.product(range(4), repeat=2):             # each of the sixteen tables goes to plus or minus itself, so they can be asked one by one
        w = np.kron(s[i], s[j])
        if all(np.allclose(w @ v + v @ w, 0) for v in way) and np.allclose(film @ w.conj() @ film.conj().T, w) and np.allclose(turn @ w.conj() @ turn.conj().T, -w):
            out.append((i, j))
    return out


def main():
    net = sw.lp.Net("kelvin", 2)
    pl, n = net.places, 24
    M = sw_mirror(net)
    waves, one, out = [np.array([.3, -.2, .5]), np.array([1.1, .4, -.7])], np.eye(n), {}
    out["weights left to a light electron alone"] = {"turned round twice counts %+d" % c: len(weights(c)) for c in (1, -1)}
    print(out["weights left to a light electron alone"])
    for name, trade in sw.NETS.items():
        for sign in (1, -1):
            fs = [net.fold(sw.turning(pl, p, sign, trade, 1., .6, 1.3, (1.4, .6))) for p in (0., 2.2)]      # unlike ways: with like ones a cut can cancel
            miss = lambda f, g: max(np.abs(f(t, k) - g(t, k)).max() for t in fs for k in waves)
            assert miss(lambda t, k: M @ t.at(-k) @ M.conj().T, lambda t, k: t.at(k)) < 1e-9
            films = [U for s in (1, -1) for U in [np.kron(np.diag([1, s]), np.kron(E, one))]
                     if miss(lambda t, k: U @ t.at(-k).conj() @ U.T, lambda t, k: t.at(k)) < 1e-9]
            rounds = []
            for a, b, c in itertools.product((1, -1), repeat=3):
                X = np.kron(np.block([[np.zeros((2, 2)), np.diag([1, a])], [np.diag([b, c]), np.zeros((2, 2))]]), one)
                if miss(lambda t, k: X @ t.at(-k).conj() @ X.T, lambda t, k: -t.at(k)) < 1e-9:
                    rounds.append(X)
            S = films[0] @ rounds[0].conj()
            both = M @ S @ M.conj().T
            row = {"a film run backwards twice counts": [float((U @ U.conj())[0, 0]) for U in films], "a line turned round twice counts": [float((X @ X.conj())[0, 0]) for X in rounds],
                   "a mirror takes the two together to": "themselves" if np.abs(both - S).max() < 1e-9 else "their opposite" if np.abs(both + S).max() < 1e-9 else "neither"}
            out["%s, %s" % (name, "like signs" if sign == 1 else "extra minus")] = row
            print(name, "| like signs" if sign == 1 else "| extra minus", row)
    out["a cut whose two ways weigh the same, least and most, of 1"] = {}
    for name, places in [("Kelvin", pl)] + [("without order %d" % s, sw.jo.Places(sw.lp.uneven(s))) for s in range(6)]:
        row = {}
        for net_, trade in {"no swap": (0, 0), **sw.NETS}.items():
            v = np.concatenate([np.abs(sum(sw.two_ways(places, trade, s))) / 2 for s in (0, 1)])
            row[net_] = [float(v.min()), float(v.max())]
        out["a cut whose two ways weigh the same, least and most, of 1"][name] = row
        print(name, "cut, least and most:", {k: "%.2g to %.2g" % tuple(v) for k, v in row.items()})
    sw.save("signs.json", out)


def sw_mirror(net):
    """Through the voxel's middle: a place goes to the far side and to the other wire (as in lopsided/lp_cover.py)."""
    n, o = len(net.x), sw.other(net.z)
    far = np.array([np.argmin(np.linalg.norm(net.x + q, axis=1)) for q in net.x])
    lean, M = [net.z, o, o, -net.z], np.zeros((4 * n, 4 * n), complex)
    for a, b in ((0, 1), (1, 0), (2, 3), (3, 2)):
        M[b * n + far, a * n + np.arange(n)] = sw.over(lean[b][far], lean[a])
    return M / np.sqrt((M @ M)[0, 0] + 0j)


if __name__ == "__main__":
    main()
