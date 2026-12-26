"""Which lossless parts between two wires turn the electron's one spin state into the other?

An end carries whole numbers of the line (q) and of the partner line (m) in each wire. A lossless part sends q and m through a whole-number table that
keeps q m' - q' m for any two ends. Up is (1, 1) in wire 1, down is its film image (1, -1) in wire 2.
First: every swap and transformer (lines to lines, partner lines to partner lines). Then: every exchange of the two wires that does turn up into down."""
import itertools

import numpy as np

import sw_common as sw

REACH = range(-6, 7)


def main():
    keep = np.block([[np.zeros((2, 2)), np.eye(2)], [-np.eye(2), np.zeros((2, 2))]]).astype(int)
    up, down = np.array([1, 0, 1, 0]), np.array([0, 1, 0, -1])
    tried = turned = 0
    for a, b, c, d in itertools.product(REACH, repeat=4):
        if abs(a * d - b * c) != 1:
            continue
        P = np.array([[a, b], [c, d]])
        Q = np.round(np.linalg.inv(P).T).astype(int)
        T = np.block([[P, np.zeros((2, 2), int)], [np.zeros((2, 2), int), Q]])
        assert (T.T @ keep @ T == keep).all()
        w = T @ up
        assert w[:2] @ w[2:] == 1                               # q m summed over the wires stays: the whirl
        tried += 1
        turned += (w == down).all() or (w == -down).all()
    print("swaps and transformers tried", tried, "of which turn up into down", turned)
    found = []
    for a, b, c, d in itertools.product(REACH, repeat=4):       # q2 = a q1 + b m1, m2 = c q1 + d m1
        if a * d - b * c == 1 and (a + b, c + d) == (1, -1):
            t = c
            assert (a, b, c, d) == (-1 - t, 2 + t, t, -1 - t)  # one family, one whole number t
            assert b or c                                       # line laid by partner line, or the other way: a gyrator
            # the same crossing seen from the other side has to be its film image, or the wires are not alike
            back, film = np.array([[d, -b], [-c, a]]), np.array([[a, -b], [-c, d]])
            assert (back == film).all()
            found.append({"t": t, "line to line": a, "line laid by partner line": b, "partner line laid by line": c})
            print("    t = %+d: q2 = %+d q1 %+d m1, m2 = %+d q1 %+d m1" % (t, a, b, c, d))
    print("exchanges found", len(found), "| without a gyrator", sum(1 for r in found if not (r["line laid by partner line"] or r["partner line laid by line"])))
    sw.save("maps.json", {"swaps and transformers tried": tried, "turn up into down": turned, "exchanges that do": found})


if __name__ == "__main__":
    main()
