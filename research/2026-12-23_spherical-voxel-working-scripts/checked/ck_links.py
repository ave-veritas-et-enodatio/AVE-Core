"""Second half of the independent check, tested again by me: section 9HD, two linked flux tubes on a cubic net, drawn thin in different orders.
What stays at the end is a whole number: how often the phase of det X runs round while the net goes from the empty one, through the tubes, back to the empty one
(all contacts at whole turns). X is the net's own matrix, X = i sigma.s + sum_j (1 - c_j) - m, written here afresh and not taken from links/ln_trade.py.
Along a way, steps are halved until the phase moves by less than a fifth of a radian in each, so no single level has to be followed.
Only fixed nets are worked, nothing is stepped in time.
Run as: python3 ck_links.py order | constant | table | coats        (one to two minutes each)
        python3 ck_links.py slips                                   (seconds: the same link made of thin lines, one contact after the other)
        python3 ck_links.py large N side start order [constant]     (12 voxels a side: about two minutes)        Writes out/links_*.json"""
import json, os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)


def squares(N, side):
    """Two flat squares of contacts at right angles, each one whole slip, whose edges are two closed lines linked once. Returns them one by one."""
    a, b = np.zeros((3, N, N, N)), np.zeros((3, N, N, N))
    r = np.arange(1, 1 + side)
    a[2][np.ix_(r, r, [1 + side // 2])] = 1
    b[0][np.ix_([side // 2 + side % 2], (r + side // 2) % N, r)] = 1
    return a, b


def spread(w, width):
    """The same slips, spread as heat spreads; width 0 gives them back sharp."""
    if width == 0:
        return w.copy()
    N = w.shape[1]
    q = 4 * np.sin(np.pi * np.arange(N) / N)**2
    f = np.exp(-width * (q[:, None, None] + q[None, :, None] + q[None, None, :]))
    return np.stack([np.fft.ifftn(np.fft.fftn(c) * f).real for c in w])


def rings(A):
    """Flux through every ring, in fluxoids if A is given in fluxoids."""
    step = lambda f, j: np.roll(f, -1, j)
    return np.stack([step(A[2], 1) - A[2] - step(A[1], 2) + A[1], step(A[0], 2) - A[0] - step(A[2], 0) + A[2], step(A[1], 0) - A[1] - step(A[0], 1) + A[0]])


def linkage(A, B):
    """Flux of the one tube that is led through the other, in fluxoids: 1 for two thin lines linked once."""
    F = rings(B)
    return sum(float((A[k] * np.roll(F[k], -1, k)).sum()) for k in range(3))


def matrix(A, m):
    """X for contact phases 2 pi A; the waves close with a minus round the block."""
    N = A.shape[1]
    M = N**3
    site = np.arange(M).reshape(N, N, N)
    X = np.zeros((M, 2, M, 2), complex)
    X[site.ravel(), 0, site.ravel(), 0] = X[site.ravel(), 1, site.ravel(), 1] = 3 - m
    for j in range(3):
        U = np.exp(2j * np.pi * A[j])
        edge = [slice(None)] * 3
        edge[j] = -1
        U[tuple(edge)] *= -1
        here, there, U = site.ravel(), np.roll(site, -1, j).ravel(), U.ravel()
        for s in range(2):
            for t in range(2):
                X[here, s, there, t] += U * (PAULI[j][s, t] - (s == t)) / 2
                X[there, s, here, t] += U.conj() * (-PAULI[j][s, t] - (s == t)) / 2
    return X.reshape(2 * M, 2 * M)


def phase(A, m):
    s, _ = np.linalg.slogdet(matrix(A, m))
    return s


def rounds(way, marks, m, small=.2):
    """How often the phase of det X runs round along way(t), t through marks; also the largest single step left."""
    total, worst, nets = 0., 0., 0
    have = {t: phase(way(t), m) for t in marks}
    stack = [(a, b) for a, b in zip(marks[:-1], marks[1:])][::-1]
    while stack:
        a, b = stack.pop()
        d = float(np.angle(have[b] / have[a]))
        if abs(d) > small and b - a > 1e-6:
            c = (a + b) / 2
            have[c] = phase(way(c), m)
            stack += [(c, b), (a, c)]
            continue
        total, worst, nets = total + d, max(worst, abs(d)), nets + 1
    return total / (2 * np.pi), worst, len(have)


def drawn(N, side, start, order):
    """The way as one parameter t: 0 to 1 turned up at the start width, then drawn thin. order: 'together', 'first' or 'second' (which tube is drawn thin first)."""
    a, b = squares(N, side)
    thin = lambda x: start * (1 - x)**2                         # the width goes to nought; slowly at the end, where most happens

    def way(t):
        if t <= 1:
            return t * spread(a + b, start)
        x, y = min(t - 1, 1), max(t - 2, 0)
        if order == 'together':
            return spread(a + b, thin(x))
        if order == 'second':
            return spread(b, thin(x)) + spread(a, thin(y))
        return spread(a, thin(x)) + spread(b, thin(y))
    return way, (2 if order == 'together' else 3)


def moment(N, side, start, order):
    """Share of the link that is in the flux when the fullest ring of the tube drawn first holds half a fluxoid."""
    a, b = squares(N, side)
    if order == 'second':
        a, b = b, a
    full = lambda w: float(abs(rings(spread(a, w))).max())
    if full(start) >= .5:
        return linkage(spread(a, start), spread(b, start)), full(start)
    lo, hi = 0., start
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if full(mid) > .5 else (lo, mid)
    w = (lo + hi) / 2
    return linkage(spread(a, w), spread(b, w if order == 'together' else start)), w


def work(N, side, start, order, m=1., pieces=16):
    t0 = time.time()
    way, end = drawn(N, side, start, order)
    marks = np.linspace(0, end, end * pieces + 1).tolist()
    n, worst, nets = rounds(way, marks, m)
    share, width = moment(N, side, start, order)
    out = way(end)
    r = dict(voxels=N, side=side, start_width=start, order=order, constant=m, electrons_changed=n, largest_step=worst, nets=nets, link_in_the_flux_at_half_a_fluxoid=share, width_then=width,
             link_at_the_end=linkage(*[spread(x, 0) for x in squares(N, side)]), ends_empty=float(abs(np.exp(2j * np.pi * out) - 1).max()))
    print(f"{N:2d} voxels, squares of {side}, start {start:4.2f}, {order:8s}, constant {m:.2f}: changed {n:+.4f}  (link in the flux at half a fluxoid {share:.3f}, largest step {worst:.3f}, {nets} nets, {time.time() - t0:.0f} s)", flush=True)
    return r


def slips(N=6, side=3, tries=3, seed=3, m=1.):
    """The same two linked squares put in slip by slip: one contact after the other goes through a whole turn, in an order drawn by chance. The lines are thin from the start."""
    w = sum(squares(N, side))
    places, rng, rows = np.argwhere(w != 0), np.random.default_rng(seed), []
    for _ in range(tries):
        order = rng.permutation(len(places))

        def way(t):
            whole = int(min(np.floor(t), len(order) - 1))
            A = np.zeros_like(w)
            for i in order[:whole]:
                A[tuple(places[i])] = w[tuple(places[i])]
            A[tuple(places[order[whole]])] = (t - whole) * w[tuple(places[order[whole]])]
            return A
        n, worst, nets = rounds(way, np.linspace(0, len(order), 8 * len(order) + 1).tolist(), m)
        same = float(abs(way(len(order)) - w).max())
        rows.append(dict(voxels=N, side=side, slips=len(order), electrons_changed=n, largest_step=worst, nets=nets, end_differs_from_the_two_squares_by=same))
        print(rows[-1])
    return rows


def coats(tries=300, seed=841):
    """Random coats made as in links/ln_coat.py, but none thrown out: how often is its count of rounds still the link of its two kinds of lines?"""
    sys.path.insert(0, os.path.join(HERE, '..', 'links'))
    import ln_coat as lc
    rng = np.random.default_rng(seed)
    N, tally = 24, {'gentle': [0, 0], 'steep': [0, 0]}
    for _ in range(tries):
        q = lc.gentle(N, rng, .08)
        for _ in range(rng.integers(0, 5)):
            u = lc.turn(rng)
            q = lc.mul(q, lc.mul(lc.mul(u, lc.lump(N, rng.uniform(0, N, 3), rng.uniform(7, 11.5), rng.choice([-1, 1]))), u * [1, -1, -1, -1]))
        q = lc.mul(lc.turn(rng), q)
        kind = 'steep' if lc.steepest(q) > 75 else 'gentle'
        try:
            same = lc.link(q)[0] == -lc.wraps(q, lc.turn(rng))
        except AssertionError:                                  # two lines of one kind through one ring: the count by single slips has no answer
            same = False
        tally[kind][0] += 1
        tally[kind][1] += not same
    r = dict(coats=tries, cut_at_degrees=75, gentle=dict(zip(('drawn', 'fail'), tally['gentle'])), steep=dict(zip(('drawn', 'fail'), tally['steep'])))
    print(r)
    return r


if __name__ == '__main__':
    what = sys.argv[1]
    rows = []
    if what == 'order':
        for N, side, starts in ((6, 3, (3., 1., .5)), (8, 4, (6., 3., 1., .6))):
            for start in starts:
                for order in ('together', 'first', 'second'):
                    rows.append(work(N, side, start, order))
    if what == 'constant':
        for N, side, ms in ((6, 3, (.4, .6, .8, .9, 1., 1.2)), (8, 4, (.4, .6, .8, 1., 1.2))):
            for m in ms:
                rows.append(work(N, side, 3., 'together', m))
    if what == 'table':                                         # where the switch lies, on squares of four
        for order, starts in (('first', (.95, .85, .75, .7, .65)), ('second', (.95, .85, .8, .75, .7))):
            for start in starts:
                rows.append(work(8, 4, start, order))
    if what == 'slips':
        rows = slips()
    if what == 'coats':                                         # line Q840 without the cut that threw out the steep coats
        rows = coats()
    if what == 'large':
        N, side, start, order = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
        m = float(sys.argv[6]) if len(sys.argv) > 6 else 1.
        rows.append(work(N, side, start, order, m, 8))
        what = f'large_{N}_{side}_{start:g}_{order}' + ('' if m == 1 else f'_m{m:g}')
    json.dump(rows, open(os.path.join(HERE, 'out', f'links_{what}.json'), 'w'), indent=1)
