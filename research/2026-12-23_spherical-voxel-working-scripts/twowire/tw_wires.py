"""A line of flow as a pair of wires, with a current out along one edge of a strip and back along the other: does the rule that a
full twist counts minus tie an electron's spin to its motion?

Usage: tw_wires.py <command> [arguments] <folder for the output>
  links <first> <last>        lines first..last on the calculated four-port surface: how often their two wires are linked (Q422)
  corners <J/G> <h/K> <keep>  an endless line: does running time backward twice count minus at an end (Q423)
  small <what> <seed> <keep>  the same with a random addition; what tells the edges apart: current or charge (Q424)
  open <what> <first> <last>  open lines of eight pieces with random additions: their lowest levels (Q424)
  limp <root> <D> <keep> <patience>  an endless strip that can take any angle about its line (Q425)
  tie                         an end on a flat patch with random hops (Q426)
  walk                        an end that moves by one wire stepping over the other (Q427)
  light                       closed and open lines with the rule and without it (Q428)
<keep> is the number of states kept at a cut, <patience> how many times longer than usual the line is relaxed. Strengths are in units of G, for limp in turning units of a piece.
Every place of a line holds one piece and the joint that follows it: sense s = +1, -1, then no crossing, crossing."""
import json, os, sys
import numpy as np
import scipy.linalg as sla
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from scipy.special import j1

ONE, X, Y, Z = np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1.0, -1])


def times(*parts):
    """Product of operators that act on different two-state parts, in order."""
    out = np.eye(1)
    for part in parts:
        out = np.kron(out, part)
    return out


def name_of(number):
    return ("%.2f" % number).replace(".", "p")


def save(folder, name, data):
    path = os.path.join(folder, name + ".json")
    with open(path, "w") as f:
        json.dump(data, f, indent=1)
        f.write("\n")
    print(name, json.dumps(data)[:1100])


# ---------------------------------------------------------------- endless lines
def endless(h, keep, seed=11, turns=None, patience=1):
    """Lowest state of an endless line with the coupling h between every two neighboring places, by relaxing it (imaginary time) with
    a limited number of states at each cut; the last sweeps do not relax, they only bring the tensors to their standard form.
    turns: if h keeps the sum of these numbers, one for each state of a place, the line is kept in a state with a sharp sum on either
    side of every cut, so that nothing can freeze only because too few states are kept. Returns the tensors B of two neighboring
    places (right-normalized), the weights at the cut left of each, and the sums at the first cut."""
    d = int(round(np.sqrt(h.shape[0])))
    if turns is None:
        rng = np.random.default_rng(seed)
        B = [rng.normal(size=(1, d, 1)) + 1j * rng.normal(size=(1, d, 1)) for _ in range(2)]
        B = [t / np.linalg.norm(t) for t in B]
    else:
        B = [(np.asarray(turns) == 0).astype(float).reshape(1, d, 1) for _ in range(2)]
    weights, sums = [np.ones(1), np.ones(1)], [np.zeros(1, int), np.zeros(1, int)]

    def parted(whole, a_sums, b_sums):
        """The largest weights and the right-hand states of a line cut in two."""
        if turns is None:
            _, s, v = sla.svd(whole, full_matrices=False, lapack_driver="gesdd", check_finite=False)
            return s, v, np.zeros(len(s), int)
        rows, columns = (a_sums[:, None] + turns).reshape(-1), (b_sums - np.asarray(turns)[:, None]).reshape(-1)
        s_all, v_all, q_all = [], [], []
        for q in np.unique(rows):
            r, c = np.nonzero(rows == q)[0], np.nonzero(columns == q)[0]
            if len(c):
                _, s, v = sla.svd(whole[np.ix_(r, c)], full_matrices=False, lapack_driver="gesdd", check_finite=False)
                wide = np.zeros((len(s), whole.shape[1]))
                wide[:, c] = v
                s_all.append(s), v_all.append(wide), q_all.append(np.full(len(s), q))
        s, v, q = np.concatenate(s_all), np.concatenate(v_all), np.concatenate(q_all)
        order = np.argsort(-s)[: 4 * keep]
        return s[order], v[order], q[order]

    for tau, count in ((0.1, 600 * patience), (0.03, 400), (0.01, 500), (0, 40)):
        full, half = sla.expm(-tau * h).reshape(d, d, d, d), sla.expm(-tau / 2 * h).reshape(d, d, d, d)
        for step in range(count):
            for gate, i in [(half if step == 0 else full, 0), (full, 1)] + ([(half, 0)] if step == count - 1 else []):
                j = 1 - i
                pair = np.tensordot(B[i], B[j], (2, 0))
                pair = np.tensordot(gate, pair, ((2, 3), (1, 2))).transpose(2, 0, 1, 3)
                a, _, _, b = pair.shape
                s, v, q = parted((weights[i][:, None, None, None] * pair).reshape(d * a, d * b), sums[i], sums[i])
                m = min(keep, int((s > 1e-10 * s[0]).sum()))
                s = s[:m] / np.linalg.norm(s[:m])
                B[j] = v[:m].reshape(m, d, b)
                weights[j], sums[j] = s, q[:m]
                new = np.tensordot(pair, B[j].conj(), ((2, 3), (1, 2)))
                B[i] = new / np.linalg.norm(weights[i][:, None, None] * new)
    return B, weights, sums[0]


