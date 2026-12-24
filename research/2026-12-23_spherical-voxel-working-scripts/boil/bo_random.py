"""Media drawn at random on the four-port net in which each gap is a voxel with time run backward, and each voxel is the other voxel turned inside out with time run backward.
How often do two of them differ in the whole number that counts electrons passing through nought? Uses the places, hops and turns of ../sides/sd_count.py.
Usage: bo_random.py <pairs> <part>. Writes random_<part>.json here."""
import itertools, json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "sides"))
from sd_count import A, PLACES, SHIFT, TURN, Y, hops


def medium(rng, states, ways, spots):
    """The matrices at the eight places that turning inside out leaves alone, and that turn, about the middle between a voxel and a gap."""
    s = 2 * states; dim = 4 * s; one = np.eye(4)
    kind = rng.choice([-1, 1], states); P = np.kron(one[TURN], np.kron(np.diag(kind), np.eye(2))); X = np.kron(one[SHIFT], np.eye(s)); T = np.kron(np.eye(4 * states), Y)
    t = [(i, j, d, (rng.normal(size=(s, s)) + 1j * rng.normal(size=(s, s))) * np.exp(-np.linalg.norm(d))) for i, j, d in ways]

    def at(k):
        H = np.zeros((dim, dim), complex)
        for i, j, d, a in t: H[i * s:(i + 1) * s, j * s:(j + 1) * s] += a * np.exp(1j * (k @ d))
        return H + H.conj().T
    U, V = P @ T, X @ T; row = []
    for k in spots:
        H, B = at(k), at(-k)
        H, B = (H + U @ H.conj() @ U.T) / 2, (B + U @ B.conj() @ U.T) / 2                        # a voxel is the other voxel turned inside out with time run backward
        H, B = (H + V @ B.conj() @ V.T) / 2, (B + V @ H.conj() @ V.T) / 2                        # a gap is a voxel with time run backward
        assert abs(U @ H.conj() @ U.T - H).max() < 1e-12 and abs(V @ B.conj() @ V.T - H).max() < 1e-12
        row.append(H)
    return row, P @ X, T


def number(H, R, spots):
    """The product over the eight places of the parities of the filled levels, one of each pair; and the level nearest nought there."""
    sign, near = 1, 9.
    for h, k in zip(H, spots):
        # about the middle between a voxel and a gap, half a repeat away from the origin of the places
        c = np.array([-1., -1., -1.]) / 2; V = np.exp(2j * (PLACES - c) @ k); s = len(R) // 4; Rk = R * np.repeat(V, s)[None, :]
        assert abs(Rk @ h @ Rk.conj().T - h).max() < 1e-9
        z = (Rk @ Rk)[0, 0]; assert abs(Rk @ Rk - z * np.eye(len(R))).max() < 1e-9 and abs(z - 1) < 1e-9, z
        e, u = np.linalg.eigh(h); f = u[:, :len(R) // 2]; p = np.linalg.eigvals(f.conj().T @ Rk @ f).real; assert abs(abs(p) - 1).max() < 1e-6 and int(round((p < 0).sum())) % 2 == 0
        assert abs(e[::2] - e[1::2]).max() < 1e-9                                                # levels come in pairs at every place
        near = min(near, float(abs(e).min())); sign *= (-1) ** (int(round((p < 0).sum())) // 2)
    return sign, near


def run(pairs, part):
    rng = np.random.default_rng([20261224, 519, part]); B = 2 * np.pi * np.linalg.inv(A).T; spots = [np.array(v) @ B / 2 for v in itertools.product((0, 1), repeat=3)]; ways = hops(1.8); differ = [0, 0]; ones = 0; near = 9.
    for n in range(pairs):
        a, b = (number(m, R, spots) for m, R, T in (medium(rng, 1 + n % 2, ways, spots) for _ in range(2))); differ[n % 2] += a[0] != b[0]; ones += (a[0] == -1) + (b[0] == -1); near = min(near, a[1], b[1])
    return {"pairs": pairs, "pairs that differ": sum(differ), "of them with one state on every voxel and gap, with two": differ, "media that count one": ones, "of": 2 * pairs, "level nearest nought at the eight places in any of them": near}


if __name__ == "__main__":
    r = run(int(sys.argv[1]), int(sys.argv[2])); json.dump(r, open(os.path.join(HERE, "random_%s.json" % sys.argv[2]), "w"), indent=1); print(json.dumps(r))
