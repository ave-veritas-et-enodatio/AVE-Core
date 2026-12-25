"""What stills the pull at rest? Lines Q962 and Q963.

partners    A cubic net of 4 and of 6 places a side with steps to nearest neighbors only, h = v sum_i sigma_i sin p_i G5 + D X.G, four numbers a rotor,
            one rotor a place, ten draws. Zero-point energy a place of the filled levels, -Tr |h| / 4 (each wave is counted with its partner), of
            partners of the textbook kind (spring v^2 sum sin^2 p + D^2 X^2) and of partners whose spring is h h, + Tr spring^(1/2) / 4.
reach M     One two-part wave with a spiral pair, momenta as in empty space in a box of M port lengths, at the weight and the speed of the leftovers at
            the row's inner end (../hidden/out/pull_stiff_own.json). S, the sign of h, is written as steps in space and cut off at a radius R. What is
            left of the stiffness against the spiral, over the stiffness that h itself has, if the one energy is the full weight; and the lowest level.
            Also, for the turning: A, the operation that carries the waves along with a slow turn, cut off at R, and what is left of the change.
reach M 1   Added after: the same with steps that fade from R / 2 to R as a squared cosine and not at once.
Writes out/rest_<task>.json."""
import json, math, os, sys, time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def partners():
    sys.path[:0] = [os.path.join(HERE, "..", "hidden")]
    from hd_free import matrices
    _, last, G = matrices(4)
    five, out = np.diag(last), {}
    for L in (4, 6):
        one = np.eye(L)
        step = np.roll(one, 1, axis=0)                           # x to x + 1
        sin = (step - step.T) / 2j
        at = [np.kron(np.kron(sin, one), one), np.kron(np.kron(one, sin), one), np.kron(np.kron(one, one), sin)]
        run = sum(np.kron(np.kron(a, s), five) for a, s in zip(at, S))
        plain = np.linalg.eigvalsh(run @ run + np.eye(len(run)))
        rows = []
        for d in range(10):
            rng = np.random.default_rng([L, d])
            X = rng.normal(size=(L ** 3, 4)); X /= np.linalg.norm(X, axis=1)[:, None]
            h = run + sum(np.kron(np.kron(np.diag(X[:, i]), np.eye(2)), G[i]) for i in range(4))
            filled = -abs(np.linalg.eigvalsh(h)).sum() / 4 / L ** 3
            h2 = h @ h
            full = np.sqrt(np.maximum(np.linalg.eigvalsh((h2 + h2.conj().T) / 2), 0)).sum() / 4 / L ** 3
            rows.append([filled, np.sqrt(plain).sum() / 4 / L ** 3, full])
        r = np.array(rows)
        alike = -np.sqrt(plain).sum() / 4 / L ** 3
        out[L] = {"filled levels, hops a place": r[:, 0].tolist(), "all rotors alike": alike, "spread of the filled levels": float(np.ptp(r[:, 0])), "spread with textbook partners": float(np.ptp(r[:, 0] + r[:, 1])),
                  "largest sum with partners whose spring is the full square": float(abs(r[:, 0] + r[:, 2]).max())}
        print(L, out[L], flush=True)
    return out