def carried(B, C):
    """What passes one repeat of the line from right to left, between the line with tensors B and the same line with tensors C."""
    m = B[0].shape[0]

    def carry(vec):
        x = vec.reshape(m, m)
        for b, c in zip(reversed(B), reversed(C)):
            x = np.tensordot(np.tensordot(b, x, (2, 0)), c.conj(), ((1, 2), (1, 2)))
        return x.reshape(-1)

    return spl.LinearOperator((m * m, m * m), carry, dtype=complex)


def largest(operator, count, seed):
    """The largest count of what an operator does, by size, with one state for the first. Small ones are worked in full."""
    size = operator.shape[0]
    if size <= 400:
        values, vectors = np.linalg.eig(np.array([operator.matvec(e) for e in np.eye(size, dtype=complex)]).T)
        order = np.argsort(-abs(values))
        values = np.append(values[order], np.zeros(count))[:count]
        return values, vectors[:, order[0]]
    start = np.eye(int(np.sqrt(size))).reshape(-1) + 1e-3 * np.random.default_rng(seed).normal(size=size)
    values, vectors = spl.eigs(operator, k=count, which="LM", v0=start + 0j)
    order = np.argsort(-abs(values))
    return values[order], vectors[:, order[0]]


def fading(B, sums):
    """How fast a mark that carries one unit of turning fades along the line, per piece: the slowest rate and the next one. Kept
    states make a line forget too soon. The rate for all states is where the slowest one goes as the two rates close up."""
    m = B[0].shape[0]
    a, b = np.nonzero(sums[:, None] - sums[None, :] == 1)
    whole = carried(B, B)

    def act(vec):
        x = np.zeros((m, m), complex)
        x[a, b] = vec.reshape(-1)
        return whole.matvec(x.reshape(-1)).reshape(m, m)[a, b]

    values = spl.eigs(spl.LinearOperator((len(a),) * 2, act, dtype=complex), k=2, which="LM", v0=np.random.default_rng(6).normal(size=len(a)) + 0j, return_eigenvectors=False)
    return sorted(float(-np.log(abs(v)) / len(B)) for v in values)


