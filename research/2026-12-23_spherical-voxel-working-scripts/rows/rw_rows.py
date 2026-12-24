"""Rows of touching voxels that turn in whole units: is there half a unit at the end, and what does the contact do to it?
Lengths in contact lengths, turning in units of Planck's constant over two pi, energies in couplings g unless said.

Usage: rw_rows.py <command> [arguments] <folder for the output>
  contact                   two voxels and a contact made of two springs, worked in full (Q414)
  three                     three voxels in a row, joined by springs (added after)
  bends                     rows with bends against the straight row, and short straight rows (Q415)
  window <shape> <x> <keep> <patience>  an endless row of one shape (straight, zigzag, screw) at evenness x (Q416)
  random <seed> <x> <keep>  an endless row with a random repeat of eight contacts (Q417)
  ring <voxels>             straight rows closed on themselves: where the half unit goes at low evenness (check on Q416)
  strong <nu> <keep>        an endless row with an even contact of strength nu (Q418)
  short <nu>                closed and open rows of 6, 8 and 10 with an even contact of strength nu (check on Q418)
  handon <x> <first> <last> what the contact does to the half unit as the row grows, random rows first..last (Q419)
  ways                      the same for four ways of handing a unit on (added after)
  tied                      long waves of an end that hops with half a turn (Q420), and how many light levels it has (added after)
  both                      can half a fluxoid rest in every neck at once (Q421)
  neck                      how wide the smooth surface's necks are, and how they would resist slipping, twisting and rolling (added after)
random and handon take one more number, how strongly the contact resists rolling (added after; nought if left out).
<keep> is the number of states kept at a cut, <patience> how many times longer than usual the row is relaxed."""
import json, os, sys
import numpy as np
import scipy.linalg as sla
import scipy.sparse as sp
import scipy.sparse.linalg as spl

# ---------------------------------------------------------------- one whole unit, and the four ports
r = 1 / np.sqrt(2)
LX = np.array([[0, r, 0], [r, 0, r], [0, r, 0]], complex)
LY = np.array([[0, -1j * r, 0], [1j * r, 0, -1j * r], [0, 1j * r, 0]], complex)
LZ = np.diag([1.0, 0, -1]).astype(complex)
L = np.array([LX, LY, LZ])
SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
PORTS = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
REVERSE = np.array([[0, 0, 1], [0, -1, 0], [1, 0, 0]], complex)  # running time backward: this times complex conjugation
SHAPES = {"straight": [0, 0], "zigzag": [0, 1], "screw": [0, 1, 2, 3]}


def half_turn(n):
    """Half a turn about n: keeps the part along n, reverses the part across."""
    return 2 * np.outer(n, n) - np.eye(3)


def contact(n, x, y=0.0):
    """The weak contact of the test note, between two voxels with one unit each, as a 9 by 9 matrix (g = 1). x: how strongly it
    resists twisting, y (added after): how strongly it resists rolling, both over how strongly it resists slipping."""
    one = np.eye(3)
    total = np.array([np.kron(a, one) + np.kron(one, a) for a in L])
    apart = np.array([np.kron(a, one) - np.kron(one, a) for a in L])
    total_along, apart_along = np.tensordot(n, total, (0, 0)), np.tensordot(n, apart, (0, 0))
    slip = sum(m @ m for m in total) - total_along @ total_along
    roll = sum(m @ m for m in apart) - apart_along @ apart_along
    return -0.5 * (slip + y * roll + x * apart_along @ apart_along)


def random_ports(rng, count, closed=False):
    """Contact directions of a random row; two contacts in a row are never the same port. closed: also from last to first."""
    while True:
        row = [int(rng.integers(4))]
        while len(row) < count:
            row.append(int(rng.choice([p for p in range(4) if p != row[-1]])))
        if not closed or row[0] != row[-1]:
            return row


def name_of(number):
    return ("%.2f" % number).replace(".", "p")


def save(folder, name, data):
    path = os.path.join(folder, name + ".json")
    with open(path, "w") as f:
        json.dump(data, f, indent=1)
        f.write("\n")
    print(name, json.dumps(data)[:900])


