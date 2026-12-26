"""What may a pair of halves cost a voxel before the vacuum full of footprints is no longer the lower one? (Q2149)

Usage: ev_cost.py ask <kelvin|seed> <alike|area> <price over light's>          the sea's answers at one price, kept in a file
       ev_cost.py level <kelvin|seed> <alike|area> <kinds,...> <rule,...>       the cost at which the two vacua are level (rules: fixed, flywheel)
       ev_cost.py ledger <kelvin|seed> <alike|area> <kinds> <joules>            where the energy goes at a given fixed price
       ev_cost.py next <alike|area>                                             what the next order adds to both vacua, Kelvin's foam, one kind (after its level)
       ev_cost.py corner                                                        both sums with a fixed price against all states of four voxels
Two rules for the cost c of two more halves on a voxel. Fixed: every half costs c/2, so a lit wall costs c. Flywheel: the voxel's halves add up
to one turning J, which costs J (J + 1) hops over the inertia, and two halves that know nothing of each other cost c = 3/2 hops over it.
Sums as in sections 9PM to 9PO (footprints/, topspeed/ts_foams.py, flywheel/fw_foams.py), steps at Kelvin's cap, with the time integrals carried
on to 45, since one kind alone lets a wall that is turned over live long. The price is the one at which the electron's steps, over walls that are
no longer quite open, just take it away (as in topspeed/ts_still.py). With a fixed price that is all, since the electron's own half costs the same
wherever it is. With a flywheel its own half also turns against the halves on its voxel. That is little for one kind (this script has 22.1 and
20.4 hbar d / c on Kelvin's foam, flywheel/fw_alone.py with the electron's own level 21.9 and 20.2) and far too much for twenty-four: ev_flywheel.py.
"""
import pickle
import sys

import numpy as np

from ev_common import BEAT, CAP, OUT, Sea, foam, load, save     # first: it knows where the other folders are
import ts_foams                                                     # noqa: E402

REACH = 45.
ts_foams.TAUS = np.r_[0., np.geomspace(2e-3, REACH, 44)]
ts_foams.SHORT = np.r_[0., np.geomspace(1e-4, REACH, 900)]
from fp_full import star as old_star                                # noqa: E402
from ts_common import star                                          # noqa: E402
from ts_foams import Asked                                          # noqa: E402
from ts_still import one_wall                                       # noqa: E402
import fp_dark                                                      # noqa: E402

GRID = (.90, .94, .98, 1.02)                                       # prices over light's


def setting(which, kind, draw=60, seed=3):
    sea = Sea(foam(which, 3), kind == "area", CAP[kind])
    some, own = np.sort(np.random.default_rng(seed).choice(sea.nw, draw, replace=False)), None
    if which == "kelvin":
        corners = np.diff(sea.f.d1.tocsc().indptr)
        some = np.r_[np.flatnonzero(corners == 4)[:3], np.flatnonzero(corners == 6)[:4]]
        own = [np.arange(3), np.arange(3, 7)]
    return sea, some, own


def kept(which, kind, x):
    return OUT.parent / "kept" / f"asked_{which}_{kind}_{x}.pkl"


def ask(which, kind, x):
    sea, some, own = setting(which, kind)
    a = Asked(sea, sea.light_price() * x, some)
    if own:
        a.own_sorts = own
    p = kept(which, kind, x)
    p.parent.mkdir(exist_ok=True)
    p.write_bytes(pickle.dumps(a))
    tail = max(float(np.exp(f(REACH)) / max(-f(REACH, 1), 1e-9) / np.trapezoid(np.exp(f(ts_foams.SHORT)), ts_foams.SHORT)) for f in a.logs[:len(some)])
    print("foam %s, %s: price %.4f (%.2f of light's); of one kind's time integrals at most %.1e lies beyond the reach" % (which, kind, a.E, x, tail))


def rates(a, N):
    """What it costs to turn over, and to shut, each of the walls that were asked."""
    t, k = ts_foams.SHORT, len(a.some)
    x = np.array([1 / np.trapezoid(np.exp(N * f(t)), t) for f in a.logs])
    return x[:k], x[k:]


def fixed(a, N, c):
    """The full vacuum, a voxel, if every lit wall costs c and nothing turns; and how open the walls are, by their strengths."""
    over, _ = rates(a, N)
    t = a.sea.t[a.some]
    return N * a.level + a.sea.nw / a.sea.n * (c / 2 + (over / 2 - np.hypot(over, c) / 2).mean()), float((t * over / np.hypot(over, c)).sum() / t.sum())