def read_line(B, weights, backward):
    """Runs time backward on the line and compares. backward: what it does at one place, before complex conjugation. Returns how well
    the line reads the same (1 is the same), the sign with which running time backward twice counts at a cut (-1: the end has two
    states that nothing small can part; +1: it has not), and what is left of a mark one repeat further on. Where that is near 1 the
    line is of two minds between two standing patterns, and the sign means nothing."""
    m = B[0].shape[0]
    back = [np.einsum("st,atb->asb", backward, b.conj()) for b in B]
    same, vec = largest(carried(B, back), 1, 5)
    x = vec.reshape(m, m)
    w = weights[0] ** 2
    x = x / np.sqrt(np.sum(w[:, None] * abs(x) ** 2))
    left = largest(carried(B, B), 2, 6)[0]
    return float(abs(same[0])), float(np.real(np.sum(w * np.diag(x @ x.conj())))), float(abs(left[1]) / abs(left[0]))


def mean(B, weights, operator):
    """Mean of an operator at one place, for the two places of a repeat."""
    out = []
    for w, b in zip(weights, B):
        t = w[:, None, None] * b
        out.append(float(np.real(np.vdot(t, np.einsum("st,atb->asb", operator, t)) / np.vdot(t, t))))
    return out


def coupling(G, h, J, K):
    """The four terms of the test note between two neighboring places: sense, joint, sense, joint. What sits at one place is shared
    evenly between the two couplings that touch it."""
    return (-G * times(ONE, Y, X, Y) - K * times(Z, Z, Z, ONE) - h / 2 * (times(X, ONE, ONE, ONE) + times(ONE, ONE, X, ONE))
            - J / 2 * (times(ONE, Z, ONE, ONE) + times(ONE, ONE, ONE, Z)))


BACKWARD = {"current": times(X, ONE).real, "charge": np.eye(4)}  # running time backward at one place: this and complex conjugation


def line_report(B, weights, what):
    same, sign, left = read_line(B, weights, BACKWARD[what])
    return dict(reads_same_backward=same, backward_twice=sign, mark_left_after_two_pieces=left, sense=mean(B, weights, times(Z, ONE)), hand=mean(B, weights, times(ONE, Y)),
                states=len(weights[0]), smallest_weight=float(weights[0][-1]))


def run_corners(stiff, loose, keep, folder):
    B, weights, _ = endless(coupling(1.0, loose, stiff, 1.0), keep)
    save(folder, "corners_%s_%s_%d" % (name_of(stiff), name_of(loose), keep), dict(crossing_over_turning=stiff, reversing_over_cut=loose, keep=keep, **line_report(B, weights, "current")))


def addition(rng, what, size, last=False):
    """A random term on two neighboring places that reads the same when time runs backward, scaled by its largest level. last: the
    second piece is the last of its line, with no joint after it."""
    back = np.kron(BACKWARD[what], BACKWARD[what]) if not last else np.kron(BACKWARD[what], X if what == "current" else ONE)
    m = rng.normal(size=back.shape) + 1j * rng.normal(size=back.shape)
    m = m + m.conj().T
    m = m + back @ m.conj() @ back.T
    return size * m / abs(np.linalg.eigvalsh(m)).max()


def run_small(what, seed, keep, folder, size=0.25):
    h = coupling(1.0, 0, 0, 1.0) + addition(np.random.default_rng(100 + seed), what, size)
    B, weights, _ = endless(h, keep)
    save(folder, "small_%s_%d_%d%s" % (what, seed, keep, "" if size == 0.25 else "_size_" + name_of(size)), dict(edges_told_apart_by=what, seed=seed, keep=keep, size=size, **line_report(B, weights, what)))


# ---------------------------------------------------------------- open lines
def lowest(act, size, k, tol=1e-9):
    """The k lowest levels, equal ones counted as often as they occur. The solver can miss one of several equal levels, so all it has
    found is lifted out of the way and the rest is searched again, until nothing lower turns up."""
    rng = np.random.default_rng(12)
    levels, states = spl.eigsh(spl.LinearOperator((size, size), act, dtype=complex), k=k, which="SA", v0=rng.normal(size=size) + 0j, ncv=max(3 * k, 30), tol=tol)
    while True:
        def lifted(v, found=np.linalg.qr(states)[0]):
            v = v.reshape(-1)
            return act(v) + 50.0 * (found @ (found.conj().T @ v))
        rest, more = spl.eigsh(spl.LinearOperator((size, size), lifted, dtype=complex), k=2, which="SA", v0=rng.normal(size=size) + 0j, ncv=30, tol=tol)
        missed = rest < np.sort(levels)[k - 1] - 1e-7
        if not missed.any():
            break
        levels, states = np.append(levels, rest[missed]), np.hstack([states, more[:, missed]])
    return np.sort(levels)[:k]


