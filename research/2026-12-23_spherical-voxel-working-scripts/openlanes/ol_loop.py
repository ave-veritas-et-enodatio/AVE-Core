"""What light's own jitter does to the loss over a row: to first order in its strength, with every wave of light moving at its own beat. Added after line
Q934 was worked, because there a jitter that stands still opened a second way through the row.

One side of the row, N places deep, waves at rest. o and i are the light half at its outer end and the twin at its inner end. Without light they are
joined by m = <o| H |i>, less by a fixed factor for each place. With light there is besides, to first order,
  - sum over q, over light's two waves and over all levels n of the row at q of  <o|J*|n><n|J|i> sgn(E_n) / (2 W w (w + |E_n|)),     a wave of light sent out and taken back,
  + sum over q of  V(q) / 2  <o| sgn H(q) |i>,                                                                                       the still push between charges,
  - sum over ports of  <A^2> / 2  <o| T + T* |i>,                                                                                    crossings blurred by the angle's jitter,
with w light's beat, W the line's store and V = 1 / (W L(q)), L the net's difference matrix. A jitter that stands still has E_n in place of
sgn(E_n) (w + |E_n|) and no still push; it is what the draws of ol_draws.py should give on the mean, and is held against them here.
Light's line is a plain four-port net, as fast as the electron, of one strength for all depths (open lanes).

loop S R TIED N [M]     strength one; M wave numbers a side.
fall S R TIED [M]       the same for N = 3 to 12, and the least loss for each place that a wave of any wave number has in the row at rest energy nought.
miss S R TIED [M]       what the jitter adds to the miss between store and crossing at a voxel: with an odd number of places the joint is nought but for
                        the miss, so the light's joint over the joint's slope with the store. And how much miss the row can take: 2 (a b)^(1/2) for the full
                        loss, a + b for a light half at all, with a and b its two steps.
mean A COUNT N [S R TIED]   the still jitter a second way: the joint in COUNT draws of ol_draws.py on 54 voxels, strength A, its mean over the draws and its spread,
                        against the first order summed over the wave numbers of that closed net.
Writes out/loop_<...>.json."""
import json, math, os, sys, time
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "ohms")]
from oh_load import B, parts, scaled                         # noqa: E402
from ol_draws import UNIT                                    # noqa: E402
from ol_lanes import R, ring                                 # noqa: E402


def halves(T, N):
    """The outer and the inner wave at rest, two spins each, made to have one and the same joint for both spins; and that joint. With an odd number of
    places there is no joint, and what the store would join takes its place."""
    e, V = np.linalg.eigh(np.tensordot(np.ones(9), T, 1))
    four = V[:, np.argsort(abs(e))[:4]]
    _, U = np.linalg.eigh(four.conj().T @ (np.repeat(np.arange(N), 8)[:, None] * four))
    P = four @ U
    J = P[:, :2].conj().T @ np.tensordot(np.ones(9), T, 1) @ P[:, 2:]
    joint = float(np.linalg.svd(J)[1].mean())
    if N % 2:
        J = P[:, :2].conj().T @ (np.tile([1, 1, -1, -1], 2 * N)[:, None] * P[:, 2:])
    u, _, w = np.linalg.svd(J)
    return P[:, :2] @ u @ w, P[:, 2:], joint


def part(job):
    """What one wave number adds, for strength one: moving waves, still push, the same waves standing still, and the blur."""
    q, T, o, i, c = job
    ph = np.exp(1j * R @ q)
    H = T[0] + np.tensordot(ph, T[1:5], 1) + np.tensordot(ph.conj(), T[5:], 1)
    e, V = np.linalg.eigh(H)
    J = np.array([1j * T[1 + a] - 1j * T[5 + a] * ph[a].conj() for a in range(4)])          # from rest to q
    Ji, Jo = V.conj().T @ (J @ i), V.conj().T @ (J @ o)                                  # port, level, spin
    w2, U = np.linalg.eigh(ring(q).conj().T @ ring(q))
    r, z = c / 2.309349757076708, 1 / UNIT
    store, out = z / r, np.zeros(4, complex)
    for a in range(4):
        if w2[a] > 1e-9 * w2[-1]:
            beat = r * math.sqrt(w2[a])
            # an angle A = sum of U_a x_a with <x_a x_a*> = 1 / (2 store beat)
            ji, jo = np.tensordot(U[:, a], Ji, 1), np.tensordot(U[:, a], Jo, 1)
            f = 1 / (2 * store * beat)
            out[3] -= f / 2 * sum(abs(U[k, a]) ** 2 * np.trace(o.conj().T @ (T[1 + k] + T[5 + k]) @ i) / 2 for k in range(4))
            out[0] -= f * np.trace(jo.conj().T @ (np.sign(e) / (beat + abs(e)) * ji.T).T) / 2
            out[2] -= f * np.trace(jo.conj().T @ (ji.T / e).T) / 2
    s = ph.sum()
    L = np.linalg.inv(np.array([[4, -s], [-s.conjugate(), 4]])) / store                     # voltage of a charge on either voxel of a cell
    n, two = len(T[0]) // 8, [np.tile(np.repeat([1, 0], 4), len(T[0]) // 8), np.tile(np.repeat([0, 1], 4), len(T[0]) // 8)]
    S = (V * np.sign(e)) @ V.conj().T
    for a in range(2):
        for b in range(2):
            out[1] += L[a, b] / 2 * np.trace((two[a][:, None] * o).conj().T @ S @ (two[b][:, None] * i)) / 2
    return out


