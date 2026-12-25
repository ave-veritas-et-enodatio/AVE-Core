"""Added after: the same push as in mi_push.py if time has a grain too. The two-part wave runs on a net with steps of one spacing in space
and of `tick` in time, and wave and carrier have one top speed at first order in long waves. Nothing is stepped in time: these are sums over all waves q and all beats q0.

With s = sin(q a) / a, c = cos(q a / 2) and a the step in each direction, one push changes the wave's part along the direction n by g^2 C times

    sum over q and q0 of  D [ cos(q_n a_n) (s^2 - 2 s_n^2) / s^4 (sum of all c^2 - 2 c_n^2) + a_n^2 s_n^2 / s^2 ]  -  a_n^2 / 2  sum of D ,

D = one over the sum of (2 sin(q a / 2) / a)^2 in all four directions. K(tick) is the mean over the three directions in space less the part
in time. The beats are summed first at every q, so carriers as long as the wave's own have to be put right by the same 1 / (24 pi^2) as in
mi_push.py. A tick towards nought has to give back its K. **A tick of one spacing, the time light takes for one, has to give nought,** since
time and space then enter alike; that also tests the 1 / (24 pi^2) once more.

**With a clock that really ticks** (`real`) the beats are real and not a fourth wave number: a wave with the level E beats at sin(beat tick) =
E tick, a carrier at 2 sin(beat tick / 2) = |2 sin(q / 2)| tick. All beats between nought and pi / tick count as above the middle and all others
as filled. The sum over beats is then the integral up the line where the beat is nought, less the one up the line where it is pi / tick.
Beyond a tick of 1 / root 3 a carrier's beat has no answer any more. The carrier's own trembling tests it, which has a closed form.

Usage: mi_clock.py. Writes out/clock.json."""
import json, os

import numpy as np

import mi_push as mp

HERE = os.path.dirname(os.path.abspath(__file__))
TICKS = (.01, .03, .1, .25, .5, .75, .9, .99, 1., 1.01, 1.1, 1.5, 2.)
REAL = (.01, .1, .2, .3, .4, .5, .55, .577)


def beats(tick, near, far, n=40):
    """Beats from 0 to pi / tick with weights, crowded at both ends as closely as the waves there ask; the weights add up to one over the zone."""
    u, w = np.polynomial.legendre.leggauss(n)
    u, w = (u + 1) / 2, w / 2
    out = []
    for size, back in ((near * tick, False), (far * tick, True)):
        top = np.arcsinh(np.pi / 2 / size)[:, None]
        t, g = size[:, None] * np.sinh(top * u), size[:, None] * np.cosh(top * u) * top * w / np.pi
        out.append((np.pi - t if back else t, g))
    return np.concatenate([x[0] for x in out], 1), np.concatenate([x[1] for x in out], 1)


def parting(tick, n=32, m=40):
    q, w = mp.eighth(n)
    s, c = np.sin(q), np.cos(q / 2) ** 2
    e2, k2 = (s ** 2).sum(1), (4 * np.sin(q / 2) ** 2).sum(1)
    t, g = beats(tick, np.sqrt(k2), np.sqrt(e2), m)
    s0, c0 = np.sin(t) / tick, np.cos(t / 2) ** 2
    D = 1 / (k2[:, None] + (2 * np.sin(t / 2) / tick) ** 2)
    S, C = e2[:, None] + s0 ** 2, c.sum(1)[:, None] + c0
    along = lambda sn, cn, turn, a: D * (turn * (S - 2 * sn ** 2) / S ** 2 * (C - 2 * cn) + a * a * sn ** 2 / S - a * a / 2)
    space = sum(along(s[:, i, None], c[:, i, None], np.cos(q[:, i])[:, None], 1.) for i in range(3)) / 3
    return float(w @ (g * (space - along(s0, c0, np.cos(t), tick))).sum(1)) / tick + mp.LONG


def real(tick, n=32, m=60, trembling=False):
    q, w = mp.eighth(n)
    s, c = np.sin(q), np.cos(q / 2) ** 2
    e2, k2, a2 = (s ** 2).sum(1)[:, None], (4 * np.sin(q / 2) ** 2).sum(1)[:, None], tick ** 2
    u, g = np.polynomial.legendre.leggauss(m)
    u, g = (u + 1) / 2, g / 2
    total = 0.
    for side in (1, -1):                                    # the line where the beat is nought, and the one where it is pi / tick
        size = np.sqrt(np.minimum(k2, e2) if side == 1 else e2) * tick
        top = np.arcsinh(45 / size)
        x, h = size * np.sinh(top * u), size * np.cosh(top * u) * top * g / np.pi
        s0, c0 = np.sinh(x) ** 2 / a2, np.cosh(x / 2) ** 2 if side == 1 else -np.sinh(x / 2) ** 2
        D = 1 / (k2 + 4 * np.sinh(x / 2) ** 2 / a2) if side == 1 else 1 / (k2 - 4 * np.cosh(x / 2) ** 2 / a2)
        if trembling:
            total += side * w @ (h * D).sum(1)
            continue
        S, C = e2 + s0, c.sum(1)[:, None] + c0
        along = lambda sn2, cn, turn, b: D * (turn * (S - 2 * sn2) / S ** 2 * (C - 2 * cn) + b * sn2 / S - b / 2)
        space = sum(along(s[:, i, None] ** 2, c[:, i, None], np.cos(q[:, i])[:, None], 1.) for i in range(3)) / 3
        total += side * w @ (h * (space - along(s0, c0, side * np.cosh(x), -a2))).sum(1)
    return float(total) / tick + (0. if trembling else mp.LONG)


def carrier(tick, n=32):
    q, w = mp.eighth(n)
    k2 = (4 * np.sin(q / 2) ** 2).sum(1)
    return float(w @ (1 / (2 * np.sqrt(k2 * (1 - k2 * tick ** 2 / 4)))))


if __name__ == "__main__":
    rows = [[x, parting(x)] for x in TICKS]
    near = dict(map(tuple, rows))
    out = {"tick, in the time light takes for one spacing, and K": rows, "with fewer waves and beats": [[x, parting(x, 24, 30)] for x in (.01, .5, 1., 2.)],
           "slope at a tick of one": (near[1.01] - near[.99]) / .02, "K without a grain in time, from mi_push.py": json.load(open(os.path.join(HERE, "out", "cubic.json")))["96"]["K"],
           "a clock that really ticks: tick and K": [[x, real(x)] for x in REAL], "with fewer waves": [[x, real(x, 24)] for x in REAL],
           "its carrier's trembling over the closed form, less one": [real(x, 24, 60, True) / carrier(x, 24) - 1 for x in (.1, .3, .55)]}
    json.dump(out, open(os.path.join(HERE, "out", "clock.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))