def open_line(count, additions):
    """An open line of count pieces at J = h = 0, G = K = 1, with an addition on every two neighbors. The first piece and the last
    cannot turn over: there the two hands cancel (section 5 of the test note). Returns what the energy does to a state, and the
    number of states."""
    blocks = []
    for j in range(count - 1):
        block = -times(Z, Z, Z, ONE) + additions[j] if j + 2 < count else -times(Z, Z, Z) + additions[j]
        if j + 2 < count:
            block = block - times(ONE, Y, X, Y)
        blocks.append(block)
    size = 2 ** (2 * count - 1)

    def act(v):
        out = np.zeros(size, complex)
        for j, block in enumerate(blocks):
            t = v.reshape(4 ** j, block.shape[0], -1)
            out += np.matmul(block, t).reshape(-1)
        return out

    return act, size


def run_open(what, first, last, folder, count=8, size=0.25):
    rows = []
    for seed in range(first, last + 1):
        rng = np.random.default_rng(500 + seed)
        e = lowest(*open_line(count, [addition(rng, what, size, j + 2 == count) for j in range(count - 1)]), 6)
        rows.append(dict(seed=seed, spread_of_four=float(e[3] - e[0]), gap_above=float(e[4] - e[3]), spread_over_gap=float((e[3] - e[0]) / (e[4] - e[3])), levels=[float(v) for v in e - e[0]]))
    save(folder, "open_%s_%d_%d" % (what, first, last), dict(edges_told_apart_by=what, pieces=count, size=size, rows=rows))


# ---------------------------------------------------------------- a strip that can take any angle about its line
def run_limp(root, flat, keep, patience, folder, most=4):
    """Inner pieces turn in whole units L = -most..most about the line. H = L^2/2 - J cos(angle between neighbors) - (D/2) cos(twice
    the angle from lying flat), in turning units of a piece; root = sqrt(J). Running time backward turns the strip over: it takes
    L to -L with the sign (-1)^L. If no side is preferred the sum of all turning is kept sharp. By the rule an end piece turns in odd
    halves, so the minus at the end is there as long as the inner pieces settle in one state that carries no half unit of its own:
    backward_twice is then +1 here."""
    J, d = root ** 2, 2 * most + 1
    turns = np.arange(-most, most + 1)
    up = np.eye(d, k=-1)  # adds one unit: exp(i angle)
    one = np.diag(turns ** 2 / 2.0) - flat / 4 * (up @ up + (up @ up).T)
    h = -J / 2 * (np.kron(up, up.T) + np.kron(up.T, up)) + (np.kron(one, np.eye(d)) + np.kron(np.eye(d), one)) / 2
    B, weights, sums = endless(h, keep, turns=None if flat else turns, patience=patience)
    backward = np.diag((-1.0) ** turns)[:, ::-1]
    same, sign, left = read_line(B, weights, backward)
    rates = fading(B, sums) if not flat else None
    side = [float(np.hypot(a, b)) for a, b in zip(mean(B, weights, (up + up.T) / 2), mean(B, weights, (up - up.T) / 2j))]
    save(folder, "limp_%s_%s_%d" % (name_of(root), name_of(flat), keep),
         dict(root_of_stiffness_times_inertia=root, flat_preferred_by=flat, keep=keep, patience=patience, reads_same_backward=same, inner_backward_twice=sign, mark_left_after_two_pieces=left,
              memory_in_pieces=float(-2 / np.log(left)), fading_per_piece=rates, side_frozen=side, smallest_weight=float(weights[0][-1]), share_of_largest_turn=float(mean(B, weights, np.diag((abs(turns) == most) * 1.0))[0])))