# ---------------------------------------------------------------- Q414: contacts made of springs
def spring_row(count, rates, quanta, k):
    """Lowest k levels of a row of voxels, one unit each, inertia 1, whose contacts are springs that swing at the given rates (two
    across the contact, one about it), and the mean of L_i . L_j for each level, all in the turned frames. G is the turning a contact
    has taken up: H = sum |L_i + G_before - G_after|^2 / 2 + springs. Up to quanta swings are kept in each spring. A row of more
    than two voxels needs three equal rates, since the contacts' axes differ in these frames."""
    assert count == 2 or len(set(rates)) == 1
    turn = np.zeros((3, 3, 3))  # L_a = -i turn_a and G = i kick, so that all products of two of them are real
    for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        turn[a, b, c], turn[a, c, b] = 1, -1
    lower = sp.diags(np.sqrt(np.arange(1, quanta + 1)), 1, format="csr")
    kick, swing = [(lower.T - lower) * np.sqrt(w) / 2 for w in rates], sp.diags(np.arange(quanta + 1) * 1.0, format="csr")
    sizes = [3] * count + [quanta + 1] * (3 * (count - 1))
    spring = lambda contact_, a: count + 3 * contact_ + a

    def put(parts):
        out, idle = sp.identity(1, format="csr"), 1
        for i, size in enumerate(sizes):
            if i in parts:
                out, idle = sp.kron(sp.kron(out, sp.identity(idle), "csr"), sp.csr_matrix(parts[i]), "csr"), 1
            else:
                idle *= size
        return sp.kron(out, sp.identity(idle), "csr")

    H = sp.csr_matrix((int(np.prod(sizes)),) * 2)
    for c in range(count - 1):
        for a in range(3):
            H = H + rates[a] * put({spring(c, a): swing}) + put({c: -turn[a], spring(c, a): kick[a]}) + put({c + 1: turn[a], spring(c, a): kick[a]})
            if c + 2 < count:
                H = H + put({spring(c, a): kick[a], spring(c + 1, a): kick[a]})
    # here the pattern of the levels (one, three, five of a kind) shows by itself that none of them was missed
    levels, states = spl.eigsh((H + H.T) / 2, k=k, which="SA", v0=np.random.default_rng(12).normal(size=H.shape[0]))
    order = np.argsort(levels)
    levels, states = levels[order], states[:, order]
    means = {}
    for i in range(count):
        for j in range(i + 1, count):
            product = sum(put({i: -turn[a], j: turn[a]}) for a in range(3))
            means["%d and %d" % (i + 1, j + 1)] = [float(states[:, n] @ (product @ states[:, n])) for n in range(k)]
    return levels, means


def run_contact(folder):
    out = []
    for slip, twist, quanta in ((5, 5, 7), (5, 10, 7), (10, 5, 7), (10, 10, 7), (10, 20, 7), (20, 10, 7), (5, 5, 9), (5, 10, 9), (10, 5, 9)):
        e, means = spring_row(2, (slip, slip, twist), quanta, 12)
        e = e - e[0]
        three, five = e[1:4], e[4:9]
        first, second = float(three.mean()), float(five.mean() - three.mean())
        out.append(dict(slip=slip, twist=twist, quanta=quanta, levels=[round(float(v), 6) for v in e], first_step=first, second_over_first=second / first,
                        spread_three=float(np.ptp(three)) / first, spread_five=float(np.ptp(five)) / first, product=means["1 and 2"][0]))
    save(folder, "contact", out)


def run_three(folder):
    """Added after: three voxels in a row. With stiff springs the three middle levels of one unit in all fall together; which of them
    is lowest shows whether neighbors still prefer opposite units."""
    out = []
    for rate in (5, 10, 20):
        e, means = spring_row(3, (rate,) * 3, 3, 14)
        out.append(dict(rate=rate, levels=[round(float(v), 4) for v in e - e[0]], neighbors=[round(v, 3) for v in means["1 and 2"]], ends=[round(v, 3) for v in means["1 and 3"]]))
    save(folder, "three", out)


# ---------------------------------------------------------------- short rows, worked exactly
def row_matrix(axes, x, closed_by_half=False, y=0.0):
    """The energy of a short row, one unit on each voxel. closed_by_half: a half unit is put on the far end, to silence that end."""
    count = len(axes) + 1
    left = 2 if closed_by_half else 1
    H = sp.csr_matrix((left * 3 ** count,) * 2, dtype=complex)
    for i, n in enumerate(axes):
        H = H + sp.kron(sp.kron(sp.identity(left * 3 ** i), sp.csr_matrix(contact(n, x, y))), sp.identity(3 ** (count - i - 2)), "csr")
    if closed_by_half:
        tie = sum(np.kron(s / 2, l) for s, l in zip(SIGMA, L))
        H = H + sp.kron(sp.csr_matrix(tie), sp.identity(3 ** (count - 1)), "csr")
    return H.tocsr()


def straight_row(across, along, turning_cost=0.0):
    """Energy of a row in the turned frames when no unit is left over along the row's axis: sum over pairs of
    across[i, j] (L_i . L_j across the axis) + along[i, j] (L_i . L_j along it), and turning_cost times each unit along it squared.
    Returns the matrix and the place each state goes to when the row is read the other way."""
    count = len(across)
    states = np.array(np.meshgrid(*[[1, 0, -1]] * count, indexing="ij")).reshape(count, -1).T
    states = states[states.sum(1) == 0].astype(np.int8)
    weight = 3 ** np.arange(count)
    code = ((states + 1) @ weight).astype(np.int64)
    order = np.argsort(code)
    states, code = states[order], code[order]
    size, s = len(code), states.astype(float)
    H = sp.diags(turning_cost * (s ** 2).sum(1) + sum(along[i, j] * s[:, i] * s[:, j] for i in range(count) for j in range(i + 1, count))).tocsr()
    for i in range(count):
        for j in range(i + 1, count):
            if across[i, j]:
                up = np.nonzero((states[:, i] < 1) & (states[:, j] > -1))[0]
                hop = sp.csr_matrix((np.full(len(up), across[i, j]), (np.searchsorted(code, code[up] + weight[i] - weight[j]), up)), (size, size))
                H = H + hop + hop.T
    return H.tocsr(), np.searchsorted(code, (states[:, ::-1] + 1) @ weight)