def flywheel(a, N, c):
    """The same if the voxel's halves add up to one turning, as in Asked.sums, with the openness of the walls beside it."""
    A, t = c / 1.5, a.sea.t[a.some]
    over, shut = rates(a, N)
    parts = a.sums(N, A, 0., parts=True)                                                    # sets a.sorts and a.ns
    x = star(a.ns, [1 / np.mean(1 / over[g]) for g in a.sorts], [1 / np.mean(1 / shut[g]) for g in a.sorts], A)
    openness = over / np.hypot(over, c)
    for g, n, o, s in zip(a.sorts, a.ns, x["over"], x["shut"]):
        mean = 1 / np.mean(1 / over[g])
        openness[g] -= 2 * (mean / np.hypot(mean, c) - (1 - 2 * o / n - s / n))             # what the wall loses beyond being alone, at both of its voxels
    return parts["rings"], float((t * openness).sum() / t.sum())


def lead(seas, rule, N, c):
    """By how much the full vacuum lies lower, and the price. c in pairs."""
    sea, light = seas[0].sea, seas[0].sea.light_price()
    E = np.array([a.E for a in seas])
    full, open_ = np.array([dict(fixed=fixed, flywheel=flywheel)[rule](a, N, c) for a in seas]).T
    off = np.polyfit(E, E - light * open_, 2)                                               # nought where the steps just take the price away
    price = min((x.real for x in np.roots(off) if abs(x.imag) < 1e-9), key=lambda x: abs(x - light * open_[len(E) // 2]))
    top = np.polyval(np.polyfit(E, full, 2), price)
    if rule == "fixed":                                 # nothing turns: leave out what units win by turning against each other
        keep, fp_dark.voxel = fp_dark.voxel, lambda *x, **y: 0.
        d = fp_dark.dark(sea, price, N, c / 1.5, draws=3)
        fp_dark.voxel = keep
        low = sum(one_wall(price, c, N, t, int(min(8, 4 * N))) for t in sea.t) / sea.n + d["more_walls"] + d["rings"]
    else:
        low = fp_dark.dark(sea, price, N, c / 1.5, draws=3)["best"]
    return float(low - top), float(price), float(price / light)


def ledger(seas, N, c, price, low):
    """Where the energy goes with a fixed price, in pairs a voxel: put into the halves at every second wall, back from walls that are not lit half
    of the time, and brought by round trips of the kinds, less what these bring in the dark vacuum."""
    E, walls = np.array([a.E for a in seas]), seas[0].sea.nw / seas[0].sea.n
    over = np.array([rates(a, N)[0] for a in seas])
    back = (np.hypot(over, c) - over).mean(1) / 2 * walls
    trips = -N * np.array([a.level for a in seas])
    at = lambda y: float(np.polyval(np.polyfit(E, y, 2), price))
    return dict(put_in=walls * c / 2, back=at(back), trips=at(trips), trips_dark=-low)


def level(which, kind, kinds, rules):
    seas = [pickle.loads(kept(which, kind, x).read_bytes()) for x in GRID]
    beat, out = 2 * seas[0].sea.hop, []
    for N in kinds:
        for rule in rules:
            tried, c = [], (.030 * N ** .98 if rule == "fixed" else .034 * N ** 1.15) * beat
            for _ in range(7):
                y, price, nearest = lead(seas, rule, N, c)
                tried.append((c, y, price, nearest))
                print("    %g kinds, %s, %.4f beats: lead %+.4f, price %.3f (%.3f of light's)" % (N, rule, c / beat, y, price, nearest), flush=True)
                if abs(y) < 4e-3 * N ** .5:
                    break
                lo, hi = [t for t in tried if t[1] > 0], [t for t in tried if t[1] <= 0]
                if lo and hi:
                    a, b = max(lo), min(hi)
                    c = a[0] + (b[0] - a[0]) * min(max(a[1] / (a[1] - b[1]), .1), .9)
                else:
                    c *= 1.2 if y > 0 else 1 / 1.2
            c, y, price, nearest = min(tried, key=lambda t: abs(t[1]))
            out.append(dict(foam=which, walls=kind, kinds=N, rule=rule, cost=c / beat, joule=c / beat * BEAT, inertia=.75 * beat / c, lead=y, price=price, nearest=nearest, tried=tried,
                            ledger=ledger(seas, N, c, price, float(np.polyval(np.polyfit([a.E for a in seas], [fixed(a, N, c)[0] for a in seas], 2), price)) + y) if rule == "fixed" else None))
            print("foam %-6s %-5s %2g kinds, %-8s: level at %.4f beats a pair = 1/%.1f = %.0f J (inertia %.2f), lead there %+.4f, price %.3f pairs" % (
                which, kind, N, rule, c / beat, beat / c, c / beat * BEAT, .75 * beat / c, y, price), flush=True)
    assert "flywheel" not in rules or max(kinds) <= 2, "ev_flywheel.py has the flywheel with more kinds"
    save("cost_%s_%s_%s_%s.json" % (which, kind, "_".join("%g" % n for n in kinds), "_".join(rules)), out)


def ledger_at(which, kind, N, joule):
    seas = [pickle.loads(kept(which, kind, x).read_bytes()) for x in GRID]
    beat = 2 * seas[0].sea.hop
    y, price, _ = lead(seas, "fixed", N, joule / BEAT * beat)
    full = float(np.polyval(np.polyfit([a.E for a in seas], [fixed(a, N, joule / BEAT * beat)[0] for a in seas], 2), price))
    x = dict(foam=which, walls=kind, kinds=N, joule=joule, lead=y, price=price, pair_in_joules=BEAT / beat, **ledger(seas, N, joule / BEAT * beat, price, full + y))
    print("foam %s, %s, %g kinds, two more cost %g J: put in %.0f J a voxel, back %.0f, round trips bring %.0f against %.0f in the dark vacuum, stored less %.0f J (%.3f pairs)" % (
        which, kind, N, joule, *(x[k] * x["pair_in_joules"] for k in ("put_in", "back", "trips", "trips_dark", "lead")), y), flush=True)
    save("ledger_%s_%s_%g_%g.json" % (which, kind, N, joule), x)


def next_order(kind):
    """Added after the lines. The full vacuum's sum with a fixed price is right to the third power of the cost: every wall for itself. The fourth has
    pairs of walls turned over at once, which cost less than two single ones if they share a seam. (Three at once count for nothing only on a voxel
    with three walls, as at the corner.) 54 voxels, by what the patterns cost at rest, put on the scale of the walls' own times. The dark vacuum's
    rings stop at the second power of what a seam holds. The fourth has the same seam twice, two seams with a wall in common (four walls lit, not
    six), and the four round a corner, which together change nothing."""
    from ev_rings import Walls
    at = next(x for p in sorted(OUT.glob("cost_kelvin_%s_1*fixed.json" % kind)) for x in load(p.name) if x["kinds"] == 1)
    sea, asked = Walls("kelvin", 54, kind == "area", CAP[kind]), [pickle.loads(kept("kelvin", kind, x).read_bytes()) for x in GRID]
    c, E, one = at["cost"] * 2 * asked[0].sea.hop, at["price"], np.ones(sea.nw)
    corners, own = np.diff(sea.f.d1.tocsc().indptr), np.array([rates(a, 1)[0] for a in asked])
    own = {k: float(np.interp(E, [a.E for a in asked], own[:, g].mean(1))) for k, g in ((4, asked[0].own_sorts[0]), (6, asked[0].own_sorts[1]))}
    best = sea.level(E, one)

    def cost(walls):
        u = one.copy()
        u[walls] = -1
        return sea.level(E, u) - best

    first = {k: int(np.flatnonzero(corners == k)[0]) for k in (4, 6)}
    rest, more = {k: cost([w]) for k, w in first.items()}, 0.
    for (k, w), share in zip(first.items(), (3, 4)):                                        # walls of each sort a voxel
        for v in set(range(sea.nw)) - {w}:
            a, b = own[k], own[int(corners[v])]
            pull = (cost([w, v]) - rest[k] - rest[int(corners[v])]) * (a + b) / (rest[k] + rest[int(corners[v])])
            more -= share / 2 * (c / 2) ** 4 * (1 / a + 1 / b) ** 2 * (1 / (a + b + pull) - 1 / (a + b))
    lit, of = sea.nw / sea.n * c / 2, sea.f.d1.tocsr()
    hold = np.array([fp_dark.seam_hold(E, sea.t[w], sea.ratio) for w in of.indices.reshape(-1, 3)]) * 2 * E / (2 * E + c) * E / (E + c)
    h, common = hold ** 2, abs(of) @ abs(of).T                                              # common: walls that two seams share, three with itself
    dark = float((5 * h @ h - h @ (common @ h)) / 54 - 2 / 3 * hold[sea.f.seams].prod(1).sum()) / c ** 3 / sea.n
    here, beyond = (lead(asked, "fixed", 1, x * c)[0] for x in (1., 1.1))
    shift = (more - dark) * .1 / (beyond - here)                                             # by how much the cost at which the two are level moves
    print("Kelvin's foam, %s, one kind, two more cost %.4f pairs: the lit walls cost %.4f a voxel, the next order adds %+.5f, %+.1f in 100 of that, and to the dark vacuum %+.5f; the level moves by %+.1f in 100" % (
        kind, c, lit, more, 100 * more / lit, dark, 100 * shift), flush=True)
    save("next_%s.json" % kind, dict(walls=kind, cost=c, price=E, lit_walls=lit, next=more, share=more / lit, dark=dark, shift=shift, seam_holds=float(hold.mean()), at_rest=rest, own=own))


def corner():
    import fp_corner as fc
    import scipy.sparse as sp
    import scipy.sparse.linalg as spl
    from scipy.interpolate import CubicSpline
    C, sea, out = fc.Corner(), fc.Piece(), []
    signs = np.array(np.meshgrid(*[(1., -1.)] * 6)).reshape(6, -1).T
    lit = sum((C.rest // 5 ** (5 - w) % 5 > 0).astype(float) for w in range(6))
    t = np.r_[0., np.geomspace(1e-4, 200., 4000)]
    for E in (3.3, 4.):
        logs, _ = sea.answers(E, [{0: -1.}], fc.TAUS)
        f = CubicSpline(fc.TAUS, .5 * logs[0])
        log = np.where(t < fc.TAUS[-1], f(np.minimum(t, fc.TAUS[-1])), f(fc.TAUS[-1]) + f(fc.TAUS[-1], 1) * (t - fc.TAUS[-1]))
        over, state = 1 / np.trapezoid(np.exp(log), t), None
        apart = np.mean([sea.level(E, s) for s in signs]) - 6 * fp_dark.two_voxels(E, 1., 1.)     # what walls take from each other, for a kind with an opposite
        for share in (.05, .1, .2, .25, .3, .5, .8, 1.2):
            c = share * over
            level, state = spl.eigsh(E * C.count + C.moves + sp.diags(c * lit), k=1, which="SA", tol=1e-9, v0=state)
            state = state[:, 0]
            mine = .5 * sea.level(E) + 6 * (c / 2 + over / 2 - np.hypot(over, c) / 2)
            loose = 2 * E / (2 * E + c)                                                      # next to nothing lit, the recipe of fp_dark.py for half a kind
            below = 6 * one_wall(E, c, .5, 1., 2) + .5 * apart * loose - 4 * (.5 * fp_dark.seam_hold(E, np.ones(3), 1.) * loose * E / (E + c)) ** 2 / (3 * c)
            time = float((np.abs(state) ** 2) @ lit) / 6
            out.append(dict(price=E, share=share, cost=c, exact=float(level[0]), sum=float(mine), miss=float((mine - level[0]) / (3 * c)), dark=float(below), lit=time))
            print("price %.1f, a wall turned over costs %.4f; lit wall %.2f of that: exact %.5f, sum %.5f, off by %+.1f in 100 of what the lit walls cost; dark %.5f; walls lit %.3f of the time" % (
                E, over, share, level[0], mine, 100 * out[-1]["miss"], below, time), flush=True)
    save("cost_corner.json", out)


if __name__ == "__main__":
    a = sys.argv[1:]
    which = None if len(a) < 3 else a[1] if a[1] == "kelvin" else int(a[1])
    if a[0] == "next":
        next_order(a[1])
    elif a[0] == "ask":
        ask(which, a[2], float(a[3]))
    elif a[0] == "ledger":
        ledger_at(which, a[2], float(a[3]), float(a[4]))
    elif a[0] == "level":
        level(which, a[2], [float(x) for x in a[3].split(",")], a[4].split(","))
    else:
        corner()