# ---------------------------------------------------------------- an end on a flat patch
AROUND = 12  # directions in which the line can leave the end
STEP = np.eye(AROUND, k=-1)
STEP[0, -1] = -1  # one direction further round, 30 degrees; a full turn counts minus
OVER = np.array([[0.0, -1], [1, 0]])  # turned over by the right hand: + becomes -, and - becomes minus +


def turning_cost(strength=40.0):
    """What it costs an end to change the direction of its line from one to the next in space; it parts the lowest turning states,
    half a unit each way round, from the rest."""
    return strength * np.kron(2 * np.eye(AROUND) - STEP - STEP.T, np.eye(2))


def even(m, what):
    """The part of m that reads the same when time runs backward."""
    u = np.kron(np.eye(AROUND), OVER if what == "current" else np.eye(2))
    return (m + u @ m.conj() @ u.T) / 2


def run_tie(folder, draws=200):
    rng = np.random.default_rng(426)
    sixth = np.kron(STEP @ STEP, np.eye(2))
    turn = [np.linalg.matrix_power(sixth, m) for m in range(6)]
    ways = [np.array([np.cos(np.pi * m / 3), np.sin(np.pi * m / 3)]) for m in range(6)]
    same_sense = np.kron(np.ones((AROUND, AROUND)), np.eye(2))
    draw = lambda: rng.normal(size=(2 * AROUND,) * 2) + 1j * rng.normal(size=(2 * AROUND,) * 2)
    out = {}
    for name, what, can_turn_over in (("currents, can turn over", "current", True), ("currents, cannot turn over", "current", False), ("charges, can turn over", "charge", True)):
        links, apart, split, spoiled = [], [], [], []
        for _ in range(draws):
            T, O = even(draw(), what), even(draw(), what)
            if not can_turn_over:
                T, O = T * same_sense, O * same_sense
            T = (T + turn[3] @ T.conj().T @ turn[3].T) / 2  # the hop back is the hop turned half round
            O = sum(t @ O @ t.T for t in turn) / 6
            O = (O + O.conj().T) / 2
            hops = [t @ T @ t.T for t in turn]
            assert all(np.allclose(hops[m], hops[(m + 3) % 6].conj().T) for m in range(6))
            levels, states = np.linalg.eigh(turning_cost() + O + sum(hops))
            low = states[:, :2]
            links.append(max(abs(low.conj().T @ sum(1j * ways[m][a] * hops[m] for m in range(6)) @ low).max() for a in range(2)) / np.linalg.norm(T, 2))
            split.append(levels[1] - levels[0])
            apart.append(levels[2] - levels[1])
            # directions no longer alike: another hop for each of three ways, inner terms of any kind
            uneven = [even(draw(), what) for _ in range(3)]
            inner = even(draw(), what)
            if not can_turn_over:
                uneven, inner = [t * same_sense for t in uneven], inner * same_sense
            H = turning_cost() + (inner + inner.conj().T) / 2 + sum(t + t.conj().T for t in uneven)
            e = np.linalg.eigvalsh(H)
            spoiled.append(e[1] - e[0])
        out[name] = dict(draws=draws, first_order_link_over_hop=dict(least=float(min(links)), middle=float(np.median(links)), most=float(max(links))),
                         two_lowest_apart_by_at_most=float(max(split)), third_above_by_at_least=float(min(apart)),
                         directions_not_alike_two_lowest_apart=dict(least=float(min(spoiled)), middle=float(np.median(spoiled)), most=float(max(spoiled))))
    save(folder, "tie", out)


