"""What light's jitter does to the balance at a voxel and to the loss over a row, when light's line is nothing but the waves themselves. Added after.

ol_loop.py takes a plain line, with one store and one stiffness for all wave numbers. A line made of the row's own waves is softer at short waves and at fast
beats. Here its answer is K(q, iw) of ol_lanes.py at every beat w, for one wave of charge one at one depth, and the angles jitter with
  D(q, iw) = a W / K(q, iw),       a the strength of the force on one net for long waves, W what one wave adds to one over the strength for long waves.
At beats far above every pair's, K is just what the crossings gain at a contact. That part of D is the lane's own state, one quarter one line one way, one half
none, one quarter the other way. It makes every crossing weaker by one and the same factor and is in the hop already, so it is left out of the blur.
To first order the joint between the two light halves o and i of one side of the row at rest changes by the mean over q and the sum over beats of
  - D'_ba <o|J_a* H/(H^2 + w^2) J_b|i>  -  1/2 D'_aa <o|T_a + T_a*|i>  +  w^2 X_ba <o|r_a H/(H^2 + w^2) r_b|i>,       H = H(q),
the last two less what they are far above. The last one is the push between charges, r_a the voxels of one kind and X = (g* K g)^-1 on the angles g that
are no field; D' = D - g X g*.
With an odd number of places the joint is nought but for a miss between store and crossing, so there the change over the joint's slope with the store is the
shift of the balance. With an even number, the change over the joint itself is what the loss gives up.

loads S R TIED N [MORE] [M P]     out/loads_<...>.json, both for strength one.
check S R TIED N                  the same sum with the plain line in place of K, against ol_loop.py."""
import json, math, os, sys, time
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "ohms")]
from oh_load import at, parts, scaled                        # noqa: E402
from ol_draws import UNIT                                    # noqa: E402
from ol_lanes import R as CELLS, Row, half, ring             # noqa: E402
from ol_loop import halves                                   # noqa: E402

x, g = np.polynomial.legendre.leggauss(28)
BEAT, STEP = 3 * (1 + x) / (1 - x), 6 * g / (1 - x) ** 2 / (2 * math.pi) * 2             # both signs of w count alike


def answer(row, q):
    """K(q, iw) for all beats, for one wave of charge one at one depth; the field has no step in depth (p = 0)."""
    roll = lambda a: np.roll(a, (-q[0], -q[1], -q[2]), (0, 1, 2))
    a = 1 + 2 * row.ports * np.cos(row.t)
    one, two = np.einsum("xyzi,t->xyzti", row.step, a), np.einsum("xyzi,t->xyzti", roll(row.step).conj(), a)
    K = np.zeros((len(BEAT), 4, 4), complex) + np.diag(-row.C)
    for first, here, there, low, high in ((True, row.F, roll(row.E), row.v, roll(row.c)), (False, row.E, roll(row.F), roll(row.v), row.c)):
        up = there[..., :4, :].conj().swapaxes(-1, -2)[..., None, :, :] @ row.h @ here[..., 4:, :][..., None, :, :]
        dn = there[..., 4:, :].conj().swapaxes(-1, -2)[..., None, :, :] @ row.h.conj().swapaxes(-1, -2) @ here[..., :4, :][..., None, :, :]
        m = np.moveaxis(1j * (one[..., None, None] * up - two[..., None, None] * dn), -3, 0).reshape(4, -1)
        d = (high[..., :, None] - low[..., None, :] if first else high[..., None, :] - low[..., :, None]).ravel()
        for w in range(len(BEAT)):
            K[w] -= (m.conj() * (d / (d * d + BEAT[w] ** 2))) @ m.T / (row.M ** 3 * row.P)
    return K


