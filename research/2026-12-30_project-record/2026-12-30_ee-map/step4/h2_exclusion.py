"""Step 4, hard spot 2. Is hard contact enough for exclusion? Exact energies of small nets: things that only can't sit on one another, against true half-unit ones. Written 2026-12-30."""
import numpy as np, itertools, math
def nets(Lx, Ly): idx = lambda x, y: x*Ly+y; return Lx*Ly, [(idx(x, y), idx(x+1, y)) for x in range(Lx-1) for y in range(Ly)]+[(idx(x, y), idx(x, y+1)) for x in range(Lx) for y in range(Ly-1)]
def E(n, links, N, sign):
    st = list(itertools.combinations(range(n), N)); pos = {s: i for i, s in enumerate(st)}; H = np.zeros((len(st), len(st)))
    for s in st:
        for a, b in links:
            for i, j in ((a, b), (b, a)):
                if i in s and j not in s:
                    k = sum(1 for z in s if min(i, j) < z < max(i, j)); t = tuple(sorted(set(s)-{i} | {j})); H[pos[t], pos[s]] -= (-1)**k if sign else 1
    return np.linalg.eigvalsh(H)[0]
def one(n, links): H = np.zeros((n, n)); [H.__setitem__((a, b), -1) or H.__setitem__((b, a), -1) for a, b in links]; return np.linalg.eigvalsh(H)
print('lowest energy in hops. bosons = no rule at all; contact = can\'t sit on one another; signs = contact plus a minus at each crossing; exclusion = true half-unit things')
for lab, (Lx, Ly), Ns in (('a line of 10 places', (1, 10), (2, 3, 4)), ('two rails, 2 x 6', (2, 6), (2, 3, 4)), ('a sheet, 4 x 4', (4, 4), (2, 3, 4))):
    n, L = nets(Lx, Ly); e = one(n, L)
    for N in Ns: c, s, f = E(n, L, N, False), E(n, L, N, True), e[:N].sum(); print('   %-20s %d things: no rule %.4f | contact %.4f | signs %.4f | exclusion %.4f   contact does %.1f %% of the job' % (lab, N, N*e[0], c, s, f, 100*(c-N*e[0])/(f-N*e[0])))
print('so on ONE line hard contact is the whole of it, and in two directions it isn\'t: things can go round one another, and the swap needs a minus that no contact gives')
