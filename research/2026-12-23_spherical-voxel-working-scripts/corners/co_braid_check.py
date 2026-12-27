"""The points of the independent check of section 9MD, tried again another way (27 December 2026).

Usage: co_braid_check.py        ten seconds; writes out/braid_check.json

Click: what an end that crosses a port does to the half unit of turning at a corner, a third of a turn about that seam, forward if the number of ends there
was even, back if it was odd. T2, T3, T4, T5, T16 are the check's names for its points.
"""
import collections
import itertools

import numpy as np

from co_common import save

SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
PORTS = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]) / np.sqrt(3)
THIRD, SIXTH = 2 * np.pi / 3, np.exp(1j * np.pi / 3)


def turn(n, angle):
    return np.cos(angle / 2) * np.eye(2) - 1j * np.sin(angle / 2) * np.tensordot(n, SIGMA, 1)


ON = [turn(n, THIRD) for n in PORTS]
BACK = [a.conj().T for a in ON]
PAIRS = list(itertools.permutations(range(4), 2))


def off(a, b):
    return float(np.abs(a - b).max())


def orders():
    """T2: the braid rule between clicks as such, and run in the order in which ends can come and go."""
    def name(m):
        return tuple(np.round(np.r_[m.real.ravel(), m.imag.ravel()], 6) + 0.)
    even, odd, size = {name(np.eye(2)): np.eye(2)}, {}, None
    while size != (len(even), len(odd)):
        size = len(even), len(odd)
        odd.update({name(a @ m): a @ m for m in even.values() for a in ON})
        even.update({name(b @ m): b @ m for m in odd.values() for b in BACK})
    return dict(all_forward_differ_by=max(off(ON[i] @ ON[j] @ ON[i], ON[j] @ ON[i] @ ON[j]) for i, j in PAIRS),
                as_ends_go_is_minus_one_click_through_the_middle_port=max(off(ON[i] @ BACK[j] @ ON[i], -ON[j]) for i, j in PAIRS),
                as_ends_go_the_two_orders_differ_by_at_least=min(off(ON[i] @ BACK[j] @ ON[i], ON[j] @ BACK[i] @ ON[j]) for i, j in PAIRS),
                turns_reached_from_rest=dict(even=len(even), odd=len(odd), of=24),
                pairs_of_different_even_ones_that_obey_the_rule=sum(off(x @ y @ x, y @ x @ y) < 1e-9 for x, y in itertools.permutations(even.values(), 2)))


def any_two(rng):
    """T3: two halves are three thirds for a half and a third of a turn about any axes."""
    v = rng.normal(size=(200, 2, 3))
    v /= np.linalg.norm(v, axis=2)[:, :, None]
    return max(off(turn(x, np.pi) @ turn(x, np.pi), np.linalg.matrix_power(turn(y, THIRD), 3)) for x, y in v)


def rounds(path, f):
    z = f(path[:, 0], path[:, 1])
    step = np.angle(z[1:] / z[:-1])
    return None if np.abs(z).min() < 1e-6 or np.abs(step).max() > 2 else int(abs(round(step.sum() / 2 / np.pi)))


def dials(rng, many=300):
    """T4: rounds of the two dials for in by the first port and out by the second, in one go and with a stop, by how far the half unit points off the axis."""
    def seams(u, v):
        return u ** 8 + 14 * u ** 4 * v ** 4 + v ** 8

    def between(u, v):
        return u ** 12 - 33 * u ** 8 * v ** 4 - 33 * u ** 4 * v ** 8 + v ** 12
    both = BACK[1] @ ON[0]
    axis = np.array([(.5j * np.trace(both @ s)).real for s in SIGMA])
    assert off(turn(axis, np.pi), both) < 1e-9
    out = {}
    for degrees in (0, 10, 15, 15.7, 16.5, 20, 30, 44):
        go, stop = collections.Counter(), collections.Counter()
        for _ in range(many):
            side = np.cross(axis, rng.normal(size=3))
            way = np.cos(np.radians(degrees)) * axis + np.sin(np.radians(degrees)) * side / np.linalg.norm(side)
            start = np.linalg.eigh(np.tensordot(way, SIGMA, 1))[1][:, 1]
            one = np.array([turn(axis, x) @ start for x in np.linspace(0, np.pi, 400)])
            first = [turn(PORTS[0], x) @ start for x in np.linspace(0, THIRD, 300)]
            two = np.array(first + [turn(PORTS[1], -x) @ first[-1] for x in np.linspace(0, THIRD, 300)[1:]])
            for path, count in ((one, go), (two, stop)):
                count[str((rounds(path, seams), rounds(path, between)))] += 1
        out[degrees] = dict(in_one_go=dict(go), with_a_stop=dict(stop))
    return out


