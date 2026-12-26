"""The same things a second way. The filled levels are taken from the whole table of 4 N by 4 N numbers at every wave of an unfolded grid, spins and all, and the traffic
from the filled waves themselves.
  1 energy, slope and traffic of an open row with steps drawn at random, with and without phases, against sb_row.py;
  2 the settled row of 28: does every step equal its given part plus the pull times its own traffic?
  3 the answer to a pattern that turns over from voxel to voxel, against a pair of voxels worked out whole (sb_steps.py's formula).
Writes out/check.txt when run by sb_all.sh."""
import json
import os

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "4")
import numpy as np                                                                                            # noqa: E402

import sb_open as so                                                                                          # noqa: E402
import sb_row as sb                                                                                           # noqa: E402
import sb_steps as ss                                                                                         # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)


def whole(k, a, b, m=0.0):
    """H at one wave: left waves of all places first, two spins each, then the right ones"""
    N = len(a) + 1
    W = (sb.TIE * (1 - np.cos(k)).sum() + m) * np.eye(N, dtype=complex)
    W[np.arange(N - 1), np.arange(1, N)] = -a
    W[np.arange(1, N), np.arange(N - 1)] = -b
    K = np.kron(np.eye(N), np.tensordot(np.sin(k), SIG, 1))
    W = np.kron(W, np.eye(2))
    return np.block([[K, W], [W.conj().T, -K]])


def by_hand(a, b, L, m=0.0):
    """Energy of the filled levels, and <left+ right> along both kinds of step, both spins"""
    N, E = len(a) + 1, 0.0
    Xa, Xb = np.zeros(N - 1, complex), np.zeros(N - 1, complex)
    ks = 2 * np.pi * (np.arange(L) + 0.5) / L
    for x in ks:
        for y in ks:
            for z in ks:
                e, V = np.linalg.eigh(whole(np.array([x, y, z]), a, b, m))
                F = V[:, e < 0]
                E += e[e < 0].sum()
                R = F.conj() @ F.T                                            # <c+_i c_j>
                for s in (0, 1):
                    l, r = 2 * np.arange(N) + s, 2 * N + 2 * np.arange(N) + s
                    Xa += R[l[:-1], r[1:]]
                    Xb += R[l[1:], r[:-1]]
    return E / L**3, Xa / L**3, Xb / L**3


def main():
    rng = np.random.default_rng(5)
    N, L = 5, 6
    a, b = rng.uniform(-1, 1, (2, N - 1)), rng.uniform(-1, 1, (2, N - 1))
    grid = sb.waves(L)
    E, Xa, Xb = by_hand(a[0], b[0], L, 0.3)
    E2, X2, Y2, _ = sb.levels(*grid, a[0], b[0], 0.3)
    print(f"plain numbers: energy {E:.9f} and {E2:.9f}, traffic apart by {max(abs(Xa - X2).max(), abs(Xb - Y2).max()):.1e}")
    az, bz = a[0] + 1j * a[1], b[0] + 1j * b[1]
    E, Xa, Xb = by_hand(az, bz, L)
    U, given = 2.0, 0.25
    x = np.concatenate([a[0], b[0], a[1], b[1]])
    E2, g = sb.cost(x, N, U, given, grid, True)
    da, db = (az - given) / U - Xa.conj(), (bz - given) / U - Xb.conj()       # the energy holds - a <left+ right> and its mirror image
    want = 2 * np.concatenate([da.real, db.real, da.imag, db.imag])
    E += (abs(az - given)**2 + abs(bz - given)**2).sum() / U
    print(f"with phases: energy {E:.9f} and {E2:.9f}, slope apart by {abs(g - want).max():.1e}")

    U, given, _, _ = so.fit()
    r = min((r for r in json.load(open(os.path.join(HERE, "out", "open_fit.json"))) if r["N"] == 28), key=lambda r: r["energy"])
    a, b = np.array(r["steps"]).reshape(2, -1)
    _, Xa, Xb = by_hand(a, b, 6)
    _, X2, Y2, _ = sb.levels(*sb.waves(6), a, b)
    _, X3, Y3, _ = sb.levels(*sb.waves(16), a, b)
    print(f"row of 28 at rest: the two codes' traffic apart by {max(abs(Xa - X2).max(), abs(Xb - Y2).max()):.1e} (grid 6); step less given less pull times traffic {max(abs(a - given - U * X3).max(), abs(b - given - U * Y3).max()):.1e} (grid 16)")

    # an arrow d that turns over from voxel to voxel along x, y and z; the even row in the long direction, wave q
    L, M, d = 8, 12, 1e-3
    ks, qs = 2 * np.pi * (np.arange(L) + 0.5) / L, 2 * np.pi * (np.arange(M) + 0.5) / M
    up, tx = np.array([[0, -1j], [1j, 0]]), np.array([[0, 1], [1, 0]], complex)
    gain = 0.0
    H = lambda k, q: np.kron(np.diag([1, -1]), np.tensordot(np.sin(k), SIG, 1)) + (sb.TIE * (1 - np.cos(k)).sum() - sb.REACH * np.cos(q)) * np.kron(tx, np.eye(2))       # noqa: E731
    for x in ks:
        for y in ks:
            for z in ks:
                for q in qs:
                    k = np.array([x, y, z])
                    A, B, V = H(k, q), H(k + np.pi, q), d * np.sin(q) * np.kron(up, np.eye(2))
                    e0 = np.linalg.eigvalsh(A)[:2].sum() + np.linalg.eigvalsh(B)[:2].sum()
                    e1 = np.linalg.eigvalsh(np.block([[A, V], [V.conj().T, B]]))[:4].sum()
                    gain += (e0 - e1) / 2
    gain /= L**3 * M
    f = ss.answer((np.full(3, np.pi), 0.0, L, M))["arrow"]
    print(f"an arrow that turns over at every wall: the levels win {2 * gain / d**2:.6f} d^2/2 worked out whole, {f:.6f} by the formula")


if __name__ == "__main__":
    main()