def reach(M=60, soft=0, fine=1.):
    """The grip fades for short waves as exp(-k^2 / 2 cut^2) on each side, since only the leftovers' own part is held and short waves have none; so the
    edge of the zone plays no part. The wave numbers repeat from zone to zone and the spiral is a whole number of steps of the grid, so that without a
    grip it costs exactly nothing."""
    d = json.load(open(os.path.join(HERE, "..", "hidden", "out", "pull_stiff_own.json")))["found"]
    v, m = d["speed, hop port lengths"], d["found"]["0.8"]["leftovers' weight, hops"]
    k = 2 * math.pi * np.fft.fftfreq(M, fine)
    x = np.fft.fftfreq(M, 1 / M) * fine
    r = np.sqrt(x[:, None, None] ** 2 + x[None, :, None] ** 2 + x[None, None] ** 2)
    n = np.stack(np.meshgrid(*[np.arange(M)] * 3, indexing="ij"), -1)
    filled = lambda e: -np.where(e > 0, e, 0).sum(-1).mean() / 2 / fine ** 3        # a volume and two-part wave
    cuts = [R for R in (2.01, 4.01, 6.01, 8.01, 10.01, 12.01, 14.01, 16.01, 18.01, 20.01, 22.01, 24.01, 28.01, 32.01) if R < M / 2 + 1]
    kept = lambda R: np.cos(math.pi / 2 * np.clip(2 * r / R - 1, 0, 1)) ** 2 if soft else (r <= R).astype(float)
    out = {"speed": v, "full weight": m, "own length, ports": v / m, "net": [M, fine], "found": {}}
    for cut in (3., 5.):
        def waves(q):
            """q in steps of the grid to either side."""
            up, down = [k[(n + s * np.array(q)) % M] for s in (1, -1)]
            h = np.zeros((M, M, M, 4, 4), complex)
            h[..., :2, :2], h[..., 2:, 2:] = [s * v * np.einsum("...i,iab->...ab", p, S) for s, p in ((1, up), (-1, down))]
            h[..., :2, 2:] = h[..., 2:, :2] = (m * np.exp(-((up ** 2).sum(-1) + (down ** 2).sum(-1)) / 2 / (cut * m / v) ** 2))[..., None, None] * np.eye(2)
            return h

        def energies(q):
            e, U = np.linalg.eigh(waves(q))
            s = np.fft.ifftn((U * np.where(e < 0, -1, 1)[..., None, :]) @ U.conj().swapaxes(-1, -2), axes=(0, 1, 2))
            got, low = {None: filled(e)}, {}
            for R in cuts:
                c = np.fft.fftn(s * kept(R)[..., None, None], axes=(0, 1, 2))
                f = np.linalg.eigvalsh((c + c.conj().swapaxes(-1, -2)) / 2)
                got[R], low[R] = filled(m * f), float(abs(f).min())
            return got, low

        (base, low), rows = energies((0, 0, 0)), []
        for q in ((0, 0, 1), (1, 1, 0)):
            e = energies(q)[0]
            rows.append({R: 2 * (e[R] - base[R]) / (sum(a * a for a in q) * (2 * k[1]) ** 2) for R in e})
        # the second rule: the kernel that carries the waves along with a slow turn, and what is left of g if it is cut off at R
        h = waves((0, 0, 0))
        e, U = np.linalg.eigh(h)
        s = (U * np.where(e < 0, -1, 1)[..., None, :]) @ U.conj().swapaxes(-1, -2)
        turn = np.kron(np.array([[0, 1j], [-1j, 0]]), np.eye(2))
        f = np.exp(-(k[n] ** 2).sum(-1) / (cut * m / v) ** 2)[..., None, None] * m
        inner = U.conj().swapaxes(-1, -2) @ (f * turn) @ U
        gap = e[..., :, None] - e[..., None, :]
        other = np.sign(e)[..., :, None] != np.sign(e)[..., None, :]
        ds = U @ np.where(other, 2 * inner / np.where(other, abs(gap), 1), 0) @ U.conj().swapaxes(-1, -2)
        A = 1j / 4 * (s @ ds - ds @ s)
        a = np.fft.ifftn(A, axes=(0, 1, 2))
        size = lambda b: float((abs(b @ s - s @ b) ** 2).sum(axis=(-1, -2)).mean())
        whole = size(A)
        assert abs(size(A) / (abs(ds) ** 2).sum(axis=(-1, -2)).mean() - 1) < 1e-9 and np.allclose(1j * (A @ s - s @ A), ds)
        res = {}
        for R in cuts:
            rest = np.fft.fftn(a * (1 - kept(R))[..., None, None], axes=(0, 1, 2))
            res[R] = {"left of the pull at rest": [w[R] / w[None] for w in rows], "lowest level over the one energy": low[R], "left of the change in turning": size(rest) / whole, "voxels in reach": 4 / 3 * math.pi * R ** 3 * 2 / (16 / 3 / 3 ** .5)}
            print(cut, R, np.round(res[R]["left of the pull at rest"], 5), round(low[R], 3), round(res[R]["left of the change in turning"], 5), round(res[R]["voxels in reach"]), flush=True)
        out["found"][f"grip fades at {cut:g} full weights"] = {"stiffness of h itself, times v over m^2": [w[None] * v / m ** 2 for w in rows], "g a volume and two-part wave, over (m/v)^3": float((abs(ds) ** 2).sum(axis=(-1, -2)).mean() / 16 / fine ** 3 / (m / v) ** 3), "by reach": res}
        print({a: b for a, b in out["found"][f"grip fades at {cut:g} full weights"].items() if a != "by reach"}, flush=True)
    return out


if __name__ == "__main__":
    start = time.time()
    out = {"partners": partners, "reach": reach}[sys.argv[1]](*map(int, sys.argv[2:]))
    json.dump({"found": out, "seconds": round(time.time() - start, 1)}, open(os.path.join(HERE, "out", "_".join(["rest", *sys.argv[1:]]) + ".json"), "w"), indent=1)
    print(round(time.time() - start, 1), "s")