def hand_of_step(right, gap_side):
    """One wire stays put, the other steps over it to the given side, passing on the gap side or on the voxel side. Follows the arrow
    from the stay-put wire to the stepping one in the plane across the line (sideways to the left, outward) and returns by how many
    half turns about the line it goes round (right hand positive), and where the strip's middle ends up, in widths to the left."""
    stay, start = (-0.5, 0.5) if right else (0.5, -0.5)  # places of the two wires, in widths to the left of the middle
    lift = 1 if gap_side else -1
    way = np.linspace(0, np.pi, 181)
    arrow = np.array([(start - stay) * np.cos(way), lift * np.sin(way)])
    # seen along the line's direction with left = outward x along, a right-handed turn takes left to outward
    angle = np.unwrap(np.arctan2(arrow[1], arrow[0]))
    return int(np.rint((angle[-1] - angle[0]) / np.pi)), stay + arrow[0, -1] / 2


def run_walk(folder):
    """An end whose line leaves in one of twelve directions. Each step turns the strip over by the hand found in hand_of_step and moves
    the end by one width across the line. Sliding without turning over is let in as well. Added after: short waves with no sliding,
    where the two levels should lie at plus and minus the strength times twice the first Bessel function of wavenumber times width."""
    rng = np.random.default_rng(427)
    angles = 2 * np.pi * np.arange(AROUND) / AROUND
    left = np.array([-np.sin(angles), np.cos(angles)]).T  # outward x along
    gyro = np.kron((STEP - STEP.T) / 2j, Z)  # the end's turning about the normal, times its sense
    steps = [(right, gap_side, *hand_of_step(right, gap_side)) for right in (True, False) for gap_side in (True, False)]

    def levels(a, b, k, slide=0.5, apart=1.0):  # apart: how far the end's turning about the normal parts its four states into two and two
        H = turning_cost() - apart * gyro.astype(complex)
        for right, gap_side, hand, place in steps:
            by = np.diag(np.exp(-1j * place * (left @ k)))
            H = H - (a if gap_side else b) * np.kron(by, OVER if hand > 0 else OVER.T)
        for m in range(6):  # sliding by one width, sense kept
            H = H - slide * np.exp(-1j * (np.cos(np.pi * m / 3) * k[0] + np.sin(np.pi * m / 3) * k[1])) * np.eye(2 * AROUND)
        assert np.allclose(H, H.conj().T)
        return np.linalg.eigh(H)

    rows, size = [], 0.03
    for a, b in list(rng.uniform(0, 1, (20, 2))) + [(0.7, 0.7), (0.7, -0.7), (0.7, 0.0)]:
        ways = rng.uniform(0, 2 * np.pi, 100)
        half_gap = [np.diff(levels(a, b, size * np.array([np.cos(w), np.sin(w)]))[0][:2])[0] / 2 for w in ways]
        low = levels(a, b, np.zeros(2))[1][:, :2]
        # the phase between the two states as the direction of motion goes once round
        ring = []
        for w in np.linspace(0, 2 * np.pi, 73):
            state = low.conj().T @ levels(a, b, size * np.array([np.cos(w), np.sin(w)]))[1][:, 0]
            ring.append(state[1] / state[0] if abs(state[0]) > 1e-3 else np.nan)
        winding = float((np.unwrap(np.angle(ring))[-1] - np.unwrap(np.angle(ring))[0]) / (2 * np.pi)) if a != b else None
        expected = abs(a - b) * size
        rows.append(dict(gap_side=float(a), voxel_side=float(b), expected=float(expected), found_least=float(min(half_gap)), found_most=float(max(half_gap)),
                         worst_off=float(max(abs(np.array(half_gap) / expected - 1))) if a != b else None, turns_of_the_state=winding))
    short, some = [], np.linspace(0, 2 * np.pi, 40)
    for kw in (0.5, 1, 1.841, 2.5, 3, 3.5, 3.832, 4.2, 5.331):
        half_gap = [np.diff(levels(0.7, 0, kw * np.array([np.cos(w), np.sin(w)]), 0, 8.0)[0][:2])[0] / 2 for w in some]
        short.append(dict(wavenumber_times_width=kw, found_least=float(min(half_gap) / 0.7), found_most=float(max(half_gap) / 0.7), expected=float(2 * abs(j1(kw)))))
    save(folder, "walk", dict(wavenumber_times_width=size, short_waves_without_sliding=short, steps=[dict(to_the_right=r, on_the_gap_side=g, half_turns_by_the_right_hand=h, moves_left_by=float(p)) for r, g, h, p in steps], rows=rows))