def neighbors(count, closed=False):
    J = np.eye(count, k=1) + np.eye(count, k=-1)
    if closed:
        J[0, -1] = J[-1, 0] = 1
    return J


def lowest(H, k):
    """The k lowest levels, equal ones counted as often as they occur. The solver can miss one of several equal levels, so all it has
    found is lifted out of the way and the rest is searched again, until nothing lower turns up."""
    size, rng = H.shape[0], np.random.default_rng(12)
    levels, states = spl.eigsh(H, k=k, which="SA", v0=rng.normal(size=size), ncv=max(3 * k, 30))
    while k > 1:
        def lifted(v, found=np.linalg.qr(states)[0]):
            v = v.reshape(-1)
            return H @ v + 1000.0 * (found @ (found.conj().T @ v))
        rest, more = spl.eigsh(spl.LinearOperator(H.shape, lifted, dtype=H.dtype), k=2, which="SA", v0=rng.normal(size=size))
        missed = rest < np.sort(levels)[k - 1] - 1e-8
        if not missed.any():
            break
        levels, states = np.append(levels, rest[missed]), np.hstack([states, more[:, missed]])
    return np.sort(levels)[:k]


def run_bends(folder):
    rng = np.random.default_rng(20261224)
    shift = 2.0 * 7
    plain = lowest(row_matrix([PORTS[0]] * 7, 1.0), 12) + shift
    worst, rows = 0.0, []
    for _ in range(20):
        row = random_ports(rng, 7)
        e = lowest(row_matrix([PORTS[p] for p in row], 1.0), 12) + shift
        worst = max(worst, float(abs(e - plain).max()))
        rows.append(row)
    short = {}
    for count in (6, 8, 10, 12):
        e = lowest(straight_row(neighbors(count), neighbors(count))[0], 6)
        # with no unit along the row, a single, a triple and a quintuple level each show once
        short[count] = dict(lowest=float(e[0]), triple_above=float(e[1] - e[0]), fifth_above=float(e[2] - e[0]))
    save(folder, "bends", dict(rows=rows, levels_compared=12, worst_difference=worst, lowest_levels_of_eight=[float(t) for t in plain], short_rows=short))


# ---------------------------------------------------------------- endless rows
def endless(axes, x, keep, seed, patience=1, y=0.0):
    """Lowest state of an endless row with the given repeat of contacts, by relaxing it (imaginary time) with a limited number of
    states at each cut; the last sweeps do not relax, they only bring the tensors to their standard form. Returns the voxels'
    tensors B (right-normalized) and the weights at the cut left of each voxel."""
    p = len(axes)
    assert p % 2 == 0
    rng = np.random.default_rng(seed)
    B = []
    for _ in range(p):
        t = rng.normal(size=(1, 3, 1)) + 1j * rng.normal(size=(1, 3, 1))
        B.append(t / np.linalg.norm(t))
    weights = [np.ones(1) for _ in range(p)]
    H = [contact(n, x, y) for n in axes]
    for tau, count in ((0.1, 400 * patience), (0.03, 500), (0.01, 800), (0, 40)):
        full = [sla.expm(-tau * h).reshape(3, 3, 3, 3) for h in H]
        half = [sla.expm(-tau / 2 * h).reshape(3, 3, 3, 3) for h in H]
        for step in range(count):
            layers = [(half if step == 0 else full, 0), (full, 1)] + ([(half, 0)] if step == count - 1 else [])
            for gates, start in layers:
                for i in range(start, p, 2):
                    j = (i + 1) % p
                    pair = np.tensordot(B[i], B[j], (2, 0))
                    pair = np.tensordot(gates[i], pair, ((2, 3), (1, 2))).transpose(2, 0, 1, 3)
                    a, _, _, b = pair.shape
                    whole = (weights[i][:, None, None, None] * pair).reshape(3 * a, 3 * b)
                    _, s, v = sla.svd(whole, full_matrices=False, lapack_driver="gesdd", check_finite=False)
                    m = min(keep, int((s > 1e-9 * s[0]).sum()))
                    s = s[:m] / np.linalg.norm(s[:m])
                    B[j] = v[:m].reshape(m, 3, b)
                    weights[j] = s
                    new = np.tensordot(pair, B[j].conj(), ((2, 3), (1, 2)))
                    B[i] = new / np.sqrt(np.linalg.norm(weights[i][:, None, None] * new) ** 2)
    return B, weights


def carried(B, C):
    """What passes one repeat of the row from right to left, between the row with tensors B and the same row with tensors C."""
    m = B[0].shape[0]

    def carry(vec):
        X = vec.reshape(m, m)
        for b, c in zip(reversed(B), reversed(C)):
            X = np.tensordot(np.tensordot(b, X, (2, 0)), c.conj(), ((1, 2), (1, 2)))
        return X.reshape(-1)

    return spl.LinearOperator((m * m, m * m), carry, dtype=complex)


