"""The electron's two halves in a coat with sheets on both sides of the boundary between voxels and gaps. Lines Q569, Q570 and Q571.

The coat's equations are those of section 9AM at the middle of the repeat (`core` of ../coat/coat_tests.py): two numbers a sheet, a store M
less four hops on a sheet, a port step of c to the next sheet with the same numbers and a through step of w that crosses them. In the basis
UP, DOWN = (1, 1), (1, -1) over root 2 they fall into two halves: what is DOWN on a sheet only pushes on UP and the other way about. A light
wave that is DOWN is left-handed and one that is UP is right-handed (`full` below shows it with all eight numbers of a sheet).

The boundary lies half way between two sheets, where the store is four hops. On the voxel's side the store grows inward as one over the
radius to 5.4 hops; on the gap's side it lies as far below four as it lies above on the voxel's side at the same distance.
`between` is the number of sheets between the place where the store passes 4.8 (or 4 + 8c) and the boundary.

through <between>   Q569, one strand that runs through, and the same strand cut at the boundary.
cut                 Q570, the cut strand with its twins taken out and a coat that joins the two sheets next to the boundary.
speeds              Q571, the two halves' top speeds, for coats that are mirror images and for a strand with one and the same step.
deeper              added after: the same with coats that reach further in, to see how much hangs on where they end.
full <between>      a second way: all eight numbers a sheet, with the hand of each half read from its motion.

Levels in hops, speeds in the speed of a single sheet. Usage: mi_sheets.py <task> [between]. Writes <arguments>.json into out/."""
import json, os, sys

import numpy as np
import scipy.linalg as la
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "coat"), os.path.join(HERE, "..", "partner")]
from coat_tests import coat, core                               # noqa: E402
import pa_paper                                             # noqa: E402

C, W = .1, .5
DEEP = 5.4                                                  # the innermost store, as in section 9AM
OLD = .35 / 47 / 5.4                                        # one sheet of section 9AM, as a step of one over the store
UP, DOWN = np.array([1., 1.]) / np.sqrt(2), np.array([1., -1.]) / np.sqrt(2)
LEVEL, REST = 174.1, 5.1099895e-4                           # GeV
SHARE = REST / LEVEL


def side(step, deep=DEEP):
    """Stores on the voxel's side, from the innermost sheet to the one next to the boundary."""
    n = int(np.floor((1 / 4 - 1 / deep) / step + .5))
    return 1 / (1 / 4 - step * (np.arange(n, 0, -1) - .5))


def thick(between, c=C):
    """The step of one over the store from sheet to sheet that puts so many sheets between the half and the boundary."""
    return (1 / 4 - 1 / (4 + 8 * c)) / between


def across(M, c=C, w=W):
    """What is DOWN on the sheets, as it pushes on UP: the off-diagonal half of the coat's equations."""
    n = len(M)
    H = core(n, M, c, w)
    U, D = np.kron(np.eye(n), UP[:, None]), np.kron(np.eye(n), DOWN[:, None])
    assert abs(U.T @ H @ U).max() < 1e-12 and abs(D.T @ H @ D).max() < 1e-12
    return U.T @ H @ D


def place(f, x):
    p = f ** 2 / (f @ f)
    return [float(p @ x), float(np.sqrt(p @ x ** 2 - (p @ x) ** 2))]


def deep_half(M, c=C, w=W):
    """The light half of a cut strand with its twin taken out: the partner takes up whatever is left on the outermost sheet, so the half
    follows from the inner end sheet by sheet: (M - 4) f(l) - (4c + w) f(l+1) + (w - 4c) f(l-1) = 0. Size one, the partner's part counted."""
    f = [1., (M[0] - 4) / (4 * c + w)]
    for m in M[1:]:
        f.append(((m - 4) * f[-1] + (w - 4 * c) * f[-2]) / (4 * c + w))
    f = np.array(f)
    left, f = (4 * c + w) * f[-1], f[:-1]                   # what the partner, tied by one hop, has to take up
    size = np.sqrt(f @ f + left ** 2)
    return f / size, float((left / size) ** 2)