# ---------------------------------------------------------------- closed and open lines, with the rule and without it
def short_line(count, G, h, J, K, rule, closed, mix=0.0):
    """All of a short line's energy, with strengths that differ from place to place. rule: Y puts a crossing in or takes it out with the
    rule's signs, X without. An end piece turns over by either hand: with the rule the two cancel, without it they add. The same holds
    for mix (added after), the strength with which a crossing, by either hand, turns into a cut and back."""
    parts = 2 * count

    def put(ops):  # piece j is part 2j, the joint after it part 2j + 1
        out = sp.identity(1, format="csr")
        for i in range(parts):
            out = sp.kron(out, sp.csr_matrix(ops.get(i, ONE)), "csr")
        return out

    flip, H = (Y if rule else X), sp.csr_matrix((2 ** parts,) * 2)
    for j in range(count):
        before, after = (2 * j - 1) % parts, 2 * j + 1
        joints = [q for q, there in ((before, closed or j > 0), (after, closed or j + 1 < count)) if there]
        if len(joints) == 2 or not rule:
            H = H - G[j] * put({2 * j: X, **{q: flip for q in joints}})
        H = H - h[j] * put({2 * j: X})
        if mix and not rule:
            H = H - mix * put({after: X})
        if closed or j + 1 < count:
            H = H - J[j] * put({after: Z}) - K[j] * put({2 * j: Z, after: Z, (2 * j + 2) % parts: Z})
        else:
            H = H - 50 * put({after: Z})  # no joint after the last piece
    H = H.toarray()
    return H if abs(H.imag).max() > 0 else H.real


def run_light(folder):
    rng = np.random.default_rng(428)
    rows = []
    for count in (3, 4, 5):
        worst, least, mixed = 0.0, np.inf, []
        for _ in range(20):
            strengths = rng.uniform(0.1, 1, (4, count))
            with_rule, without = (np.linalg.eigvalsh(short_line(count, *strengths, rule, True)) for rule in (True, False))
            worst = max(worst, float(abs(with_rule - without).max()))
            mixed.append(float(with_rule[0] - np.linalg.eigvalsh(short_line(count, *strengths, False, True, 0.2))[0]))
            with_rule, without = (np.linalg.eigvalsh(short_line(count, *strengths, rule, False))[0] for rule in (True, False))
            least = min(least, float(with_rule - without))
        rows.append(dict(pieces=count, draws=20, levels=4 ** count, closed_largest_difference=worst, open_lowest_is_lower_without_the_rule_by_at_least=least,
                         closed_lowest_is_lower_without_the_rule_if_a_crossing_can_turn_into_a_cut=dict(strength=0.2, least=min(mixed), most=max(mixed))))
    save(folder, "light", rows)