def one(job):
    q, n = job
    K = answer(ROW, q) if not PLAIN else None
    k = ROW.q(q)
    ph = np.exp(1j * CELLS @ k)
    H = T[0] + np.tensordot(ph, T[1:5], 1) + np.tensordot(ph.conj(), T[5:], 1)
    e, V = np.linalg.eigh(H)
    J = np.array([1j * T[1 + a] - 1j * T[5 + a] * ph[a].conj() for a in range(4)])
    Ji, Jo = V.conj().T @ (J @ I), V.conj().T @ (J @ O)
    turn = np.array([np.trace(O.conj().T @ (T[1 + a] + T[5 + a]) @ I) / 2 for a in range(4)])
    far = np.zeros(4) if PLAIN else 1 / -ROW.C
    kinds = [np.tile(np.repeat(x, 4), len(H) // 8)[:, None] for x in ([1, 0], [0, 1])]
    Ri, Ro, G = [V.conj().T @ (x * I) for x in kinds], [V.conj().T @ (x * O) for x in kinds], np.stack([np.ones(4), -ph], 1)
    Xf = np.zeros((2, 2)) if PLAIN else np.linalg.inv(G.conj().T @ np.diag(1 / far) @ G)
    far = far - np.diag(G @ Xf @ G.conj().T).real
    assert np.max(abs(np.tensordot(G[:, 0], J, 1) - 1j * (kinds[0] * (T.sum(0)) - H * kinds[0].T))) < 1e-10
    out = np.zeros(3, complex)
    for w, s in zip(BEAT, STEP):
        if PLAIN:
            r, z = PLAIN / 2.309349757076708, 1 / UNIT
            Kw = z / r * (w * w * np.eye(4) + r * r * ring(k).conj().T @ ring(k))
        else:
            Kw = K[list(BEAT).index(w)]
        X = np.linalg.inv(G.conj().T @ Kw @ G)
        D = np.linalg.inv(Kw) - G @ X @ G.conj().T
        # <A_a A_b*> = D_ab, and the sum over both signs of the beat leaves E / (E^2 + w^2) of the level's answer
        out[0] -= s * np.einsum("ab,anu,n,bnu->", D.conj(), Jo.conj(), e / (e * e + w * w), Ji) / 2
        out[1] -= s / 2 * np.sum((np.diag(D).real - far) * turn)
        out[2] += s * sum(np.sum(Ro[a].conj() * (X[b, a] * w * w * e / (e * e + w * w) - Xf[b, a] * e)[:, None] * Ri[b]) for a in range(2) for b in range(2)) / 2
    return n * out


def _start(M, P, kw, N, plain):
    global ROW, T, O, I, PLAIN
    ROW, PLAIN = Row(M, P, kw), plain
    T = parts(N, gap=False, **kw)
    O, I, _ = halves(T, N)


def run(kw, N, M=6, P=6, plain=None):
    with Pool(4, _start, (M, P, kw, N, plain)) as p:
        s = sum(p.map(one, list(half(M).items()), chunksize=2)) / M ** 3
    Q = parts(N, gap=False, **kw)
    o, i, m = halves(Q, N)
    slope = (np.trace(o.conj().T @ np.kron(np.eye(2 * N), np.diag([1, 1, -1, -1])) @ i) / 2).real
    return {"joint without light": m, "slope with the store": slope, "carried": s[0].real, "blur": s[1].real, "push": s[2].real, "together": s.sum().real, "crooked part": float(np.max(abs(s.imag)))}


if __name__ == "__main__":
    task, start = sys.argv[1], time.time()
    s, ratio, tied, N = float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
    more = "ports" if "ports" in sys.argv else "wound"
    kw = {k: y for k, y in scaled(s, ratio, more, tied).items() if k != "j"}
    size = [int(a) for a in sys.argv[6:] if a.isdigit()] or [6, 6]
    out = run(kw, N, *size, plain=4 / 3 * tied if task == "check" else None)
    if task == "loads":                                      # to strength one for long waves
        rows = json.load(open(os.path.join(HERE, "out", f"rows_{sys.argv[2]}_{more}.json")))["found"] if os.path.exists(os.path.join(HERE, "out", f"rows_{sys.argv[2]}_{more}.json")) else None
        if rows and abs(rows["R"] / ratio - 1) < .01:
            W = (rows["one"]["electric"] * rows["one"]["magnetic"]) ** .5
        else:
            from oh_load import bare
            w = bare(**kw)
            W = (w["electric"] * w["magnetic"]) ** .5
        out = {k: v * W if k in ("carried", "blur", "push", "together", "crooked part") else v for k, v in out.items()} | {"one wave's load": W}
    out |= {"shift of the balance": out["together"] / out["slope with the store"]} if N % 2 else {"over the joint": out["together"] / out["joint without light"]}
    out["seconds"] = round(time.time() - start, 1)
    print("_".join(sys.argv[1:]), json.dumps(out))
    json.dump(out, open(os.path.join(HERE, "out", "_".join([task if task == "loads" else "loads_check"] + sys.argv[2:]) + ".json"), "w"), indent=1)
