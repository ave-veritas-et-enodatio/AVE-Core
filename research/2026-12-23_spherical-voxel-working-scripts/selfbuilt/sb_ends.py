"""Is there a way to end the row that leaves no partner? Lines Q2270 and Q2273 to Q2276.
forces      the pull of light's and of color's own exchange, beside the pull a port needs
fade        a row whose far places run less and less (their walls' tie with them), at the eight resting points of the cubic net
half        a row whose last place has only the missing hand
steps       the weak label changed in M equal steps, the W held at 80.4 GeV: the partners and the W's copies
family      which sets of partners keep every count that a tie has to keep
neutral     the right neutrino's partner under a coat of pairs
Writes out/ends.json."""
import itertools
import json
import os

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "2")
from fractions import Fraction as F                                                                           # noqa: E402

import numpy as np                                                                                            # noqa: E402

import sb_row as sb                                                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
FULL = [2 * sb.TIE * m for m in (0, 1, 2, 3)]                                 # the walls' tie at the resting points with 0, 1, 2, 3 half turns of the wave


def steps(N):
    return -sb.A * np.eye(N, k=1) - sb.B * np.eye(N, k=-1)


def forces(fit, arrow):
    """Two unit charges on one voxel of a cubic net push with 0.2527 of e^2. A tie by swapping: a pull of half that push (both spins share the traffic)"""
    push, out = 0.2527, {}
    for name, strength in (("light, 1/113.4", 1 / 113.4), ("color, 4/3 of 1/36", 4 / 3 / 36)):
        U = 4 * np.pi * strength * push / 2
        out[name] = dict(pull=U, short_of_threshold=arrow / U, short_of_fit=fit / U, books=np.pi / 3 / strength)
        print(f"{name}: a pull of {U:.4f} beats, {arrow / U:.0f} times short of the threshold; against the books' strength for ties that make themselves (pi/3): {np.pi / 3 / strength:.0f} times")
    return out


def fade():
    out = []
    for plain, run in ((14, 14), (28, 28), (28, 56), (28, 112)):
        N = plain + run
        v = np.concatenate([np.ones(plain), np.linspace(1, 0, run + 1)[1:]])
        for walls in ("fade too", "stay"):
            rows = []
            for T in FULL:
                W = steps(N) + np.diag(T * (v if walls == "fade too" else np.ones(N)))
                u, s, vh = np.linalg.svd(W)
                L = u[:, -1]**2
                rows.append(dict(walls_tie=T, least=float(s[-1]), second=float(s[-2]), left_at=float(L @ np.arange(1, N + 1)), left_runs=float(L @ v)))
            out.append(dict(places=N, fading=run, walls=walls, points=rows))
            print(f"{N} places, the last {run} fading, walls' ties {walls}: " + "; ".join(f"{m} half turns: level {r['least']:.1e}, left wave near place {r['left_at']:.0f}, runs at {r['left_runs']:.2f}"
                                                                                          for m, r in enumerate(rows)))
    return out


def half(N=28):
    """N right waves and N - 1 left ones: the last place has no left wave"""
    out = []
    for m, T in enumerate(FULL):
        W = (steps(N) + T * np.eye(N))[:-1]                                   # one left wave less
        null = np.linalg.svd(W)[2][-1]
        out.append(dict(half_turns=m, points=[1, 3, 3, 1][m], level=float(np.linalg.norm(W @ null)), right_at=float(null**2 @ np.arange(1, N + 1)), hand="right" if m % 2 == 0 else "left"))
        print(f"last place without its left wave, {m} half turns ({out[-1]['points']} of them): level {out[-1]['level']:.1e}, sits near place {out[-1]['right_at']:.1f}, runs like a {out[-1]['hand']} wave")
    return out


