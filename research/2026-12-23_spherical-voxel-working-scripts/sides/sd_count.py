"""Media drawn at random on the four-port net: does the whole number that tells the two kinds of insulating medium apart differ between the two sides of the balance?
Four places in a repeat: two voxels and two gaps. Usage: sd_count.py <media of each sort> <part>. Writes count_<part>.json here."""
import itertools, json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
# lengths in half periods of the formula; the origin is the neck between the two voxels, so that turning inside out trades the two
A = np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1.]])
PLACES = np.array([[.25] * 3, [-.25] * 3, [-.75] * 3, [.75] * 3])                              # voxel, voxel, gap, gap
SHIFT = [2, 3, 0, 1]                                                                            # where half a repeat takes each place
TURN = [1, 0, 3, 2]                                                                             # where turning inside out takes it
Y = np.array([[0, -1], [1, 0.]])                                                                # running time backward on a half spin


def hops(reach):
    """Ways from place to place, up to a reach."""
    out = []
    for i, j in itertools.product(range(4), repeat=2):
        for n in itertools.product(range(-3, 4), repeat=3):
            d = PLACES[j] + np.array(n) @ A - PLACES[i]
            if np.linalg.norm(d) < reach: out.append((i, j, d))
    return out


def medium(rng, states, ways, spots, like):
    """The matrices at the eight places that turning inside out leaves alone, for the even and the odd part under the trade."""
    s = 2 * states; dim = 4 * s; both = []
    kind = rng.choice([-1, 1], states); P = np.kron(np.eye(4)[TURN], np.kron(np.diag(kind), np.eye(2))); X = np.kron(np.eye(4)[SHIFT], np.eye(s)); T = np.kron(np.eye(4 * states), Y)
    for part in range(2):
        t = [(i, j, d, (rng.normal(size=(s, s)) + 1j * rng.normal(size=(s, s))) * np.exp(-np.linalg.norm(d))) for i, j, d in ways]
        def at(k):
            H = np.zeros((dim, dim), complex)
            for i, j, d, a in t: H[i * s:(i + 1) * s, j * s:(j + 1) * s] += a * np.exp(1j * (k @ d))
            return H + H.conj().T
        row = []
        for k in spots:
            H, B = at(k), at(-k)
            H, B = (H + T @ B.conj() @ T.T) / 2, (B + T @ H.conj() @ T.T) / 2                    # no direction of time
            H, B = (H + P @ B @ P.T) / 2, (B + P @ H @ P.T) / 2                                  # alike when turned inside out
            if like: H = (H - X @ H @ X.T) / 2 if part == 0 else (H + X @ H @ X.T) / 2           # the trade turns the levels over; the offset spoils that
            row.append(H)
        both.append(row)
    return both, P, X, T


def number(H, P, spots):
    """The product over the eight places of the parities of the filled levels, one of each pair."""
    sign = 1
    for h, k in zip(H, spots):
        V = np.exp(2j * PLACES @ k); s = len(P) // 4; Pk = P * np.repeat(V, s)[None, :]           # turning inside out at a place that stays put
        assert abs(Pk @ h @ Pk.conj().T - h).max() < 1e-9 and abs(Pk @ Pk - np.eye(len(P))).max() < 1e-9
        e, u = np.linalg.eigh(h); f = u[:, :len(P) // 2]; p = np.linalg.eigvals(f.conj().T @ Pk @ f).real; assert abs(abs(p) - 1).max() < 1e-6 and int(round((p < 0).sum())) % 2 == 0
        sign *= (-1) ** (int(round((p < 0).sum())) // 2)
    return sign


def run(media, part):
    rng = np.random.default_rng([20261224, part]); B = 2 * np.pi * np.linalg.inv(A).T; spots = [np.array(v) @ B / 2 for v in itertools.product((0, 1), repeat=3)]; ways = hops(1.8); out = {"ways to hop": len(ways)}
    for like in (True, False):
        differ = {.01: 0, .1: 0, 1.: 0}; odd = 0; crossed = 0; worst = 0.
        for n in range(media):
            (even, off), P, X, T = medium(rng, 1 + n % 2, ways, spots, like)
            if like: worst = max(worst, max(abs(X @ (h + .3 * g) @ X.T + (h - .3 * g)).max() for h, g in zip(even, off)))
            for d in differ:
                a, b = (number([h + q * g for h, g in zip(even, off)], P, spots) for q in (-d, d)); differ[d] += a != b; odd += (a == -1) + (b == -1)
        out["levels turn over when voxel and gap trade places" if like else "without that rule"] = {"media": media, "the whole number differs between the two sides, by offset": {str(k): v for k, v in differ.items()}, "sides that count one": odd, "of": 2 * 3 * media, "worst miss of the rule": worst}
    return out


if __name__ == "__main__":
    r = run(int(sys.argv[1]), int(sys.argv[2])); json.dump(r, open(os.path.join(HERE, "count_%s.json" % sys.argv[2]), "w"), indent=1); print(json.dumps(r))