def backward_twice(B, weights):
    """Runs time backward on the row and compares. Returns how well the row reads the same (1 is the same) and the sign with which
    running time backward twice counts at the cut left of the first voxel: -1 is half a unit at an end, +1 is none."""
    m = B[0].shape[0]
    back = [np.einsum("st,atb->asb", REVERSE, b.conj()) for b in B]
    same, vec = spl.eigs(carried(B, back), k=1, which="LM", v0=np.eye(m).reshape(-1) + 1e-3 * np.random.default_rng(5).normal(size=m * m))
    X = vec[:, 0].reshape(m, m)
    w = weights[0] ** 2
    X = X / np.sqrt(np.real(np.sum(w[:, None] * abs(X) ** 2)))
    return float(abs(same[0])), float(np.real(np.sum(w * np.diag(X @ X.conj()))))


def memory(B):
    """How much of a mark made on the row is left one repeat further on. Near 1 the row is of two minds between two standing patterns,
    and the sign of backward_twice means nothing."""
    m = B[0].shape[0]
    values = spl.eigs(carried(B, B), k=2, which="LM", v0=np.random.default_rng(6).normal(size=m * m) + 0j, return_eigenvectors=False)
    return float(np.sort(abs(values))[0] / np.sort(abs(values))[1])


def describe(axes, x, keep, patience=1, seed=11, y=0.0):
    B, weights = endless(axes, x, keep, seed, patience, y)
    same, sign = backward_twice(B, weights)
    p = len(axes)
    standing, energy = 0.0, 0.0
    for i in range(p):
        j = (i + 1) % p
        w = weights[i][:, None, None] * B[i]
        rho = np.einsum("asb,atb->st", w, w.conj())
        standing = max(standing, float(np.linalg.norm([np.real(np.trace(rho @ a)) for a in L])))
        two = np.tensordot(w, B[j], (2, 0))
        acted = np.tensordot(contact(axes[i], x, y).reshape(3, 3, 3, 3), two, ((2, 3), (1, 2))).transpose(2, 0, 1, 3)
        energy += float(np.real(np.vdot(two, acted))) / p
    s = weights[0][: 2 * (len(weights[0]) // 2)]
    pairs = float(np.sum((s[0::2] - s[1::2]) ** 2) / np.sum((s[0::2] + s[1::2]) ** 2))
    left = memory(B)
    return dict(evenness=x, keep=keep, reads_same_backward=same, backward_twice=sign, memory_after_one_repeat=left, memory_length=float(-p / np.log(left)), standing_unit=standing, energy_per_contact=energy,
                largest_weights=[round(float(t), 6) for t in weights[0][:6]], unpaired_share=pairs, smallest_weight=float(weights[0][-1]))


def run_window(shape, x, keep, patience, folder):
    out = describe([PORTS[p] for p in SHAPES[shape]], x, keep, patience)
    out.update(shape=shape, patience=patience)
    save(folder, "window_%s_%s_%d" % (shape, name_of(x), keep), out)


def run_random(seed, x, keep, folder, y=0.0):
    row = random_ports(np.random.default_rng(1000 + seed), 8, closed=True)
    out = describe([PORTS[p] for p in row], x, keep, y=y)
    out["ports"] = row
    if y:
        out["rolling"] = y
    save(folder, "random_%d_%s%s_%d" % (seed, name_of(x), "_rolling_" + name_of(y) if y else "", keep), out)


# ---------------------------------------------------------------- a check on straight rows of low evenness
def ring_levels(count, x):
    """Lowest level of a closed straight row with the across coupling reversed at one contact, for states that keep and that reverse
    their sign when the row is read the other way about that contact. Which of the two is lower tells whether an end of an open row
    has half a unit (reversing) or not (keeping); Kitazawa 1997."""
    across, along = neighbors(count, closed=True), x * neighbors(count, closed=True)
    across[0, -1] = across[-1, 0] = -1
    H, mirror = straight_row(across, along, 1 - x)
    out = []
    for sign in (1, -1):
        def act(v, sign=sign):  # the other kind is pushed far up
            v = v.reshape(-1)
            w = H @ ((v + sign * v[mirror]) / 2)
            return (w + sign * w[mirror]) / 2 + 25.0 * (v - sign * v[mirror])
        out.append(float(lowest(spl.LinearOperator(H.shape, act, dtype=float), 1)[0]))
    return out


def run_ring(count, folder):
    rows = {}
    for x in (0.3, 0.5, 1.0):
        keeps, reverses = ring_levels(count, x)
        rows["%.2f" % x] = dict(keeps=keeps, reverses=reverses, half_unit=bool(reverses < keeps))
    low, high = 0.3, 0.6
    f_low, f_high = (np.subtract(*ring_levels(count, x)) for x in (low, high))
    for _ in range(5):
        middle = low - f_low * (high - low) / (f_high - f_low)
        f = np.subtract(*ring_levels(count, middle))
        if abs(f) < 1e-7:
            break
        low, f_low, high, f_high = (middle, f, high, f_high) if np.sign(f) == np.sign(f_low) else (low, f_low, middle, f)
    save(folder, "ring_%d" % count, dict(voxels=count, places=rows, changes_at=float(middle)))


# ---------------------------------------------------------------- Q418: a strong even contact, coupling that reaches past the neighbor
def reach_of(nu):
    """The factor by which the coupling falls for each further voxel of an endless even row."""
    return (1 + 2 * nu - np.sqrt(1 + 4 * nu)) / (2 * nu)


def grow_row(reach, keep, rounds, seed=3):
    """Lowest state of an endless straight even row in the turned frames, neighbor coupling 1, falling by reach for each further
    voxel. Two voxels are put in at the middle in every round (infinite-size density matrix renormalization)."""
    W = np.zeros((5, 5, 3, 3), complex)
    W[0, 0] = W[4, 4] = np.eye(3)
    for a in range(3):
        W[0, a + 1], W[a + 1, a + 1], W[a + 1, 4] = L[a], reach * np.eye(3), L[a]
    left, right = np.zeros((1, 5, 1), complex), np.zeros((1, 5, 1), complex)
    left[0, 0, 0] = right[0, 4, 0] = 1
    rng = np.random.default_rng(seed)
    guess, before, A, S, R, last, energy, history = None, np.ones(1), None, None, None, None, 0.0, []
    for step in range(rounds):
        a, b = left.shape[0], right.shape[0]

        def act(vec):
            t = np.tensordot(left, vec.reshape(a, 3, 3, b), (2, 0))
            t = np.tensordot(t, W, ((1, 2), (0, 3)))
            t = np.tensordot(t, W, ((3, 1), (0, 3)))
            return np.tensordot(t, right, ((1, 3), (2, 1))).reshape(-1)

        size = 9 * a * b
        start = guess.reshape(-1) if guess is not None and guess.size == size else rng.normal(size=size) + 1j * rng.normal(size=size)
        if size <= 100:
            dense = np.array([act(e) for e in np.eye(size, dtype=complex)]).T
            values, vectors = np.linalg.eigh((dense + dense.conj().T) / 2)
        else:
            values, vectors = spl.eigsh(spl.LinearOperator((size, size), act, dtype=complex), k=1, which="SA", v0=start, tol=1e-10)
        energy, previous = values[0], energy
        history.append((energy - previous) / 2)
        u, s, v = np.linalg.svd(vectors[:, 0].reshape(3 * a, 3 * b), full_matrices=False)
        m = min(keep, int((s > 1e-9 * s[0]).sum()))
        A, S, R = u[:, :m].reshape(a, 3, m), s[:m] / np.linalg.norm(s[:m]), v[:m].reshape(m, 3, b)
        left = np.tensordot(np.tensordot(np.tensordot(left, A, (2, 0)), W, ((1, 2), (0, 3))), A.conj(), ((0, 3), (0, 1))).transpose(2, 1, 0)
        right = np.tensordot(np.tensordot(np.tensordot(R, right, (2, 2)), W, ((1, 3), (3, 1))), R.conj(), ((1, 3), (2, 1))).transpose(2, 1, 0)
        last = before
        if len(before) == b == a:
            guess = np.einsum("a,asb,b,btc,c->astc", S, R, 1 / before, A, S)
        else:
            guess = None
        before = S
    return A, S, R, last, history


def run_strong(nu, keep, folder):
    reach = float(reach_of(nu))
    A, S, R, last, history = grow_row(reach, keep, 400)
    # the repeat of two voxels, right-normalized: S A' with A' = (1/last) A S ... written as B1 = (1/last) A S, B2 = R
    B = [np.einsum("a,asb,b->asb", 1 / last, A, S), R]
    same, sign = backward_twice(B, [last, S])
    bonds = []
    dot = sum(np.kron(a, a) for a in L).reshape(3, 3, 3, 3)
    for w, one, two in ((last, B[0], B[1]), (S, B[1], B[0])):
        pair = np.tensordot(w[:, None, None] * one, two, (2, 0))
        bonds.append(float(np.real(np.vdot(pair, np.tensordot(dot, pair, ((2, 3), (1, 2))).transpose(2, 0, 1, 3)) / np.vdot(pair, pair))))
    save(folder, "strong_%s_%d" % (("%g" % nu).replace(".", "p"), keep),
         dict(strength=nu, reach=reach, keep=keep, lowest_per_voxel=2 * nu / np.sqrt(1 + 4 * nu) * (1 + reach * float(np.mean(history[-4:]))),
              locked_pairs_per_voxel=2 * nu / np.sqrt(1 + 4 * nu) * (1 - reach), reads_same_backward=same, backward_twice=sign, neighbor_products=bonds, energy_per_voxel=float(np.mean(history[-4:])),
              energy_drift=float(abs(np.mean(history[-4:]) - np.mean(history[-24:-20]))), weights_one=[round(float(t), 6) for t in last[:6]], weights_two=[round(float(t), 6) for t in S[:6]]))


def run_short(nu, folder):
    """All levels in units of (Planck's constant over two pi) squared over twice the contact's inertia. In that unit a very strong
    contact costs S(S+1) for the turning S it has to pass on: 3/4 if every contact passes half a unit, 1 on average if every second
    one passes a whole unit and the others none."""
    out = []
    for closed in (True, False):
        for count in (6, 8, 10):
            step = np.diag(np.ones(count)) - np.eye(count, k=1)
            if closed:
                step[-1, 0] = -1
            else:
                step = step[:-1]
            J = np.linalg.inv(np.eye(count) + nu * step.T @ step)
            e = 2 * nu * (lowest(straight_row(J, J)[0], 6) + np.trace(J))
            out.append(dict(closed=closed, voxels=count, lowest_per_voxel=float(e[0] / count), steps_up=[float(v) for v in e[1:] - e[0]]))
    save(folder, "short_%s" % ("%g" % nu).replace(".", "p"), dict(strength=nu, rows=out))


# ---------------------------------------------------------------- Q419: the row grows by one voxel
def end_doublet(axes, x, y=0.0):
    """The two lowest states of a row whose far end is silenced by a half unit, in the basis whose three directions are those of the
    unit at the last voxel; the size of that unit along its three own directions; and how far the next level is."""
    levels, states = spl.eigsh(row_matrix(axes, x, True, y), k=4, which="SA")
    order = np.argsort(levels)
    pair, levels = np.linalg.qr(states[:, order[:2]])[0], levels[order]
    shaped = pair.reshape(-1, 3, 2)
    K = np.zeros((3, 3))
    for a in range(3):
        block = np.einsum("isp,st,itq->pq", shaped.conj(), L[a], shaped)
        K[a] = [np.real(np.trace(block @ s)) / 2 for s in SIGMA]
    u, size, v = np.linalg.svd(K)
    turn = u @ v  # K = (symmetric) times turn
    assert np.linalg.det(K) > 0, "the last unit points against the half unit"
    # the two-by-two matrix U with U^+ sigma_b U = sum_c turn[b, c] sigma_c
    vector = np.array([turn[2, 1] - turn[1, 2], turn[0, 2] - turn[2, 0], turn[1, 0] - turn[0, 1]])
    quaternion = np.array([1 + np.trace(turn), *(-vector)])
    if np.linalg.norm(quaternion) < 1e-6:
        w, e = np.linalg.eigh((turn + turn.T) / 2)
        quaternion = np.array([0, *e[:, -1]])
    quaternion = quaternion / np.linalg.norm(quaternion)
    U = quaternion[0] * np.eye(2) - 1j * np.tensordot(quaternion[1:], SIGMA, (0, 0))
    for b in range(3):
        if not np.allclose(U.conj().T @ SIGMA[b] @ U, np.tensordot(turn[b], SIGMA, (0, 0)), atol=1e-7):
            U = U.conj().T
            break
    for b in range(3):
        assert np.allclose(U.conj().T @ SIGMA[b] @ U, np.tensordot(turn[b], SIGMA, (0, 0)), atol=1e-7)
    return pair @ U.conj().T, size, float(levels[2] - levels[0]), float(levels[1] - levels[0])


# one unit on a voxel, pointing nowhere along x, along y, along z
NOWHERE = np.array([[-r, 0, r], [1j * r, 0, 1j * r], [0, 1, 0]], complex)


def passed_on(before, after, n, follow):
    """How the half unit gets from the end of a row (before) to the end of the row with one voxel more (after). follow: the state of
    the new voxel is NOWHERE along follow times the last one's unit; if follow is a direction and not a matrix, it is NOWHERE along
    that direction, whatever the last one does. The passing is plain + i parts . sigma; gives the shares of the half turn about n
    and of the plain part."""
    old = before.reshape(-1, 3, 2)
    if follow.ndim == 1:
        new = np.einsum("a,isq,ac->iscq", follow, old, NOWHERE)
    else:
        new = np.einsum("ab,bst,itq,ac->iscq", follow, L, old, NOWHERE)
    M = after.conj().T @ new.reshape(-1, 2)
    plain = np.trace(M) / 2
    parts = np.array([np.trace(s @ M) / 2 for s in SIGMA])
    whole = abs(plain) ** 2 + np.sum(abs(parts) ** 2)
    one_phase = abs(plain ** 2 - np.sum(parts ** 2)) / whole  # 1 if plain and parts / i are real up to one common phase
    return dict(share=float(abs(parts @ n) ** 2 / whole), plain_share=float(abs(plain) ** 2 / whole), one_phase=float(one_phase), hop=float(np.sqrt(whole)))


def run_handon(x, first, last, folder, y=0.0):
    out = []
    for seed in range(first, last + 1):
        row = [PORTS[p] for p in random_ports(np.random.default_rng(7000 + seed), 8)]
        before, size, gap, split = end_doublet(row[:7], x, y)
        after, _, gap_after, split_after = end_doublet(row, x, y)
        n = row[7]
        out.append(dict(seed=seed, **passed_on(before, after, n, x * np.outer(n, n) - (1 - y) * (np.eye(3) - np.outer(n, n))),
                        size=[float(v) for v in size], gap=min(gap, gap_after), split=max(split, split_after)))
    shares = [o["share"] for o in out]
    save(folder, "handon_%s%s_%d_%d" % (name_of(x), "_rolling_" + name_of(y) if y else "", first, last), dict(evenness=x, rolling=y, least_share=min(shares), mean_share=float(np.mean(shares)), rows=out))


def run_ways(folder):
    """Added after: does the half turn depend on how the contact hands a unit on? Four ways, on five rows each of voxels that roll
    (evenness 1 and 0.9) and of voxels grown together (evenness 2, rolling 3)."""
    out = []
    for x, y in ((1.0, 0.0), (0.9, 0.0), (2.0, 3.0)):
        for seed in range(5):
            row = [PORTS[p] for p in random_ports(np.random.default_rng(7000 + seed), 8)]
            before, after, n = end_doublet(row[:7], x, y)[0], end_doublet(row, x, y)[0], row[7]
            ways = dict(turned_by_the_contact=x * np.outer(n, n) - (1 - y) * (np.eye(3) - np.outer(n, n)), as_the_last_one=np.eye(3),
                        from_the_contact_alone=n, square_to_both=np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]]))
            out.append(dict(evenness=x, rolling=y, seed=seed, **{name: passed_on(before, after, n, follow) for name, follow in ways.items()}))
    save(folder, "ways", out)


