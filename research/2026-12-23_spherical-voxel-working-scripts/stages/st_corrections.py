"""Added after, 2026-12-26: my own look at the five points that an independent check found in the note on the row (Q1430 to Q1441).

1. From where decibels are counted: from one beat (as in that note) and from 174 GeV (as in "the electron asks for 110.6").
2. What an electron weighs with a joint of 174 GeV between two rows, for 13, 14 and 15 places a side: 174 GeV times the share of the light wave at the
   last place of each side, with the zero shifted by what light's noise does to it. The two partner waves at the joint are taken as gone; nobody has
   shown how.
3. Hold against push with every bubble free to move and not just one: the largest ratio over all ways to move the bubbles of the body-centered foam.
4. A bubble that shrinks away beside its like: the noise of light and its eleven waves, and with the row's filled levels.
Writes out/corrections.json."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "holdtime"))
import ht_lib as ht                                                                                           # noqa: E402
import numpy as np                                                                                            # noqa: E402
import scipy.linalg as sla                                                                                    # noqa: E402

HBARC, ME, JOINT = 1.973269804e-7, 0.51099895e6, 174e9                       # eV m, eV, eV
A, B = 0.258, 0.633                                                          # the row's two steps, in beats
PLACES = 28 * 24                                                             # of all kinds together


def last(n, zero):
    """share of the light wave at the last of n places, the zero shifted by `zero` beats: it starts at one end with B p(k+1) + zero p(k) + A p(k-1) = 0"""
    p = [1.0]
    for k in range(n - 1):
        p.append(-(zero * p[k] + (A * p[k - 1] if k else 0.0)) / B)
    p = np.array(p)
    return p[-1] ** 2 / (p ** 2).sum()


def order(m):
    base = np.array(list(np.ndindex(m, m, m)), float)
    p = np.vstack([base, base + 0.5]) * 2 ** (1 / 3)
    return p + 0.123 + 1e-7 * np.random.default_rng(0).standard_normal(p.shape), m * 2 ** (1 / 3)


def curve(x, side, slope, h=1e-3):
    n = len(x)
    H = np.zeros((3 * n, 3 * n))
    for i in range(3 * n):
        d = np.zeros(3 * n)
        d[i] = h
        H[i] = (slope(ht.Foam(x + d.reshape(n, 3), side)) - slope(ht.Foam(x - d.reshape(n, 3), side))).ravel() / (2 * h)
    return 0.5 * (H + H.T)


def main():
    out = {}
    print("1. dB from one beat down to the electron, and from 174 GeV:")
    for s in (4.0e-29, 3.5e-29, 1e-31, 2e-32):
        beat = HBARC / s
        out[f"{s:.3g}"] = row = dict(beat_eV=beat, electron_under_a_beat=20 * np.log10(beat / ME), electron_under_174GeV=20 * np.log10(JOINT / ME), weight_at_125_dB=beat * 10 ** (-125 / 20), weight_at_139_dB=beat * 10 ** (-139 / 20))
        print(f"   {s:.2g} m: {row['electron_under_a_beat']:.1f} and {row['electron_under_174GeV']:.1f}; 125 to 139 dB under a beat are {row['weight_at_125_dB']:.2g} to {row['weight_at_139_dB']:.2g} eV")
    print("2. weight with a joint of 174 GeV between two rows, in MeV, for a zero shifted by 0, 0.03 (light's noise) and 0.09 (left half's):")
    out["joint"] = {}
    for n in (12, 13, 14, 15):
        w = [JOINT * last(n, z) / 1e6 for z in (0.0, 0.03, 0.043, 0.09)]
        out["joint"][n] = w
        print(f"   {n} a side:", ", ".join(f"{v:.3g} MeV ({20*np.log10(JOINT/1e6/v):.0f} dB)" if v > 1e-12 else "nought" for v in w))
    print("3. push of the row's levels over hold of light and its like, one bubble moved and all bubbles free:")
    out["ratio"] = {}
    for m in (2, 3):
        x, side = order(m)
        hold = 12 * curve(x, side, lambda f: ht.light(f)[1])
        for tie in (("area", 0.81), ("gap", 0.70)):
            push = -PLACES * curve(x, side, lambda f: ht.sea(f, tie)[1])
            one = push[0, 0] / hold[0, 0]
            P = np.eye(3 * len(x)) - np.kron(np.ones((len(x), len(x))) / len(x), np.eye(3))
            w, v = np.linalg.eigh(P)
            Q = v[:, w > 0.5]
            every = sla.eigh(Q.T @ push @ Q, Q.T @ hold @ Q, eigvals_only=True)
            out["ratio"][f"{len(x)} bubbles, {tie[0]} {tie[1]}"] = dict(hold=hold[0, 0], push=push[0, 0], one=one, every=[every[0], every[-1]], least_hold=float(np.linalg.eigvalsh(Q.T @ hold @ Q)[0]))
            print(f"   {len(x)} bubbles, tie by {tie[0]} {tie[1]}: one moved {push[0,0]:.0f} against {hold[0,0]:.0f}, {one:.1f} times; all free up to {every[-1]:.1f} times (least hold {np.linalg.eigvalsh(Q.T @ hold @ Q)[0]:.0f})", flush=True)
    print("4. a bubble pushed against its neighbor, both in the body-centered foam, level less that at the start, beats:")
    x, side = order(3)
    i, j = 0, int(np.argmin(np.linalg.norm(x - x[0] + 9 * (np.arange(len(x)) == 0)[:, None], axis=1)))
    e = (x[j] - x[i]) / np.linalg.norm(x[j] - x[i])
    rows = []
    for step in (0.0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7):
        y = x.copy()
        y[i] += step * e
        f = ht.Foam(y, side)
        rows.append([step, 12 * ht.light(f, False), PLACES * ht.sea(f, ("area", 0.81), False), float(f.V[i]), float(f.L.min())])
    rows = np.array(rows)
    out["pushed"] = rows.tolist()
    for r in rows:
        print(f"   moved {r[0]:.2f}: light and its like {r[1]-rows[0,1]:+.1f}, the row's levels {r[2]-rows[0,2]:+.0f} (gap left {r[4]:.2f})")
    json.dump(out, open(os.path.join(HERE, "out", "corrections.json"), "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
