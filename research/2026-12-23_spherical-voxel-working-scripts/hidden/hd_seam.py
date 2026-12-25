"""Three voxels at 0, 120 and 240 degrees round a seam: what stays along the seam? Line Q953.

One two-part wave with its partner, H = v sigma.p t3 + D (cos a t1 + sin a t2), v = 1, on a square of N x N hops across the seams that repeats, for
fixed wave numbers along them. The angle a(x, y) of the pair takes three values in sectors round four seams, two of one sense and two of the other,
N / 2 apart. Momenta as in empty space up to the edge of the zone.

hd_seam.py N D       Writes out/seam_N_D.json."""
import json, math, os, sys, time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def step(N):
    """-i d/dx on N places, exact for the waves that the places can hold."""
    k = 2 * math.pi * np.fft.fftfreq(N)
    F = np.exp(1j * np.outer(np.arange(N), k)) / N ** .5
    return F @ np.diag(k) @ F.conj().T


def angle(N, sectors):
    """A field with four whirls, at x = N/4 +- N/4 and y = N/4 +- N/4 off the places, cut into three sectors round each."""
    x = 2 * math.pi * (np.arange(N) + .5) / N
    a = np.angle(np.sin(x)[:, None] + 1j * np.sin(x)[None, :])
    return 2 * math.pi / 3 * np.round(a / (2 * math.pi / 3)) if sectors else a


def levels(N, D, kz, a):
    p, I, T = step(N), np.eye(N), (np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]))
    across = np.kron(np.kron(p, I), S[0]) + np.kron(np.kron(I, p), S[1]) + kz * np.kron(np.eye(N * N), S[2])
    pair = np.exp(1j * a).ravel()
    n = 2 * N * N
    H = np.zeros((2 * n, 2 * n), complex)
    H[:n, :n], H[n:, n:] = across, -across
    M = D * np.repeat(pair, 2)
    H[np.arange(n), n + np.arange(n)], H[n + np.arange(n), np.arange(n)] = M.conj(), M
    return np.linalg.eigvalsh(H)


if __name__ == "__main__":
    N, D, start = int(sys.argv[1]), float(sys.argv[2]), time.time()
    out = {"places a side": N, "D": D, "whirls": 4}
    for name, sectors in (("three sectors", True), ("smooth turn", False)):
        r = {}
        for kz in (0., .1, .2):
            e = levels(N, D, kz, angle(N, sectors))
            near = e[abs(e) < .5 * D]
            r[kz] = {"levels inside half the weight": near.tolist(), "next": float(abs(e[abs(e) >= .5 * D]).min())}
            print(name, kz, np.round(near, 4), "next", round(r[kz]["next"], 3), round(time.time() - start), "s", flush=True)
        r["speeds over the wave's own"] = [abs(x) / .2 for x in sorted(r[.2]["levels inside half the weight"], key=abs)[:4]]
        out[name] = r
    out["seconds"] = round(time.time() - start, 1)
    json.dump(out, open(os.path.join(HERE, "out", f"seam_{N}_{sys.argv[2]}.json"), "w"), indent=1)