# ---------------------------------------------------------------- Q420, Q421
def minus_round_each_ring():
    """A sign for every contact of the four-port net, repeating after two repeats of the net in each direction, such that the product
    round every ring of six contacts is minus. Returned as sign[cell][port]; the contact joins an even voxel in that cell to the odd
    voxel in the cell moved by the port's step."""
    steps = np.vstack([np.zeros(3, int), np.eye(3, dtype=int)])
    number = lambda cell, port: 4 * int(np.dot(np.mod(cell, 2), (4, 2, 1))) + port
    rows = []
    for cell in np.ndindex(2, 2, 2):
        for a in range(4):
            for b in range(a + 1, 4):
                for c in range(b + 1, 4):
                    row = np.zeros(33, np.uint8)
                    for start, port in ((cell, a), (cell + steps[a] - steps[b], b), (cell + steps[a] - steps[b], c), (cell - steps[b] + steps[c], a), (cell - steps[b] + steps[c], b), (cell, c)):
                        row[number(start, port)] ^= 1
                    row[32] = 1
                    rows.append(row)
    M, done, sign = np.array(rows), 0, np.zeros(32, int)
    pivots = []
    for column in range(32):
        found = np.nonzero(M[done:, column])[0]
        if len(found):
            M[[done, done + found[0]]] = M[[done + found[0], done]]
            others = np.nonzero(M[:, column])[0]
            M[others[others != done]] ^= M[done]
            pivots.append(column)
            done += 1
    assert not M[done:].any(), "no such signs"
    sign[pivots] = M[:done, 32]
    assert all((np.dot(row[:32], sign) - 1) % 2 == 0 for row in rows)
    return (-1.0) ** sign.reshape(8, 4), steps


