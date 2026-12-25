"""Can a push of light's kind that takes both halves alike make a weight fall on the way out? Line Q924.

Two waves of different kinds but like charges, a and b, on the four-port net of ../ohms/oh_load.py, one place at each voxel, in one and the same
random steady field: a phase on every port (light's kind) or a two-by-two unitary matrix (the weak force's kind). A pair, a and the hole of b, is
set down at one voxel and asked for at another, x. With S(x, y) = <x| 1/(iw + H) |y> the answer of a pair joined with the matrix M is
  A_M(x) = -Tr[M S(x, 0) M S(0, x)].
M = 1 is the charge, which is kept. M = Y, the matrix of the two-part wave that turns H over, is what the weight's joint Z becomes when the hand of one
of the two is turned, so for long waves it answers as the weight does. The hole's answer S(0, x) is worked by itself here, and not taken from S(x, 0).
The same is done for steps of imaginary time instead of beats. Constant phases on all ports keep the levels off nought.

ru_fields.py KIND WIDTH FIRST COUNT   KIND: phase or matrix. WIDTH: phases drawn evenly from -WIDTH pi to WIDTH pi, or for matrices the angle of the
turn drawn so. Writes out/fields_KIND_WIDTH_FIRST.json."""
import json, math, os, sys, time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "ohms")]
from oh_load import CELL, E4, I2, SG, Z, hop                 # noqa: E402

Y2 = np.array([[0, -1j], [1j, 0]])
L, BEATS, TIMES = 4, (.1, .3, 1., 3.), (.5, 1., 2., 4.)


def net(kind, width, rng):
    """H on L^3 cells of two voxels, with a field on every port. Order of the indices: cell, voxel of the cell, two parts, spin, and color."""
    n = 1 if kind == "phase" else 2
    size, block = 2 * L ** 3, 4 * n
    H = np.zeros((size * block, size * block), complex)
    store = np.kron(4 * np.kron(Z, I2), np.eye(n))
    for s in range(size):
        H[s * block:(s + 1) * block, s * block:(s + 1) * block] = store
    for c in np.ndindex(L, L, L):
        a = 2 * np.ravel_multi_index(c, (L,) * 3)
        for i in range(4):
            to = np.array(c)
            if i:
                to[i - 1] = (to[i - 1] - 1) % L              # port i leads to the second voxel of the cell one edge back
            b = 2 * np.ravel_multi_index(tuple(to), (L,) * 3) + 1
            if kind == "phase":
                U = np.array([[np.exp(1j * math.pi * width * rng.uniform(-1, 1))]])
            else:
                axis = rng.normal(size=3)
                turn = math.pi * width * rng.uniform(-1, 1)
                U = math.cos(turn) * np.eye(2) + 1j * math.sin(turn) * np.tensordot(axis / np.linalg.norm(axis), SG, 1)
            M = np.kron(hop(E4[i]), U) * np.exp(1j * math.pi / L * (i - 1.5) / 2)
            H[a * block:(a + 1) * block, b * block:(b + 1) * block] = M
            H[b * block:(b + 1) * block, a * block:(a + 1) * block] = M.conj().T
    return H, block


def far():
    """Shortest way from voxel 0 to every voxel round the closed net, in port lengths."""
    out = np.zeros(2 * L ** 3)
    for c in np.ndindex(L, L, L):
        for s in (0, 1):
            x = np.array(c) @ CELL + s * E4[0]
            out[2 * np.ravel_multi_index(c, (L,) * 3) + s] = min(np.linalg.norm(x + L * np.array(w) @ CELL) for w in np.ndindex(3, 3, 3) for w in [np.array(w) - 1])
    return out


def answers(H, block):
    """The two answers at every voxel, for each beat and each time."""
    e, V = np.linalg.eigh(H)
    size, n = len(H) // block, block // 4
    Y = np.kron(np.kron(Y2, I2), np.eye(n))
    turned = float(np.max(abs(np.kron(np.eye(size), Y) @ H @ np.kron(np.eye(size), Y) + H)))
    out = []
    def both(there, back):
        """there = S(x, 0) as size x block x block, back = S(0, x)."""
        P = -np.einsum("ij,xjk,kl,xli->x", Y, there, Y, back)
        J = -np.einsum("xij,xji->x", there, back)
        return P, J
    V0 = V[:block]
    for w in BEATS:
        f = 1 / (1j * w + e)
        there, back = (V * f) @ V0.conj().T, (V0 * f) @ V.conj().T
        out.append(both(there.reshape(size, block, block), back.reshape(block, size, block).transpose(1, 0, 2)))
    for t in TIMES:
        up, down = np.where(e > 0, np.exp(-abs(e) * t), 0), -np.where(e < 0, np.exp(-abs(e) * t), 0)
        there, back = (V * up) @ V0.conj().T, (V0 * down) @ V.conj().T
        out.append(both(there.reshape(size, block, block), back.reshape(block, size, block).transpose(1, 0, 2)))
    return np.array(out), turned, float(np.min(abs(e)))


if __name__ == "__main__":
    kind, width, first, count = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    start, way = time.time(), far()
    ends = way > way.max() - 1e-6
    rows, least, crooked = [], math.inf, 0.
    for seed in range(first, first + count):
        H, block = net(kind, width, np.random.default_rng([922, seed]))
        A, turned, gap = answers(H, block)
        P, J = A[:, 0].real, abs(A[:, 1])
        crooked = max(crooked, turned, float(np.max(abs(A[:, 0].imag) / np.max(abs(A[:, 0].real)))))
        least = min(least, float(np.min(P - J) / 1.), )
        rows.append({"smallest P over |J|": float(np.min(P / np.maximum(J, 1e-300))), "smallest P less |J|, over P": float(np.min((P - J) / P)), "at the farthest place": (P[:, ends].sum(1) / J[:, ends].sum(1)).tolist(),
                     "level nearest nought": gap})
    out = {"kind": kind, "width": width, "fields": count, "voxels": 2 * L ** 3, "farthest place, port lengths": float(way.max()), "places so far": int(ends.sum()),
           "hand matrix off by": crooked, "smallest P over |J| of all": min(r["smallest P over |J|"] for r in rows), "smallest (P - |J|) / P of all": min(r["smallest P less |J|, over P"] for r in rows),
           "P over |J| at the farthest place, mean over the fields, for the four beats and the four times": np.mean([r["at the farthest place"] for r in rows], 0).tolist(), "rows": rows, "seconds": round(time.time() - start, 1)}
    print({k: v for k, v in out.items() if k != "rows"})
    json.dump(out, open(os.path.join(HERE, "out", f"fields_{kind}_{width:g}_{first}.json"), "w"), indent=1, default=float)
