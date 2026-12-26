"""When does a port's row make an arrow by itself? Lines Q2263, Q2264 (first half), Q2267, Q2269 to Q2271. An endless even row whose steps answer to their traffic.
  1 the pull at which an arrow sets in, the pull that fits the trial's two steps, and the plain step that then has to be given;
  2 how the electron's weight hangs on that pull;
  3 every rival with a wavelength, across the voxels and along the row: which pattern of steps is answered most strongly;
  4 the same pull on a place's own tie; the pull of light and of color.
A step is a number, a (left n, right n + 1) or b (right n, left n + 1). Four kinds of change: both by as much (plain), against each other (arrow), and the same two
turned a quarter turn, for ties that may carry a phase (phase, shift). The last two, and uneven filling, were NOT in the lines fixed in advance.
Writes out/steps.json."""
import json
import os

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "1")
from multiprocessing import Pool                                                                              # noqa: E402

import numpy as np                                                                                            # noqa: E402
from scipy.optimize import brentq                                                                             # noqa: E402

import sb_row as sb                                                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
S0, D0 = sb.REACH, sb.A - sb.B
Q1 = 2 * np.pi * (np.arange(96) + 0.5) / 96


def thresholds(L):
    S, T, w = sb.waves(L)
    m = lambda f: float(w @ f.mean(axis=1))                                                                   # noqa: E731
    sq, cq, re = np.sin(Q1)**2, np.cos(Q1)**2, T[:, None] - S0 * np.cos(Q1)
    e0, e1 = np.sqrt(S[:, None] + re**2), np.sqrt(S[:, None] + re**2 + D0**2 * sq)
    fit = 1 / (2 * m(sq / e1))
    plain = 2 * m(-re * np.cos(Q1) / e1)
    return dict(arrow=1 / (2 * m(sq / e0)), phase=1 / (2 * m(cq / e0)), plain=1 / (2 * m(cq * S[:, None] / e0**3)), own_phase=1 / m(1 / e0),
                own=1 / m(S[:, None] / e0**3), fit=fit, given=(S0 - fit * plain) / 2, own_shift=fit * m(re / e1), bare=1 / float(w @ (1 / np.sqrt(S + T**2))),
                traffic_strong=plain / 2 + D0 / fit / 2, traffic_weak=plain / 2 - D0 / fit / 2)


def settled(U, given, S, T, w):
    """The even endless row with the least energy: plain sum s, arrow d"""
    def plain(s, d2):
        re = T[:, None] - s * np.cos(Q1)
        return s - 2 * given - U * 2 * float(w @ (-re * np.cos(Q1) / np.sqrt(S[:, None] + re**2 + d2 * np.sin(Q1)**2)).mean(axis=1))

    def arrow(d2):
        s = brentq(plain, 0, 6, args=(d2,))
        re = T[:, None] - s * np.cos(Q1)
        return 1 - 2 * U * float(w @ (np.sin(Q1)**2 / np.sqrt(S[:, None] + re**2 + d2 * np.sin(Q1)**2)).mean(axis=1)), s

    if arrow(0)[0] >= 0:
        return arrow(0)[1], 0.0
    d2 = brentq(lambda x: arrow(x)[0], 0, 9)
    return arrow(d2)[1], float(np.sqrt(d2))


def answer(job):
    """The answer of the plain row to a change of its steps with a given wavelength across the voxels (Q) and along the row (P); shares of the 4 kinds"""
    Q, P, L, M = job
    k = 2 * np.pi * (np.arange(L) + 0.5) / L
    q = 2 * np.pi * (np.arange(M) + 0.5) / M
    kx, ky, kz = np.meshgrid(k, k, k, indexing="ij")
    s = [np.sin(x)[..., None] for x in (kx, ky, kz)]
    s2 = [np.sin(x + y)[..., None] for x, y in zip((kx, ky, kz), Q)]
    T = sb.TIE * sum(1 - np.cos(x) for x in (kx, ky, kz))[..., None]
    T2 = sb.TIE * sum(1 - np.cos(x + y) for x, y in zip((kx, ky, kz), Q))[..., None]
    v, v2 = T - S0 * np.cos(q), T2 - S0 * np.cos(q + P)
    e, e2 = np.sqrt(sum(x**2 for x in s) + v**2), np.sqrt(sum(x**2 for x in s2) + v2**2)
    ss, vv = sum(x * y for x, y in zip(s, s2)) / (e * e2), v * v2 / (e * e2)
    Fx, Fy = 2 * (1 - vv + ss) / (e + e2), 2 * (1 + vv + ss) / (e + e2)
    c, z = np.cos(q + P / 2), np.sin(q + P / 2)
    X = [[(Fx * c * c).mean(), -(Fx * c * z).mean()], [-(Fx * c * z).mean(), (Fx * z * z).mean()]]            # plain, shift
    Y = [[(Fy * z * z).mean(), (Fy * c * z).mean()], [(Fy * c * z).mean(), (Fy * c * c).mean()]]              # arrow, phase
    # a rival of another sort, if the pull is a push between the waves of neighboring places: more left waves here, more right ones there
    uneven, crowd = (2 * (1 - ss + vv) / (e + e2)).mean(), (2 * (1 - ss - vv) / (e + e2)).mean()
    return dict(Q=[float(x / np.pi) for x in Q], P=float(P / np.pi), uneven=float(uneven), crowd=float(crowd), plain=float(X[0][0]), shift=float(X[1][1]), arrow=float(Y[0][0]), phase=float(Y[1][1]),
                mixed=float(np.linalg.eigvalsh(Y)[-1]), mixed_plain=float(np.linalg.eigvalsh(X)[-1]))