# ---------------------------------------------------------------- two wires on the calculated surface
def run_links(first, last, folder, net="four", grid=14, fine=8, width=0.02):
    """Closed lines drawn at random on the calculated surface that do not cross themselves, with two wires on either side. The line is
    cut into nine stretches: eight pieces and the way back that closes it."""
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.join(here, "..", "linking"))
    from ln_film import Web, drawn, linked, simple, trim, twists
    surface = Web(net, grid)
    rows = []

    def wires(points, normals, side, hands):
        """The two wires of the strip. hands[q]: half twists by the right hand at the end of stretch q."""
        n = len(points)
        x = np.arange(n) / n * 9
        angle = sum(np.pi * hand * np.clip((x - (q + 1) + 0.15) / 0.3 if q < 8 else (x - 9 + 0.3) / 0.3, 0, 1) for q, hand in enumerate(hands))
        off = width / 2 * (np.cos(angle)[:, None] * side + np.sin(angle)[:, None] * normals)
        return points + off, points - off

    for number in range(first, last + 1):
        rng = np.random.default_rng((422, number))
        while True:
            path = simple(trim(drawn(surface, rng, int(rng.integers(3, 12)), float(rng.uniform(2.2, 4.2)))))
            if len(path) >= 18:
                break
        corner = np.array([surface.pos(v) for v in path])
        outward = np.array([surface.N[v[0]] for v in path])
        count = twists(corner, outward)
        # finer points along the line, normals carried along, the side direction smooth round the corners
        t = np.arange(fine)[None, :, None] / fine
        points = (corner[:, None] * (1 - t) + np.roll(corner, -1, 0)[:, None] * t).reshape(-1, 3)
        normals = (outward[:, None] * (1 - t) + np.roll(outward, -1, 0)[:, None] * t).reshape(-1, 3)
        normals /= np.linalg.norm(normals, axis=1)[:, None]
        along = sum(np.roll(points, -q, 0) - np.roll(points, q, 0) for q in range(1, fine // 2 + 1))
        side = np.cross(normals, along)
        side /= np.linalg.norm(side, axis=1)[:, None]
        assert (np.einsum("ij,ij->i", side, np.roll(side, -1, 0)) > 0).all()

        def links(hands):
            go, back = wires(points, normals, side, hands)
            n = linked(go, back)
            assert abs(n - round(n)) < 1e-6, n
            return int(round(n))

        sense = rng.integers(0, 2, 8)
        sense[0] = 0  # the way back has the first piece's sense
        hands = [int(rng.choice([-1, 1])) if sense[q] != sense[q + 1] else 0 for q in range(7)]
        # stretch 0..7 are the pieces, stretch 8 the way back; the joint from piece 8 to it is closed by the right hand if needed
        hands += [1 if sense[7] else 0, 0]
        start = links(hands)
        inner, end = [], []
        for hand in (1, -1):
            for j in range(1, 7):
                turned = list(hands)
                turned[j - 1] += hand
                turned[j] -= hand
                inner.append(links(turned))
            turned = list(hands)
            turned[6] += hand
            turned[7] = 1 - (1 if sense[7] else 0)  # the end's sense is now the other one; closed by the same way back for both hands
            end.append(links(turned))
        rows.append(dict(line=number, corners=len(path), full_twists=count, flat=links([0] * 9), crossings=int(sum(h != 0 for h in hands)), half_twists=int(sum(hands)), links=start,
                         inner_turned=inner, end_turned_right_and_left=end))
    save(folder, "links_%d_%d" % (first, last),
         dict(net=net, grid=grid, lines=len(rows), flat_as_twists=sum(r["flat"] == r["full_twists"] for r in rows), with_crossings_as_added=sum(r["links"] == r["full_twists"] + r["half_twists"] / 2 for r in rows),
              inner_unchanged=sum(all(v == r["links"] for v in r["inner_turned"]) for r in rows), end_differs_by_one=sum(r["end_turned_right_and_left"][0] - r["end_turned_right_and_left"][1] == 1 for r in rows), rows=rows))


if __name__ == "__main__":
    command, rest = sys.argv[1], sys.argv[2:]
    folder = rest[-1]
    if command == "links":
        run_links(int(rest[0]), int(rest[1]), folder)
    elif command == "corners":
        run_corners(float(rest[0]), float(rest[1]), int(rest[2]), folder)
    elif command == "small":
        run_small(rest[0], int(rest[1]), int(rest[2]), folder, *map(float, rest[3:-1]))
    elif command == "open":
        run_open(rest[0], int(rest[1]), int(rest[2]), folder)
    elif command == "limp":
        run_limp(float(rest[0]), float(rest[1]), int(rest[2]), int(rest[3]), folder)
    elif command == "tie":
        run_tie(folder)
    elif command == "walk":
        run_walk(folder)
    elif command == "light":
        run_light(folder)
    else:
        sys.exit(__doc__)