def loop(kw, N, M=8, c=None, closed=False):
    T = parts(N, gap=False, **{k: x for k, x in kw.items() if k != "j"})
    o, i, m = halves(T, N)
    g = np.arange(M) / M if closed else (np.arange(M) + .5) / M
    qs = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3)
    qs = [q @ B for q in qs if np.any(q)]
    with Pool(4) as p:
        s = sum(p.imap_unordered(part, [(q, T, o, i, c or 4 / 3 * kw.get("tied", 1.)) for q in qs], chunksize=8)) / M ** 3
    return {"joint without light": m, "waves of light": s[0].real, "still push": s[1].real, "blur": s[3].real, "together": (s[0] + s[1] + s[3]).real, "standing still, with the blur": (s[2] + s[3]).real, "crooked part": float(np.max(abs(s.imag)))}


def drawn(job):
    """The joint between the two halves in one draw, as the part that is alike for both spins and the three that are not."""
    import ol_draws
    a, seed, N, kw = job
    L = 3
    ol_draws.ROW = kw
    angles, net = ol_draws.angles, ol_draws.net
    o, i, _ = halves(parts(N, gap=False, **kw), N)
    P = np.tile(np.hstack([o, i]), (L ** 3, 1)) / L ** 1.5
    J = np.linalg.inv(P.conj().T @ np.linalg.solve(net(L, N, angles(L, a, np.random.default_rng([935, seed]))), P))[:2, 2:]
    return [np.trace(J) / 2, (J[0, 1] + J[1, 0]) / 2, (J[0, 1] - J[1, 0]) / 2, (J[0, 0] - J[1, 1]) / 2]


def least(kw, M=16):
    """The least loss for each place in the row, over all wave numbers: how fast a level nought falls off in an endless row."""
    from oh_load import endless
    t = np.array([0., 2 * math.pi / 3, -2 * math.pi / 3])
    E = endless(t, **{k: x for k, x in kw.items() if k != "j"}).swapaxes(0, 1)
    mid = E.mean(0)                                          # T(t) = mid + up e^(it) + down e^(-it)
    up, down = [np.tensordot(np.exp(-1j * s * t), E, (0, 0)) / 3 for s in (1, -1)]
    g = (np.arange(M) + .5) / M
    best = []
    for q in np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3) @ B:
        ph = np.concatenate([[1], np.exp(1j * R @ q), np.exp(-1j * R @ q)])
        a, u, d = [np.tensordot(ph, x, 1) for x in (mid, up, down)]
        # (d + a x + u x^2) v = 0 with x = e^(it)
        from scipy.linalg import eig
        Z, I = np.zeros((8, 8)), np.eye(8)
        x = eig(np.block([[Z, I], [-d, -a]]), np.block([[I, Z], [Z, u]]), right=False)
        x = abs(x[np.isfinite(x) & (abs(x) > 1e-12)])
        best.append(float(np.min(abs(np.log(x)))))
    b = np.array(best)
    return {"least": float(b.min()), "a tenth of the wave numbers under": float(np.quantile(b, .1)), "middle": float(np.median(b))}


if __name__ == "__main__":
    task, start = sys.argv[1], time.time()
    if task == "mean":
        a, count, N = float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        kw = {k: x for k, x in scaled(float(sys.argv[5]), float(sys.argv[6]), "wound", float(sys.argv[7])).items() if k != "j"} if len(sys.argv) > 5 else {}
        r = loop(kw, N, 3, closed=True)
        with Pool(4) as p:
            J = np.array(p.map(drawn, [(a, x, N, kw) for x in range(count)], chunksize=1 if N > 10 else 4))
        out = {"without light": r["joint without light"], "first order": r["joint without light"] + a * r["standing still, with the blur"], "mean over the draws": float(J[:, 0].mean().real),
               "its error": float(J[:, 0].real.std() / count ** .5), "size in one draw": float(np.sqrt(np.mean(abs(J) ** 2, 0).sum()))}
    else:
        s, ratio, x = map(float, sys.argv[2:5])
        kw = scaled(s, ratio, "wound", x)
        if task == "miss":
            out, d, M = {}, 1e-5, int(sys.argv[5]) if len(sys.argv) > 5 else 6
            for N in (5, 7):
                T = parts(N, gap=False, **{k: y for k, y in kw.items() if k != "j"})
                o, i, _ = halves(T, N)
                slope = np.trace(o.conj().T @ np.kron(np.eye(2 * N), np.diag([1, 1, -1, -1])) @ i) / 2
                r = loop(kw, N, M)
                out[f"N = {N}"] = {k: r[k] / slope.real for k in ("waves of light", "still push", "blur", "together", "standing still, with the blur")}
            a, b = .9 * s * ratio / (1 + ratio), .9 * s / (1 + ratio)
            out |= {"most for the full loss": 2 * math.sqrt(a * b), "most for a light half": a + b}
            print("_".join(sys.argv[1:]), json.dumps(out))
            json.dump(out, open(os.path.join(HERE, "out", "loop_" + "_".join(sys.argv[1:]) + ".json"), "w"), indent=1)
            sys.exit()
        if task == "loop":
            out = loop(kw, int(sys.argv[5]), int(sys.argv[6]) if len(sys.argv) > 6 else 8)
        else:
            out = {"least loss for each place": least(kw)} | {f"N = {N}": loop(kw, N, int(sys.argv[5]) if len(sys.argv) > 5 else 6) for N in range(3, 13)}
    out["seconds"] = round(time.time() - start, 1)
    print("_".join(sys.argv[1:]), json.dumps(out))
    json.dump(out, open(os.path.join(HERE, "out", "loop_" + "_".join(sys.argv[1:]) + ".json"), "w"), indent=1)