def label_steps():
    """The label changes from place to place over M coats of one strength; the W is held at 80.4 GeV. Three things: the partners, the W's copies, and what the copies
    do to the W's and Z's own grips (S, measured 0.05 +- 0.08), for halves that sit at the two ends"""
    out = []
    weak, v, W, share = 0.652, 246.22, 80.4, (0.60, 0.83)                     # share: how much of the coat a partner gets, section 9DQ
    for M in (1, 2, 3, 4, 14, 28, 56):
        rows = []
        for strong in (0.652, 1.0, 2.0, 4.0, 8.0, 4 * np.pi):
            rest = 1 / weak**2 - (M - 1) / strong**2
            if rest <= 0:
                continue
            g = np.concatenate([[1 / np.sqrt(rest)], np.full(M - 1, strong)])  # the last place has no label
            m2 = np.zeros((M, M))
            for j in range(M):                                                # one coat between place j and j + 1
                m2[j, j] += M * v**2 / 4 * g[j]**2
                if j + 1 < M:
                    m2[j + 1, j + 1] += M * v**2 / 4 * g[j + 1]**2
                    m2[j, j + 1] = m2[j + 1, j] = -M * v**2 / 4 * g[j] * g[j + 1]
            e = np.sqrt(np.linalg.eigvalsh(m2))
            k = W / e[0]                                                      # every coat scaled so that the W is right
            x = np.arange(1, M) / M
            rows.append(dict(strong=float(strong), partners=[s * 174.1 * np.sqrt(M) * k for s in share], copy=float(e[1] * k) if M > 1 else None,
                             S=float(16 * np.pi * (x * (1 - x)).sum() / strong**2)))
            if M == 1:
                break
        if not rows:
            continue
        out.append(dict(steps=M, rows=rows))
        r = rows[-1]
        print(f"{M:2d} label steps: partners {min(r['partners'][0] for r in rows):.0f} to {max(r['partners'][1] for r in rows):.0f} GeV with ties as strong as the coat, at the most the W allows "
              f"(360 GeV for one step, section 9HC) {360 * np.sqrt(M):.0f} GeV" + (f"; lightest copy of the W at most {max(r['copy'] for r in rows):.0f} GeV; S at least {min(r['S'] for r in rows):.2f}" if M > 1 else ""))
    return out


def family():
    """Six sorts of partners, all written as left waves: colors, weak doublet or not, charge of the label Y in sixths"""
    sorts = {"quark pair": (3, 2, F(1, 6)), "up": (-3, 1, F(-2, 3)), "down": (-3, 1, F(1, 3)), "electron and neutrino pair": (1, 2, F(-1, 2)), "electron": (1, 1, F(1)), "neutrino": (1, 1, F(0))}
    good = []
    for r in range(1, 7):
        for pick in itertools.combinations(sorts, r):
            x = [sorts[p] for p in pick]
            counts = [sum(abs(c) * w * y for c, w, y in x), sum(abs(c) * w * y**3 for c, w, y in x), sum(y * w for c, w, y in x if abs(c) == 3),
                      sum(abs(c) * y for c, w, y in x if w == 2), sum((1 if c > 0 else -1) * w for c, w, y in x if abs(c) == 3), sum(abs(c) for c, w, y in x if w == 2) % 2]
            if not any(counts):
                good.append(dict(pick=pick, waves=sum(abs(c) * w for c, w, y in x)))
    for g in good:
        print("keeps every count:", ", ".join(g["pick"]), f"({g['waves']} waves)")
    print(f"{len(good)} of 63")
    lone = sorts["electron and neutrino pair"], sorts["electron"], sorts["neutrino"]
    print("electron, neutrino and right neutrino alone: charge", sum(w * y for c, w, y in lone), ", cubed", sum(w * y**3 for c, w, y in lone), ", with the weak label", -F(1, 2), ", pairs", 1)
    return good


def neutral(N=28):
    """At rest: right and left waves with their film images, a coat of pairs D on the left wave of the last place"""
    out = []
    for D in (0.01, 0.1, 1.0, 3.0):
        W = steps(N)
        Z = np.zeros((N, N))
        P = Z.copy()
        P[-1, -1] = D
        s = np.linalg.svd(W)[1]
        e = np.linalg.eigvalsh(np.block([[P, W], [W.T, Z]]))                  # left waves tied to right ones, and the last left wave to itself
        e = np.sort(abs(e))
        out.append(dict(coat=D, light_half=float(e[0]), partner=float(e[1]), leak=float(s[-1])))
        print(f"coat of pairs {D} beats on the neutral partner: the light half gets {e[0]:.1e} beats ({e[0] / D:.0e} of the coat), the partner {e[1]:.3f}; without the coat both share {s[-1]:.1e}")
    return out


def main():
    g = json.load(open(os.path.join(HERE, "out", "steps.json")))["grids"]["48"]
    out = {}
    for name, f in (("forces", lambda: forces(g["fit"], g["arrow"])), ("fade", fade), ("half", half), ("steps", label_steps), ("family", family), ("neutral", neutral)):
        print(f"\n== {name}")
        out[name] = f()
    json.dump(out, open(os.path.join(HERE, "out", "ends.json"), "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