def weight(MA, MB, level=1e-3, cA=C, cB=C):
    """What a coat of the given level leaves between the two light halves, over its level, if it joins only the two sheets next to the
    boundary. Both sides are written in their own order, from deep inside to the boundary. Everything else is worked out of the way."""
    def strand(M, c):
        n = len(M)
        H = np.zeros((2 * n + 1, 2 * n + 1))
        H[:2 * n, :2 * n] = core(n, M, c, W)
        H[2 * n - 2:2 * n, -1] = H[-1, 2 * n - 2:2 * n] = UP
        return H
    a, b = strand(MA, cA), strand(MB, cB)
    na, nb = len(a), len(b)
    H = np.zeros((na + nb, na + nb))
    H[:na, :na], H[na:, na:] = a, b
    J = np.zeros((na, nb))
    J[na - 3:na - 1, nb - 3:nb - 1] = level * np.eye(2)
    H[:na, na:], H[na:, :na] = J, J.T
    P = np.zeros((na + nb, 2))
    for M, c, off, j in ((MA, cA, 0, 0), (MB, cB, na, 1)):
        f, _ = deep_half(M, c)
        P[off:off + 2 * len(M), j] = np.outer(f, DOWN).ravel()
        P[off + 2 * len(M), j] = -((M[-1] - 4) * f[-1] + (W - 4 * c) * f[-2])
    P /= np.linalg.norm(P, axis=0)
    assert abs(np.vstack([a @ P[:na, :1], b @ P[na:, 1:]])).max() < 1e-12
    HP = H @ P
    HPP = P.T @ HP
    w = HP - P @ HPP
    K = H - P @ HP.T - HP @ P.T + P @ (HPP + np.eye(2)) @ P.T
    S = la.solve(K, w, assume_a="sym")
    q = la.inv(la.sqrtm(np.eye(2) + S.T @ S))
    return float(abs((q @ (HPP - w.T @ S) @ q)[0, 1]) / level)


def product(step, c=C):
    f, _ = deep_half(side(step), c)
    return float(f[-1] ** 2)


def through(between):
    M = side(thick(between))
    both = np.concatenate([M, 8 - M[::-1]])
    x = np.arange(1, len(both) + 1) - len(M) - .5           # sheets from the boundary, voxel's side below nought
    g, s, f = la.svd(across(both))
    g, f = g[:, -1], f[-1]
    at = lambda v: float(np.interp(-v, -both, x))
    out = {"sheets on each side": len(M), "stores": [float(both[0]), float(both[len(M) - 1]), float(both[len(M)]), float(both[-1])], "levels under 1e-9 of a hop, left-handed and right-handed": [int((s < 1e-9).sum())] * 2,
           "lightest levels": np.sort(s)[:3].tolist(),
           "left half": {"middle and spread, sheets from the boundary": place(f, x), "store passes 4.8 at": at(4.8), "on the voxel's side": float((f[:len(M)] ** 2).sum())},
           "right half": {"middle and spread, sheets from the boundary": place(g, x), "store passes 3.2 at": at(3.2), "on the gap's side": float((g[len(M):] ** 2).sum()), "beats from sheet to sheet": bool((np.sign(g[len(M) + 3:-3]) == -np.sign(g[len(M) + 4:-2])).all())},
           "mirror images to": float(abs(abs(f) - abs(g[::-1])).max())}
    g, s, f = la.svd(across(M))
    out["cut"] = {"lightest levels on one side": np.sort(s)[:3].tolist(), "of the twin on the sheet next to the boundary": float(g[-1, -1] ** 2), "of the light half there": float(f[-1, -1] ** 2)}
    return out