def main():
    out = {"grids": {L: thresholds(L) for L in (16, 24, 32, 48)}}
    g = out["grids"][48]
    for L, x in out["grids"].items():
        print(f"grid {L}: arrow from a pull of {x['arrow']:.4f} beats, phase {x['phase']:.4f}, plain {x['plain']:.3f}; the trial's steps fit {x['fit']:.4f} "
              f"(x{x['fit'] / x['arrow']:.4f}) with {x['given']:.4f} given to every step; bare port {x['bare']:.4f}; own tie moves by {x['own_shift']:.3f}, reach {S0:.3f}")
    print(f"traffic of the strong and the weak step {g['traffic_strong']:.4f}, {g['traffic_weak']:.4f}")

    S, T, w = sb.waves(24)
    U0, a0 = out["grids"][24]["fit"], out["grids"][24]["given"]
    out["weight"] = []
    for x in (0.97, 0.98, 0.985, 0.99, 0.995, 1.0, 1.005, 1.01, 1.02, 1.05, 1.1, 1.2):
        s, d = settled(x * U0, a0, S, T, w)
        a, b = (s + d) / 2, (s - d) / 2
        leak = 10 * np.log10(a / abs(b)) if d else 0.0
        out["weight"].append(dict(pull=x, strong=a, weak=b, dB_a_place=float(leak), dB_28=float(28 * leak)))
        print(f"pull x{x:5.3f}: steps {a:.4f} and {b:.4f}, {leak:5.2f} dB a place, {28 * leak:6.1f} dB over 28")

    grid = sorted({tuple(sorted(Q)) for Q in np.ndindex(5, 5, 5)})                                            # eighths of a turn, one of each kind
    jobs = [(np.array(Q) * 2 * np.pi / 8, 0.0, 16, 24) for Q in grid]
    jobs += [(np.zeros(3), 2 * np.pi * p / 24, 16, 24) for p in range(1, 13)]
    jobs += [(np.array(Q) * 2 * np.pi / 8, P, 16, 24) for Q in grid[1:] for P in (np.pi, 2 * np.pi / 3, np.pi / 2)]
    with Pool(4) as p:
        r = p.map(answer, jobs, chunksize=2)
    out["answers"] = r
    even = r[0]
    print("\nanswer of the even row: " + ", ".join(f"{k} {even[k]:.4f}" for k in ("arrow", "phase", "plain", "shift")))
    for kind in ("arrow", "phase", "plain", "shift", "mixed", "mixed_plain"):
        top = sorted(r, key=lambda x: -x[kind])[:3]
        print(f"  {kind:11s} strongest at", "; ".join(f"Q/pi {x['Q']}, P/pi {x['P']:.3f}: {x[kind]:.4f} (pull {1 / x[kind]:.4f})" for x in top))
    # by a push V between a wave and those of the other hand at the next places, a step's pull is V / 2; unevenness is pushed by V itself
    top = max((x for x in r if x["P"] == 0), key=lambda x: x["uneven"])
    out["uneven"] = dict(Q=top["Q"], push=1 / top["uneven"], arrow_push=2 / even["arrow"], phase_push=2 / even["phase"])
    print(f"\nif the pull is a push between neighboring places: uneven filling from a push of {1 / top['uneven']:.3f} beats at Q/pi {top['Q']}; the arrow needs {2 / even['arrow']:.3f}, the phase {2 / even['phase']:.3f}")
    json.dump(out, open(os.path.join(HERE, "out", "steps.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