def light_levels(signs, steps, repeats, waves, half_turn_hop=True):
    """Shares of an end's levels below 0.4, 0.2, 0.1 and 0.05 of a hop, over waves drawn at random. A single light point gives eight
    times fewer for every halving, a line of them four times, a sheet of them twice."""
    cells = np.array([c for c in np.ndindex(*(repeats,) * 3)])
    moves = PORTS[1:] - PORTS[0]
    pool = np.random.default_rng(8).random((waves, 3)) @ (2 * np.pi * np.linalg.inv(moves).T / repeats)
    size = 2 if half_turn_hop else 1
    found = []
    for k in pool:
        block = np.zeros((len(cells) * size,) * 2, complex)
        for i, cell in enumerate(cells):
            for p in range(4):
                j = int(np.dot(np.mod(cell + steps[p], repeats), (repeats ** 2, repeats, 1)))
                hop = 1j * np.tensordot(PORTS[p], SIGMA, (0, 0)) if half_turn_hop else np.eye(1)
                block[i * size:(i + 1) * size, j * size:(j + 1) * size] += signs[i, p] * np.exp(1j * k @ PORTS[p]) * hop
        found.append(np.linalg.svd(block, compute_uv=False))
    return [float((np.array(found) < e).mean()) for e in (0.4, 0.2, 0.1, 0.05)]