def cut():
    out = {"rows": []}
    for n in (6, 8, 9, 10, 11, 12, 13, 14, 16, 20, 30.2):
        M = side(thick(n))
        f, lost = deep_half(M)
        x = np.arange(len(M), 0, -1) - .5
        w = weight(M, M)
        out["rows"].append({"sheets between half and boundary": n, "sheets on each side": len(M), "weight over level": w, "product of the two amounts": float(f[-1] ** 2), "product over weight, less one": float(f[-1] ** 2 / w - 1),
                            "middle and spread, sheets from the boundary": place(f, x), "taken up by the twin's partner": lost})
    n = float(brentq(lambda n: np.log(product(thick(n)) / SHARE), 6, 25, xtol=1e-10))
    M, near = side(thick(n)), lambda k: product(thick(n + k))
    # the same coat with a sheet taken out or put in on each side, its stores spread as before
    out["electron"] = {"share wanted": SHARE, "sheets between half and boundary": n, "sheets on each side": len(M), "weight over level, whole matrix": weight(M, M), "one sheet less, times": near(-1) / near(0), "one sheet more, over": near(0) / near(1),
                       "for a coat as strong as": {str(l): weight(M, M, l) for l in (1e-6, 1e-3, .01, .1)}, "one sheet, as a step of one over the store": thick(n), "sheets of 9AM in it": thick(n) / OLD,
                       "1 per cent more store on both sides changes the weight by": float(deep_half(M * 1.01)[0][-1] ** 2 / deep_half(M)[0][-1] ** 2)}
    c = float(brentq(lambda c: np.log(product(OLD, c) / SHARE), .03, .11, xtol=1e-12))
    out["sheets of 9AM"] = {"port step wanted": c, "the half sits where the store is": 4 + 8 * c, "sheets between half and boundary": (1 / 4 - 1 / (4 + 8 * c)) / OLD, "weight over level, whole matrix": weight(side(OLD), side(OLD), 1e-3, c, c),
                            "with the port step of 9AM instead": product(OLD)}
    s = np.log(pa_paper.HBARC / pa_paper.D * 1e-9 / 1e9) / np.log(1e3)
    nine = {k: float(np.exp((1 - s) * np.log(a) + s * np.log(b))) for k, (a, b) in pa_paper.HEAVY.items()}
    nine |= dict(zip(("up", "down", "electron"), map(float, pa_paper.couplings(pa_paper.HBARC / pa_paper.D * 1e-9))))
    top = product(thick(1.))
    out["nine, at the voxel's scale: weight over level, sheets between, or port step with the electron's sheets"] = {
        k: [y, float(brentq(lambda n: np.log(product(thick(n)) / y), 1., 25)) if y < top else None, float(brentq(lambda c: np.log(product(thick(n), c) / y), .001, .12)) if y < product(thick(n), .001) else None]
        for k, y in sorted(nine.items(), key=lambda q: -q[1])}
    return out


def speed(f, c=C, hop=1., sign=1):
    """Top speed of a half along the boundary: every sheet carries it with its hops, and the port step too if it goes port by port."""
    return float(hop * (1 + sign * 2 * c * (f[1:] @ f[:-1]) / (f @ f)))


def speeds():
    n = json.load(open(os.path.join(HERE, "out", "cut.json")))["electron"]["sheets between half and boundary"]
    M = side(thick(n))
    f = deep_half(M)[0]
    v = speed(f)
    out = {"sheets between half and boundary": n, "mirror images": {"port by port, top speed": v, "parting": speed(deep_half(M.copy())[0]) / v - 1, "inside the voxel only": 0.}, "one per cent unlike": {}}
    for d in (.01, .001):
        row = {"stores": speed(deep_half(M * (1 + d))[0]), "port step": speed(deep_half(M, C * (1 + d))[0], C * (1 + d)),
               # more hop: stores counted in the new hop are smaller, the through step too, and all motion is faster
               "hops": (lambda g: speed(g, C, 1 + d))(deep_half(M / (1 + d), C, W / (1 + d))[0])}
        out["one per cent unlike"][str(d)] = {k: x / v - 1 for k, x in row.items()}
    d = out["one per cent unlike"]["0.001"]
    out["how alike for 4.7e-25"] = {k: 4.7e-25 / abs(x / .001) for k, x in d.items()}
    both = np.concatenate([M, 8 - M[::-1]])
    g, s, h = la.svd(across(both))
    out["one strand with one and the same step, port by port"] = {"left half": speed(h[-1]), "right half": speed(g[:, -1]), "parting": (speed(h[-1]) - speed(g[:, -1])) / (.5 * (speed(h[-1]) + speed(g[:, -1])))}
    out["one strand whose port step goes through the gaps' ports on the gaps' side"] = {"left half": speed(h[-1]), "right half": 1 - 2 * C * float(np.r_[np.ones(len(M) - 1), 0, -np.ones(len(M) - 1)] @ (g[1:, -1] * g[:-1, -1]))}
    last = json.load(open(os.path.join(HERE, "..", "tie", "depth_4.45.json")))["found"]
    out["section 9DH, both halves on one side"] = {k: {"parting": q["top speed of B's half over A's, less one"], "over 4.7e-25": abs(q["top speed of B's half over A's, less one"]) / 4.7e-25} for k, q in last.items()}
    return out


