"""Does the trembling of the known forces give quark and electron unlike top speeds behind the same barrier? To first order in its strength, with every
wave of light moving at its own beat. Added after the lines were fixed; it tests what the mean weakening of a crossing says in br_net.py, `weaker`.

One side of the row with its light half at the outer end, a small wave number k along u, energy E = v k. To first order the energy changes by
  sum over q, over light's waves (beat w) and over all levels n at k + q of  |<n|J|k>|^2 / (2 W w)  times 1 / (E - E_n - w) for empty n and 1 / (E - E_n + w) for filled n,
  + sum over q of  V(q) / 2  <k| sgn H(k + q) |k>                          the still push between charges,
  - sum over ports of  <A^2> / 2  <k| T e^(ikR) + its turn |k>             crossings blurred by the angle's jitter,
as in ../openlanes/ol_loop.py, where the same is done for the joint of two halves at rest. The change over k is the change of the top speed. Light is as
fast as the electron. At k = 0 the change has to be nought, since a hand forbids it, and is checked. In endless space with no net all of it would be
nought as well: with equal speeds no kind of particle is slowed by light's jitter. What is left is the net's doing.
Near q = 0 the sum hangs on how the wave numbers lie round it. The net allows one top speed for all directions only, and that part is the mean over three
ways at right angles to each other.

br_speed.py MORE S R TIED N M      strength one, M wave numbers a side.     Writes out/speed_MORE_S_M.json. MORE as in br_loads.py, or `trial`."""
import json, math, os, sys, time
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "openlanes")]
from br_jitter import HALVES                                 # noqa: E402
from br_loads import inside                                  # noqa: E402
from oh_load import B, parts                                 # noqa: E402
from ol_draws import UNIT                                    # noqa: E402
from ol_lanes import R, ring                                 # noqa: E402

E = 1e-3                                                     # the small wave number
WAYS = np.eye(3)


def at(T, k):
    ph = np.exp(1j * R @ k)
    return T[0] + np.tensordot(ph, T[1:5], 1) + np.tensordot(ph.conj(), T[5:], 1)


def light(T, k):
    """The light half at the outer end with energy + v k, and that energy."""
    e, V = np.linalg.eigh(at(T, k))
    four = V[:, np.argsort(abs(e))[:4]]
    place = np.repeat(np.arange(len(e) // 8), 8)
    _, U = np.linalg.eigh(four.conj().T @ (place[:, None] * four))
    outer = four @ U[:, :2]
    x, W = np.linalg.eigh(outer.conj().T @ at(T, k) @ outer)
    return outer @ W[:, 1], float(x[1])


def part(job):
    q, T, ks, c = job
    w2, U = np.linalg.eigh(ring(q).conj().T @ ring(q))
    store = 1 / UNIT / (c / 2.309349757076708)
    s = np.exp(1j * R @ q).sum()
    L = np.linalg.inv(np.array([[4, -s], [-s.conjugate(), 4]])) / store
    n = len(T[0]) // 8
    two, out = [np.tile(np.repeat(x, 4), n) for x in ([1, 0], [0, 1])], np.zeros((len(ks), 3))
    for j, (k, psi, energy) in enumerate(ks):
        e, V = np.linalg.eigh(at(T, k + q))
        a, b = np.exp(1j * R @ k), np.exp(-1j * R @ (k + q))
        J = V.conj().T @ np.array([1j * a[i] * (T[1 + i] @ psi) - 1j * b[i] * (T[5 + i] @ psi) for i in range(4)]).T      # level, port
        for m in range(4):
            if w2[m] > 1e-9 * w2[-1]:
                beat = c / 2.309349757076708 * math.sqrt(w2[m])
                f = 1 / (2 * store * beat)
                x = abs(J @ U[:, m]) ** 2
                out[j, 0] += f * float(np.sum(x / (energy - e - np.sign(e) * beat)))
                out[j, 2] -= f / 2 * sum(abs(U[i, m]) ** 2 * 2 * float(np.real(a[i] * np.vdot(psi, T[1 + i] @ psi))) for i in range(4))
        sgn = [V.conj().T @ (t * psi) for t in two]
        out[j, 1] = float(np.real(sum(L[x, y] / 2 * np.vdot(sgn[x], np.sign(e) * sgn[y]) for x in range(2) for y in range(2))))
    return out


if __name__ == "__main__":
    more, s, r, tied, N, M, start = sys.argv[1], *map(float, sys.argv[2:5]), int(sys.argv[5]), int(sys.argv[6]), time.time()
    T = parts(N, gap=False, **{k: x for k, x in inside(s, r, tied, more).items() if k != "j"})
    c = 4 * tied / 3
    ks = [(x * u, *light(T, x * u)) for u in WAYS for x in (E, 1e-6)]
    g = (np.arange(M) + .5) / M
    qs = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3) @ B
    with Pool(4) as pool:
        x = sum(pool.imap_unordered(part, [(q, T, ks, c) for q in qs], chunksize=8)) / M ** 3
    change = (x[::2] - x[1::2]) / (E - 1e-6) / c
    out = {"row": inside(s, r, tied, more), "top speed": [k[2] / E for k in ks[::2]], "at rest, has to be nought": float(np.max(abs(x[1::2].sum(1)))),
           "change of the top speed over itself, for strength one": dict(zip(("waves of light", "still push", "blur"), change.mean(0).tolist())) | {"together": float(change.sum(1).mean()), "along three ways": change.sum(1).tolist()},
           "for each half": {k: float(change.sum(1).mean() * a) for k, a in HALVES.items()}, "seconds": round(time.time() - start, 1)}
    out["left quark against left electron"] = out["for each half"]["left quark"] - out["for each half"]["left electron"]
    print(more, s, M, json.dumps({k: v for k, v in out.items() if k != "row"}))
    json.dump(out, open(os.path.join(HERE, "out", f"speed_{more}_{sys.argv[2]}_{M}.json"), "w"), indent=1)
