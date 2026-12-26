"""If the row's strong and weak step come from sliding: how soft the seats have to be, and where the row comes to rest. Added after the lines were fixed, for the next step only.

The row is read as an interleaved winding: left, right, left, right. All right waves slide along the row against the left ones, so one step gets shorter and the other longer.
Two laws for how a step falls with its distance, both put in:
    even factor:    a = c exp(x),  b = c exp(-x),  x counted in the distance over which a step falls to 1/e;
    straight line:  a = c (1 + x), b = c (1 - x),  x counted in the distance over which it falls to nought.
A slide costs k x^2 / 2 for each place. The filled levels are those of an endless row on the cubic net (sb_row.py). Where the slope of the levels over x grows with x there is no
place of rest: once the even row gives way the slide runs on until something stops it."""
import numpy as np

import sb_row as sb

BEAT, SIDE = 903, 15                                                          # joules; places a side
LAWS = {"even factor": (np.sqrt(sb.A * sb.B), 0.5 * np.log(sb.A / sb.B), lambda c, x: (2 * c * np.cosh(x), 2 * c * np.sinh(x), 2 * c * np.sinh(x), 2 * c * np.cosh(x))),
        "straight line": ((sb.A + sb.B) / 2, (sb.A - sb.B) / (sb.A + sb.B), lambda c, x: (2 * c, 2 * c * x, 0.0, 2 * c))}


def levels(grid, law, c, x):
    """Energy of the filled levels for a place, and how much they pull on the slide"""
    s, d, ds, dd = law(c, x)
    E, Ps, Pd = sb.endless(*grid, s, d, whole=True)
    return E, 2 * (Ps * ds + Pd * dd)


def main():
    for name, (c, trial, law) in LAWS.items():
        for L in (16, 24, 32):
            grid = sb.waves(L)
            xs = np.array([1e-3, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, trial, 0.6, 0.8, 1.0])
            stiff = np.array([levels(grid, law, c, x)[1] / x for x in xs])    # the stiffness that balances the pull at x
            h = 1e-4
            slope = -(levels(grid, law, c, trial + h)[0] - levels(grid, law, c, trial - h)[0]) / (2 * h) / levels(grid, law, c, trial)[1]
            given = levels(grid, law, c, 0.0)[0] - levels(grid, law, c, trial)[0]
            way = "grows all the way, so no place of rest" if (np.diff(stiff) > 0).all() else "falls all the way, so one place of rest" if (np.diff(stiff) < 0).all() else "neither"
            print(f"{name}, grid {L}: the even row gives way once a slide of one length costs under {stiff[0] / 2:.4f} beats, {stiff[0] / 2 * BEAT:.0f} J; "
                  f"at the trial's steps (slide {trial:.3f}) {stiff[xs == trial][0] / 2:.4f} would balance; the balancing stiffness {way}")
            print(f"    at the trial's steps the levels have given up {given:.4f} beats a place, {given * BEAT:.1f} J; seats just soft enough hold {stiff[0] * trial**2 / 2:.4f}, "
                  f"{stiff[0] * trial**2 / 2 * BEAT:.1f} J; slope checked by differences {slope:.6f}")
    x = LAWS["even factor"][1]
    weight = lambda y: np.exp(-2 * (SIDE - 1) * y) * (1 - np.exp(-4 * y)) / (1 - np.exp(-2 * (SIDE + 1) * y))
    print(f"an electron on {SIDE} places a side with a joint of 174.1 GeV: {174.1e3 * weight(x):.3f} MeV; one per cent more slide {100 * (weight(1.01 * x) / weight(x) - 1):+.1f} per cent, "
          f"one per cent less {100 * (weight(0.99 * x) / weight(x) - 1):+.1f}")


if __name__ == "__main__":
    main()
