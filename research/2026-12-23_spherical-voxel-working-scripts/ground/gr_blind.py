"""A pull that is blind to strand, label and sign, in the medium of section 9CE: when do eight kinds of ends pile up? (Q742)
Usage: gr_blind.py answer <points> | even <points> | jump <points>
  answer  how the number of ends on a grain answers to a cost that changes from grain to grain as a wave q, for all q of the grid; the ends pile up where 8 V times the largest answer reaches 1
  even    the same for an even cost only, on a finer grid
  jump    added after: the sea with the pull V in the mean field, even over the grains, where the pull itself lowers what an end costs
Energies in hbar v/a, lengths in grains. The medium and the costs of the two sides come from ../minus/mi_ends.py and ../single/sg_ends.py."""
import itertools, json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(HERE, "..", d)) for d in ("single", "minus")]
from mi_ends import SIDES                                                                         # noqa: E402
from sg_ends import PLAIN, cost_for, pieces                                                       # noqa: E402

BLOCKS = pieces(PLAIN); SIGN = np.array([1.] * 24 + [-1.] * 24); KINDS = 8                          # a plus end is a place that a minus end has left, so a cost enters there with a minus


def sea(cost, waves):
    H = cost * np.diag(SIGN) + sum(B * np.exp(-1j * waves @ np.array(d))[:, None, None] for d, B in BLOCKS.items()); return np.linalg.eigh(H)


def grid(n): return np.array(list(itertools.product(range(n), repeat=3)))


def filled(cost, waves):
    """Ends on a grain and energy of a grain for one kind, once the levels have filled up."""
    e, u = sea(cost, waves); return float(((abs(u[:, :24, :24]) ** 2).sum((1, 2)) + (abs(u[:, 24:, 24:]) ** 2).sum((1, 2))).mean()), float(e[:, :24].sum(1).mean() + 24 * cost)         # the trace of the plus ends' block is nought but for the cost


if __name__ == "__main__":
    what, n = sys.argv[1], int(sys.argv[2]); G = grid(n); waves = 2 * math.pi * G / n; at = {tuple(g): i for i, g in enumerate(G)}; out = {"points a side": n}
    pull = json.load(open(os.path.join(HERE, "..", "minus", "pull_24.json")))
    if what == "answer":
        small = [g for g in itertools.product(range(n // 2 + 1), repeat=3) if g[0] >= g[1] >= g[2]]                                # one wave of each kind that the cube's turns and mirrors make alike
        for side, level in SIDES.items():
            C = cost_for(PLAIN, level); e, u = sea(C, waves); f, g, answer = u[:, :, :24], u[:, :, 24:], {}
            for q in small:
                j = np.array([at[tuple((k + q) % n)] for k in G]); m = np.einsum("kam,a,kan->kmn", g[j].conj(), SIGN, f, optimize=True); answer[q] = float(2 * (abs(m) ** 2 / (e[j][:, 24:, None] - e[:, None, :24])).sum() / len(G))
            best = max(answer, key=answer.get); h = 1e-3; slope = (filled(C - h, waves)[0] - filled(C + h, waves)[0]) / (2 * h)
            out[side] = {"ends on a grain, one kind": filled(C, waves)[0], "answer to an even cost": answer[0, 0, 0], "the same from the number of ends at two costs": slope, "largest answer": answer[best], "at the wave, over pi": [2 * x / n for x in best], "smallest answer": min(answer.values()),
                         "pile up at a pull of": {k: 1 / (k * answer[best]) for k in (1, 2, 4, KINDS)}, "even pile-up alone at": 1 / (KINDS * answer[0, 0, 0]), "pairs ask for": pull[side]["pairs at rest"]["least pull between like ends of opposite spin"]}
    if what == "even":
        for side, level in SIDES.items():
            C = cost_for(PLAIN, level); e, u = sea(C, waves); m = np.einsum("kam,a,kan->kmn", u[:, :, 24:].conj(), SIGN, u[:, :, :24], optimize=True); a = float(2 * (abs(m) ** 2 / (e[:, 24:, None] - e[:, None, :24])).sum() / len(G)); out[side] = {"answer to an even cost": a, "eight kinds pile up at a pull of": 1 / (KINDS * a), "ends on a grain, one kind": filled(C, waves)[0]}
    if what == "jump":
        # the mean field, even over the grains: the pull lowers the cost of an end to C' = C - V N, with N = 8 n(C') ends on a grain; the energy of a grain is 8 [E(C') + (C - C') n(C')] - V N^2/2, E the energy of one kind at the cost C'
        for side, level in SIDES.items():
            C = cost_for(PLAIN, level); down = lambda x: (lambda t: (x / (KINDS * t[0]), KINDS * t[0], KINDS * (t[1] + x * t[0])))(filled(C - x, waves))      # the pull that lowers the cost by x, the ends on a grain, and the energy of the grain without the pull
            a, b = .02, 12.; g = (5 ** .5 - 1) / 2; xs = np.linspace(a, b, 13); top = int(np.argmax([down(x)[0] for x in xs])); a, b = xs[max(top - 1, 0)], xs[min(top + 1, 12)]
            for _ in range(14):
                p, q = b - g * (b - a), a + g * (b - a); a, b = (a, q) if down(p)[0] > down(q)[0] else (p, b)
            x = (a + b) / 2; V, N, _ = down(x); full = 48 * KINDS; lo, hi = 0., x                                                 # all places taken: energy 384 C - V 384^2/2
            for _ in range(30):
                y = (lo + hi) / 2; v, k, energy = down(y); lo, hi = (y, hi) if energy - v * k * k / 2 < full * C - v * full ** 2 / 2 else (lo, y)
            v, k, energy = down((lo + hi) / 2)
            out[side] = {"cost of an end, counted from the frames' own zero": C, "the filling no longer holds itself from a pull of": V, "ends on a grain there and without a pull": [N, KINDS * filled(C, waves)[0]], "a grain with all 384 places taken has less energy from a pull of": v, "ends on a grain just before": k, "the same for one kind, about": 2 * C / 48}
    json.dump(out, open("blind_%s_%d.json" % (what, n), "w"), indent=1); print(json.dumps(out, indent=1))