def deeper():
    """Added after. Section 9AM ends its coat where the store is 5.4 hops; there the half still has some of its height."""
    out = {}
    for deep in (DEEP, 6., 7., 8., 10.):
        make = lambda n: side(thick(n), deep)
        n = float(brentq(lambda n: np.log(deep_half(make(n))[0][-1] ** 2 / SHARE), 6, 25, xtol=1e-10))
        M = make(n)
        f = deep_half(M)[0]
        v = speed(f)
        out["%g" % deep] = {"sheets on each side": len(M), "sheets between half and boundary": n, "height on the innermost sheet over the largest": float(abs(f[0]) / abs(f).max()), "one sheet less, times": float(deep_half(make(n - 1))[0][-1] ** 2 / f[-1] ** 2),
                            "1 per cent more store on the gap's side parts them by": speed(deep_half(M * 1.01)[0]) / v - 1, "the same for the port step": speed(deep_half(M, C * 1.01)[0], C * 1.01) / v - 1, "for the hops": speed(deep_half(M / 1.01, C, W / 1.01)[0], C, 1.01) / v - 1}
    return out


def full(between):
    """The strand that runs through with all eight numbers a sheet, once with one and the same port step and once with the port step going
    through the gaps' own ports on the gaps' side. The hand of a half is the sign of its three motions multiplied, and its speed their size."""
    M = side(thick(between))
    n, N = len(M), 2 * len(M)
    both = np.concatenate([M, 8 - M[::-1]])
    still = coat(N, both, C, W, np.zeros(3))[0]
    bond = coat(2, [0., 0.], 1., 0., np.zeros(3))[0][:8, 8:]             # a bare hop at rest, as the port step has it
    e, u = la.eigh(still)
    o = np.argsort(abs(e))
    P = u[:, o[:4]]
    on = np.zeros(8 * N)
    on[:8 * n] = 1
    s, r = la.eigh(P.conj().T @ (on[:, None] * P))                      # two of them on the gap's side, two on the voxel's
    P = P @ r
    out = {"lightest levels, four and the next": np.sort(abs(e))[:5].tolist(), "share on the voxel's side": s.tolist()}
    q = 1e-4
    for rule in ("one and the same step", "the gaps' own ports on the gaps' side"):
        V = []
        for i in range(3):
            k = q * np.eye(3)[i]
            H = [coat(N, both, C, W, z)[0] for z in (k, -k)]
            if rule != "one and the same step":
                for j, z in enumerate((k, -k)):
                    hop = coat(2, [0., 0.], 1., 0., z)[0][:8, 8:]
                    for l in range(n - 1, N - 1):
                        # at the boundary the motion along it drops out, beyond it turns round
                        turn = C * ((bond - hop) if l == n - 1 else 2 * (bond - hop))
                        H[j][8 * l:8 * l + 8, 8 * l + 8:8 * l + 16] += turn
                        H[j][8 * l + 8:8 * l + 16, 8 * l:8 * l + 8] += turn.conj().T
            V.append(P.conj().T @ (H[0] - H[1]) @ P / (2 * q))
        row = {}
        for name, z in (("gap's side", slice(0, 2)), ("voxel's side", slice(2, 4))):
            v = [x[z, z] for x in V]
            size = [float(np.sqrt(np.trace(x @ x).real / 2)) for x in v]
            hand = float((np.trace(v[0] @ v[1] @ v[2]) / 2j).real / np.prod(size))
            row[name] = {"hand": hand, "top speed over a single sheet's": [x / (4 / 3) for x in size]}
        out[rule] = row
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    r = globals()[a[0]](*[float(x) for x in a[1:]])
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    json.dump(r, open(os.path.join(HERE, "out", "_".join(a) + ".json"), "w"), indent=1)
    print(json.dumps(r, indent=1)[:6000])
