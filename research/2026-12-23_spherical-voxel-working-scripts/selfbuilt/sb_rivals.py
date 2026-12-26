"""Which pattern of steps lies lowest? Line Q2264. An endless row whose steps answer to their traffic, free to repeat after 1, 2, 3 or 4 places, going downhill
from random starts at the pull that fits the trial. First with steps that are plain numbers (as in a carbon chain, where a step is a distance), then, NOT fixed in
advance, with steps that may carry a phase (as a tie by swapping waves, or a coat, would), and again with every place's own tie held at another value (python3
sb_rivals.py -0.7 ...; 0 for the trial). The pull and the given step are fitted anew each time, so that the arrow row at rest is the trial's.
Writes out/rivals.json."""
import json
import os
import sys

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "1")
from multiprocessing import Pool                                                                              # noqa: E402

import numpy as np                                                                                            # noqa: E402
from scipy.optimize import minimize                                                                           # noqa: E402

import sb_row as sb                                                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
PLACES = 48


def fitted(m, L=16):
    """The pull and the given step that make the trial's two steps come to rest, with every place's own tie at m; and the pulls at which arrow and phase set in"""
    S, T, w = sb.waves(L)
    q = 2 * np.pi * (np.arange(PLACES) + 0.5) / PLACES
    mean = lambda f: float(w @ f.mean(axis=1))                                                                # noqa: E731
    d, sq, cq, re = sb.A - sb.B, np.sin(q)**2, np.cos(q)**2, T[:, None] + m - sb.REACH * np.cos(q)
    e0, e1 = np.sqrt(S[:, None] + re**2), np.sqrt(S[:, None] + re**2 + d**2 * sq)
    U = 1 / (2 * mean(sq / e1))
    return U, (sb.REACH + 2 * U * mean(re * np.cos(q) / e1)) / 2, 1 / (2 * mean(sq / e0)), 1 / (2 * mean(cq / e0)), U * mean(re / e1)


def energy(x, P, phases, U, given, S, T, w):
    """Energy a place and its slope. x: strong steps, weak steps, and with phases their second parts"""
    z = x.reshape(-1, P)
    a, b = (z[0] + 1j * z[2], z[1] + 1j * z[3]) if phases else (z[0], z[1])
    q = 2 * np.pi * (np.arange(PLACES // P) + 0.5) * P / PLACES
    W = np.zeros((len(T), len(q), P, P), complex)
    i = np.arange(P)
    W[:, :, i, i] = T[:, None, None]
    turn = np.ones((len(q), P), complex)
    turn[:, -1] = np.exp(1j * q)                                              # the step out of the last place leads into the next cell
    for n in range(P):
        W[:, :, n, (n + 1) % P] -= a[n] * turn[:, n]
        W[:, :, (n + 1) % P, n] -= b[n] * turn[:, n].conj()
    e, V = np.linalg.eigh(W @ W.conj().transpose(0, 1, 3, 2))
    root = np.sqrt(S[:, None, None] + np.maximum(e, 0))
    G = (V / root[:, :, None, :]) @ (V.conj().transpose(0, 1, 3, 2) @ W)
    G = np.einsum("k,kqij->qij", w, G) / len(q)
    Xa = np.array([-(G[:, n, (n + 1) % P] * turn[:, n].conj()).sum() for n in range(P)])
    Xb = np.array([-(G[:, (n + 1) % P, n] * turn[:, n]).sum() for n in range(P)])
    E = ((abs(a - given)**2 + abs(b - given)**2).sum() / U - 2 * float(w @ root.sum(axis=2).mean(axis=1))) / P
    da, db = 2 * ((a - given) / U - Xa) / P, 2 * ((b - given) / U - Xb) / P
    return E, np.concatenate([da.real, db.real] + ([da.imag, db.imag] if phases else []))


def one(job):
    P, phases, seed, U, given, L, m = job
    S, T, w = sb.waves(L)
    T = T + m
    rng = np.random.default_rng(1000 * P + 100 * phases + seed)
    x = rng.uniform(-1.2, 1.2, (4 if phases else 2) * P)
    f = lambda y: energy(y, P, phases, U, given, S, T, w)                                                     # noqa: E731
    if seed == 0:                                                             # the slope against small steps
        g, h = f(x)[1], 1e-5
        n = np.array([(f(x + h * v)[0] - f(x - h * v)[0]) / 2 / h for v in np.eye(len(x))])
        assert np.abs(g - n).max() < 1e-7, (g, n)
    r = minimize(f, x, jac=True, method="L-BFGS-B", options=dict(maxiter=600, ftol=1e-15, gtol=1e-9))
    e, g = f(r.x)
    return dict(P=P, phases=phases, energy=float(e), slope=float(np.abs(g).max()), steps=[float(v) for v in r.x])


def main():
    out = {}
    for m in [float(v) for v in sys.argv[1:]] or [0.0]:
        U, a0, arrow, phase, own = fitted(m)
        S, T, w = sb.waves(16)
        level = energy(np.full(2, sb.REACH / 2), 1, False, U, a0, S, T + m, w)[0]
        jobs = [(P, ph, s, U, a0, 16, m) for ph in (False, True) for P in (1, 2, 3, 4) for s in range(20 if P > 1 else 8)]
        with Pool(4) as p:
            r = p.map(one, jobs, chunksize=2)
        out[str(m)] = dict(pull=U, given=a0, arrow_from=arrow, phase_from=phase, own_shift=own)
        print(f"\nown tie {m:+.2f}: arrow from {arrow:.4f}, phase from {phase:.4f}; the trial's steps fit a pull of {U:.4f} with {a0:.4f} given; own tie moved by {own:.3f}")
        for ph in (False, True):
            print(f"  steps are {'numbers with a phase' if ph else 'plain numbers'}; energy a place against the trial's plain row")
            for P in (1, 2, 3, 4):
                sel = sorted([x for x in r if x["P"] == P and x["phases"] == ph], key=lambda x: x["energy"])
                ends = []
                for x in sel:
                    if not ends or abs(ends[-1][0] - x["energy"]) > 1e-7:
                        ends.append([x["energy"], 1, x["steps"], x["slope"]])
                    else:
                        ends[-1][1] += 1
                out[str(m)][f"{P} {'phase' if ph else 'plain'}"] = [dict(gain=level - e, starts=c, steps=s, slope=g) for e, c, s, g in ends]
                for e, c, s, g in ends[:2]:
                    z = np.array(s).reshape(-1, P)
                    txt = " ".join(f"({z[0, n]:+.3f}{z[2, n]:+.3f}i, {z[1, n]:+.3f}{z[3, n]:+.3f}i)" if ph else f"({z[0, n]:+.3f}, {z[1, n]:+.3f})" for n in range(P))
                    print(f"    repeats after {P}: gains {level - e:.6f} beat a place, {c:2d} of {len(sel)} starts, slope {g:.0e}: {txt}")
    json.dump(out, open(os.path.join(HERE, "out", "rivals.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