def kept():
    """T5: what no crossing at a corner changes. Four seams lit or dark, ends even or odd, half a unit. Looked for among all products of signs of lit
    seams, even or odd, and a direction."""
    lit, flip, one = np.diag([1., -1]), np.array([[0, 1.], [1, 0]]), np.eye(2)

    def many(*parts):
        out = np.eye(1)
        for p in parts:
            out = np.kron(out, p)
        return out
    comes, goes = np.array([[0, 0], [1., 0]]), np.array([[0, 1.], [0, 0]])
    cross = [many(*[flip if b == a else one for b in range(4)], comes, ON[a]) + many(*[flip if b == a else one for b in range(4)], goes, BACK[a]) for a in range(4)]
    basis = [many(*[lit if x else one for x in z], np.diag([1. - p, p]), np.eye(2) if s == 3 else SIGMA[s])
             for z in itertools.product((0, 1), repeat=4) for p in (0, 1) for s in range(4)]
    M = np.array([np.concatenate([(b @ v - v @ b).ravel() for v in cross]) for b in basis]).T
    number = int((np.linalg.eigvalsh(M.conj().T @ M) < 1e-9).sum())
    return dict(independent_things_kept=number, of_these_even_or_odd_lit_seams_and_ends=2, left_for_a_half_unit_of_its_own=number // 2)


# ---------------------------------------------------------------- T16: the map of a corner's states

def left(u, v):                                       # kept by a click with a sixth of a cycle
    return u ** 4 - 2j * np.sqrt(3) * u ** 2 * v ** 2 + v ** 4


def port(u, v):                                       # nought if the half unit points along a port
    return u ** 4 + 2j * np.sqrt(3) * u ** 2 * v ** 2 + v ** 4


def six(u, v):                                        # kept as well
    return u * v * (u ** 4 - v ** 4)


SQUARE = -12j * np.sqrt(3)                            # port^3 = left^3 - SQUARE six^2: states along a port are the trefoil left^3 = SQUARE six^2


def loop(start, run, phase, many=220):
    out = []
    for p, way in run:
        out += [turn(PORTS[p], way * x * THIRD) @ start * SIXTH ** (x * way * phase) for x in np.linspace(0, 1, many)[:-1]]
        start = turn(PORTS[p], way * THIRD) @ start * SIXTH ** (way * phase)
    return np.array(out + [start])


CROSS = {1: ([[1, 1], [0, 1]], [[1, -1], [0, 1]]), 2: ([[1, 0], [-1, 1]], [[1, 0], [1, 1]])}


def strands(path):
    """A place off the trefoil is three points in a plane that don't meet, the roots of x^3 - 3 left x + 2 root(SQUARE) six. How they run round each other, as a
    table of whole numbers, and the number of crossings, back ones as minus."""
    a, b = left(path[:, 0], path[:, 1]), six(path[:, 0], path[:, 1])
    now = []
    for x, y in zip(a, b):
        r = np.roots([1, 0, -3 * x, 2 * np.sqrt(SQUARE) * y])
        now.append(r if not now else min((r[list(o)] for o in itertools.permutations(range(3))), key=lambda q: np.abs(q - now[-1]).max()))
    now = np.array(now) * np.exp(.37j)
    apart = np.array([min(abs(x[0] - x[1]), abs(x[0] - x[2]), abs(x[1] - x[2])) for x in now])
    if (np.abs(np.diff(now, axis=0)).max(1) > .5 * apart[1:]).any():
        return None
    order, table, total = list(np.argsort(now[0].real)), np.eye(2, dtype=object), 0
    for x in now[1:]:
        while True:
            k = next((k for k in (0, 1) if x[order[k]].real > x[order[k + 1]].real), None)
            if k is None:
                break
            i, j = order[k], order[k + 1]
            forward = x[i].imag < x[j].imag
            table, total = table.dot(np.array(CROSS[k + 1][0 if forward else 1], object)), total + (1 if forward else -1)
            order[k], order[k + 1] = j, i
    return table, total


def trades(rng, many=250):
    """T16: two electrons trade places at a corner, each click turned steadily. A table with the trace -2 is once along the trefoil and some turns round it."""
    s = rng.normal(size=2) + 1j * rng.normal(size=2)
    k = ON[0] @ s * SIXTH
    assert abs(left(*k) / left(*s) - 1) < 1e-9 and abs(six(*k) / six(*s) - 1) < 1e-9 and abs(port(*s) ** 3 - left(*s) ** 3 + SQUARE * six(*s) ** 2) < 1e-9
    table, total = strands(np.exp(1j * np.pi * np.linspace(0, 1, 900))[:, None] * np.array([.8, .6j]))
    out = dict(half_a_cycle_of_its_own_phase=dict(table=[[int(x) for x in r] for r in table], crossings=total))
    for phase in (1, 0):
        count = collections.Counter()
        for _ in range(many):
            s = rng.normal(size=2) + 1j * rng.normal(size=2)
            i, j, k = rng.permutation(4)[:3]
            got = strands(loop(s / np.linalg.norm(s), [(i, 1), (j, -1), (k, 1), (i, -1), (j, 1), (k, -1)], phase))
            count["left out, too near the trefoil" if got is None else f"trace {got[0][0, 0] + got[0][1, 1]}, turns round it {(abs(got[1]) - 6) // 3 * 3:+d}"] += 1
        out["with a sixth of a cycle a click" if phase else "without"] = dict(count)
    return out


if __name__ == "__main__":
    rng = np.random.default_rng([157, 13, 12])
    found = dict(T2=orders(), T3_two_halves_less_three_thirds=any_two(rng), T4=dials(rng), T5=kept(), T16=trades(rng))
    save("braid_check.json", found)
    for name, x in found.items():
        print(name, x if not isinstance(x, dict) else "")
        for k, v in x.items() if isinstance(x, dict) else ():
            print("   ", k, v)