def run_tied(folder):
    rng = np.random.default_rng(4)
    ways = rng.normal(size=(100, 3))
    ways /= np.linalg.norm(ways, axis=1)[:, None]
    waves = {}
    for size in (0.05, 0.03, 0.01):
        off, off_plain, hands = 0.0, 0.0, 0.0
        for way in ways:
            k = size * way
            block = sum(1j * np.tensordot(n, SIGMA, (0, 0)) * np.exp(1j * k @ n) for n in PORTS)
            e, v = np.linalg.eigh(np.block([[np.zeros((2, 2)), block], [block.conj().T, np.zeros((2, 2))]]))
            off = max(off, float(abs(abs(e) / (4 / 3 * size) - 1).max()))
            along = np.kron(np.eye(2), np.tensordot(way, SIGMA, (0, 0)))
            for pair in (v[:, :2], v[:, 2:]):
                hands = max(hands, float(abs(np.sort(np.linalg.eigvalsh(pair.conj().T @ along @ pair)) - [-1, 1]).max()))
            off_plain = max(off_plain, float(abs((4 - abs(sum(np.exp(1j * k @ n) for n in PORTS))) / (2 / 3 * size ** 2) - 1)))
        waves["%.2f" % size] = dict(worst_off_four_thirds=off, worst_off_one_hand_each=hands, without_half_turn_worst_off_parabola=off_plain)
    ring = np.eye(2)
    for way, port in ((1, 0), (-1, 1), (1, 2), (-1, 0), (1, 1), (-1, 2)):
        ring = ring @ (way * 1j * np.tensordot(PORTS[port], SIGMA, (0, 0)))
    signs, steps = minus_round_each_ring()
    save(folder, "tied", dict(directions=100, by_wavenumber_times_contact=waves, half_turns_round_a_ring_of_six=float(np.real(np.trace(ring)) / 2),
                              share_of_levels_below=[0.4, 0.2, 0.1, 0.05], half_turn_hop=light_levels(np.ones((1, 4)), steps, 1, 20000),
                              half_turn_hop_and_a_minus_round_each_ring=light_levels(signs, steps, 2, 2500), plain_hop=light_levels(np.ones((1, 4)), steps, 1, 20000, False)))


