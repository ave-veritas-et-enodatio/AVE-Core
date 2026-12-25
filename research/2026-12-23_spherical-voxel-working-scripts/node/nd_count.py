"""Which joints can stop the twins of one family, in the smallest whole fluxoid that all known labels allow together? Line Q943. Whole numbers only.

The labels are written with the five numbers of the usual short list: strands 1, 2, 3 (color) and 4, 5 (the weak label's two values). One family is ten
pairs of two unlike numbers and five single ones turned round. The fluxoid is one unit on number 3 and one unit back on number 4: every wave has a whole
charge towards it, and no fluxoid that the labels allow is smaller. A wave with charge +1 leaves one channel along it, one with -1 a channel the other way
(the twins the same with all ways turned round). A joint is a list of whole numbers, how many of each channel's waves it takes (negative: gives back).
  It keeps a label if the label's sum over the joint is nought.
  Two joints can hold at once, and one can hold at all, if the sum over the channels, ways counted, of their products is nought.
  Joints as many as half the channels, whose list has no common factor in its largest minors, stop everything and leave one lowest state.
Writes out/count.json."""
import itertools, json, math, os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FLUX = (0, 0, 1, -1, 0)
WEAK = (4, 5)
NAMES = {}


def family():
    """Every wave as a vector over the five numbers, all of one hand, with a name, its quark count and its lepton count (in thirds and units)."""
    out = []
    for a, b in itertools.combinations(range(1, 6), 2):
        v = np.array([int(i in (a, b)) for i in range(1, 6)])
        if b <= 3:
            name, quarks, leptons = f"anti-up {6 - a - b}", -1, 0                 # two unlike colors are the third one turned round
        elif a <= 3:
            name, quarks, leptons = f"{'up' if b == 4 else 'down'} quark {a}, left", 1, 0
        else:
            name, quarks, leptons = "anti-electron", 0, -1
        out.append((name, v, quarks, leptons, b > 3 >= a))
    for a in range(1, 6):
        v = -np.array([int(i == a) for i in range(1, 6)])
        # number 4 turned round goes with the electron, number 5 turned round with the neutrino: up quark and neutrino share the weak label's upper value
        name, quarks, leptons = (f"anti-down {a}", -1, 0) if a <= 3 else ("electron, left" if a == 4 else "neutrino, left", 0, 1)
        out.append((name, v, quarks, leptons, a > 3))
    return out


def rank(M):
    return int(np.linalg.matrix_rank(np.array(M, float))) if len(M) else 0


def common(M):
    """Greatest common factor of the largest minors."""
    M = np.array(M)
    g = 0
    for c in itertools.combinations(range(M.shape[1]), len(M)):
        g = math.gcd(g, round(abs(np.linalg.det(M[:, c]))))
    return g


def joints(waves, most):
    """All joints of up to `most` waves that keep the labels: the difference of two of the five numbers may not change, nor may the sum of all five
    change but by five at a time, which is no label at all."""
    n, V = len(waves), np.array([w[1] for w in waves])
    out = []
    for v in itertools.product((-2, -1, 0, 1, 2), repeat=n):
        size = sum(map(abs, v))
        if 0 < size <= most and next(x for x in v if x) > 0:
            s = np.array(v) @ V
            if len(set(s.tolist())) == 1:                    # the same on all five numbers: neutral to every known label
                out.append(np.array(v))
    return out


def said(v, waves):
    say = lambda s: " + ".join((f"{abs(x)} " if abs(x) > 1 else "") + w[0] for x, w in zip(v, waves) if x * s > 0)
    return say(1) + (" <-> " + say(-1) if min(v) < 0 else "")


if __name__ == "__main__":
    all_ = family()
    # the known labels are free of the usual clash: sums over the family of products of any three
    V = np.array([w[1] for w in all_])
    T = np.array([[1, -1, 0, 0, 0], [0, 1, -1, 0, 0], [0, 0, 0, 1, -1], [2, 2, 2, -3, -3]])
    clash = max(abs(int(((V @ a) * (V @ b) * (V @ c)).sum())) for a in T for b in T for c in T)
    charge = V @ np.array(FLUX)
    waves = [w for w, q in zip(all_, charge) if q]
    way = np.array([q for q in charge if q])
    names = [w[0] for w in waves]
    # smaller fluxoids: thirds and halves of numbers that still give every wave a whole charge
    smaller = []
    for t in itertools.product(range(-6, 7), repeat=5):
        f = np.array(t) / 6
        if abs(f.sum()) < 1e-9 and np.allclose(V @ f, np.round(V @ f)) and 0 < abs(np.round(V @ f)).sum() < 8:
            smaller.append((t, int(abs(np.round(V @ f)).sum())))
    J = joints(waves, 6)
    size = lambda v: int(abs(v).sum())
    met = lambda a, b: int((a * way * b).sum())
    assert all(met(a, b) == 0 for a in J for b in J)
    four = [v for v in J if size(v) == 4]
    best = next(s for s in itertools.combinations(four, rank(J)) if rank(s) == rank(J) and common(s) == 1)
    quarks, leptons = np.array([w[2] for w in waves]), np.array([w[3] for w in waves])
    label = [i for i, w in enumerate(waves) if w[4]]
    bare = [i for i, w in enumerate(waves) if not w[4]]
    only = lambda keep: [v for v in J if all(v[i] == 0 for i in range(len(waves)) if i not in keep)]
    out = {"channels": [{"wave": n, "way": int(q), "has the weak label": bool(w[4])} for n, q, w in zip(names, way, waves)],
           "channels each way": [int((way > 0).sum()), int((way < 0).sum())], "largest clash of three labels": clash,
           "smaller fluxoids with fewer than eight channels": smaller[:5], "joints of up to six waves": len(J), "sizes": {s: sum(size(v) == s for v in J) for s in range(1, 7)},
           "independent joints": rank(J), "independent joints of four waves": rank(four),
           "a set of four-wave joints that stops all": [{"joint": said(v, waves), "quarks it ends, in thirds": int(v @ quarks), "leptons": int(v @ leptons)} for v in best],
           "common factor of that set": common(best), "quark count can be kept by all": bool(all(v @ quarks == 0 for v in best)),
           "independent joints that keep the quark count": rank([v for v in J if v @ quarks == 0]),
           "labelled waves alone": {"channels": len(label), "independent joints": rank(only(label)), "joints": [said(v, waves) for v in only(label) if size(v) == 4]},
           "waves without the label alone": {"channels": len(bare), "independent joints": rank(only(bare)), "joints": [said(v, waves) for v in only(bare) if size(v) == 4]}}
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(HERE, "out", "count.json"), "w"), indent=1)