def run_both(folder):
    here = os.path.dirname(os.path.abspath(__file__))
    out = {}
    base = np.array([[0, 0, 0], [0, 2, 2], [2, 0, 2], [2, 2, 0]])
    steps = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
    for blocks in (1, 2, 3):
        side = 4 * blocks
        cells = np.array(np.meshgrid(*[range(blocks)] * 3, indexing="ij")).reshape(3, -1).T * 4
        A = (cells[:, None] + base[None]).reshape(-1, 3)
        cuts = []
        for shift in ((0, 0, 0), (2, 2, 2)):  # the voxels' net, and the gaps' net, which is the same net moved by half the repeat
            starts = np.repeat(A + shift, 4, 0) % side
            ends = starts + np.tile(steps, (len(A), 1))
            row = []
            for axis in range(3):
                for height in (0.5, 1.5, 2.5, 3.5):
                    lo, hi = np.minimum(starts, ends)[:, axis], np.maximum(starts, ends)[:, axis]
                    row.append(int(((lo < height) & (hi > height)).sum() + ((lo < height - side) & (hi > height - side)).sum() + ((lo < height + side) & (hi > height + side)).sum()))
            cuts.append(row)
        out["four_ports_%d_voxels" % (2 * len(A))] = dict(ports_of_a_voxel=4, product_round_a_voxel=(-1) ** 4, contacts_through_flat_cuts_voxels=cuts[0], contacts_through_flat_cuts_gaps=cuts[1],
                                                         every_cut_even=all((a + b) % 2 == 0 for a, b in zip(*cuts)))
    out["three_ports"] = dict(ports_of_a_voxel=3, product_round_a_voxel=(-1) ** 3)
    parted = json.load(open(os.path.join(here, "..", "linking", "parted.json")))
    out["parted_of_the_last_step"] = parted
    save(folder, "both", out)


# ---------------------------------------------------------------- added after: how wide the necks of the smooth surface are
def run_neck(folder):
    """Radius of the neck at the middle of a contact of the four-port net's smooth surface (standard formula, as drawn in the step on
    linking), over half a contact's length; and how such a neck resists twisting and rolling, over slipping, by two rough formulas:
    two solid bodies joined at a round spot (Mindlin, Reissner and Sagoci, Borowicka), and a thin-walled tube. Poisson's ratio 2/7."""
    axis = np.ones(3) / np.sqrt(3)
    one = np.cross(axis, [0, 0, 1.0]) / np.linalg.norm(np.cross(axis, [0, 0, 1.0]))
    other = np.cross(axis, one)
    middle, half = np.pi / 4 * np.ones(3), np.sqrt(3) * np.pi / 4
    surface = lambda p: np.cos(p).prod() + np.sin(p).prod()  # 1 at the two voxels' centers, 0 on the surface
    radii = []
    for angle in np.linspace(0, 2 * np.pi, 72, endpoint=False):
        ray = np.cos(angle) * one + np.sin(angle) * other
        low, high = 0.0, next(r for r in np.arange(0.01, 3, 0.01) if surface(middle + r * ray) < 0)
        for _ in range(50):
            mid = (low + high) / 2
            low, high = (mid, high) if surface(middle + mid * ray) > 0 else (low, mid)
        radii.append(low / half)
    a, nu = float(np.mean(radii)), 2 / 7
    save(folder, "neck", dict(radius_over_half_a_contact=a, least=float(min(radii)), most=float(max(radii)), poisson=nu,
                              solid=dict(evenness=2 / 3 * (2 - nu) * a ** 2, rolling=(2 - nu) / (3 * (1 - nu)) * a ** 2),
                              thin_walled=dict(evenness=2 * a ** 2, rolling=2 * (1 + nu) * a ** 2)))


if __name__ == "__main__":
    command, rest = sys.argv[1], sys.argv[2:]
    folder = rest[-1]
    if command == "contact":
        run_contact(folder)
    elif command == "three":
        run_three(folder)
    elif command == "bends":
        run_bends(folder)
    elif command == "window":
        run_window(rest[0], float(rest[1]), int(rest[2]), int(rest[3]), folder)
    elif command == "random":
        run_random(int(rest[0]), float(rest[1]), int(rest[2]), folder, *map(float, rest[3:-1]))
    elif command == "ring":
        run_ring(int(rest[0]), folder)
    elif command == "strong":
        run_strong(float(rest[0]), int(rest[1]), folder)
    elif command == "short":
        run_short(float(rest[0]), folder)
    elif command == "handon":
        run_handon(float(rest[0]), int(rest[1]), int(rest[2]), folder, *map(float, rest[3:-1]))
    elif command == "ways":
        run_ways(folder)
    elif command == "tied":
        run_tied(folder)
    elif command == "neck":
        run_neck(folder)
    elif command == "both":
        run_both(folder)
    else:
        sys.exit(__doc__)
