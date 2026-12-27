"""Q2520, Q2521, Q2533: light's noise on Kelvin's foam when each wall has a gap of its own, one gap for the wall's capacitor and a third of each of its seams' coils.
C = (A/l)/g, 1/L = K/(mean g of the seam's three walls), g the gap's share against the mean. Second slopes by ln g, for all wave numbers that fit a box."""
from wl_lib import *


def noise(F, ks, lg, grad=False):
    g = np.exp(lg); C = F.A / F.l / g; gm = g[F.tc].mean(1); K = F.K / gm
    B = F.curls(ks) / np.sqrt(C); w2, U = np.linalg.eigh(np.swapaxes(B.conj(), 1, 2) @ (K[None, :, None] * B)); ok = F.real(w2)
    O = np.sqrt(np.where(ok, w2, 1.)); E = .5 * (O * ok).sum() / len(ks)
    if not grad: return E
    lK = .25 * np.einsum('qtn,qn->t', abs(B @ U) ** 2, ok / O) / len(ks) * K                # by ln K
    lC = -.25 * np.einsum('qcn,qn->c', abs(U) ** 2, ok * O) / len(ks)                     # by ln C
    r = -lC; np.add.at(r, F.tc.ravel(), -(lK[:, None] * g[F.tc] / (3 * gm[:, None])).ravel())
    return E, r


out = []
say(out, 'one beat %.2f J; light\'s noise on Kelvin\'s foam %.4f beats a voxel, %.0f J' % (BEAT, N0, N0 * BEAT))
F = KEL['F']; ks = hd.grid(6, F.L); z = np.zeros(F.m)
e = [noise(F, ks, z + x) for x in (-.5, 0., .3, 1.)]
say(out, 'Q2520 all gaps by the factor e^-0.5, e^0.3, e^1: noise changes by', *['%.1e' % (x / e[1] - 1) for x in (e[0], e[2], e[3])])
E, r = noise(F, ks, z, True); sq = F.A < .3
say(out, 'push on ln gap at rest, beats a wall: squares %.4f, hexagons %.4f, sum a voxel %.1e' % (r[sq].mean(), r[~sq].mean(), r.sum() / 2))
say(out, 'Q2533 a gap wider by 1 per cent: ln C %+.6f, ln L %+.6f (sum %.1e): the pace stays, ohms %+.6f' % (-np.log(1.01), np.log(1.01), 0., np.log(1.01)))
G = hd.Foam(F.X * 1.1, F.w * 1.21, F.L * 1.1)
C0, C1, K0, K1 = np.sort(F.A / F.l), np.sort(G.A / G.l), np.sort(F.K), np.sort(G.K)
say(out, 'Q2533 all lengths by 1.1: C a wall x %.9f, L a seam x %.9f; both by 1.1, as a meter of space now holds 1/1.1 as many: ohms and pace as they were, misses %.1e and %.1e'
    % ((C1 / C0).mean(), (K0 / K1).mean(), abs(C1 / C0 - 1.1).max(), abs(K0 / K1 - 1.1).max()))

for m, k in ((2, 3), (3, 2), (4, 2)):
    X, L = hd.bcc(m); F = hd.Foam(X, np.zeros(len(X)), L); ks = hd.grid(k, L); h = 1e-3
    # name each wall by its voxel and its way, so that all voxels' walls come in the same order
    way = np.round((F.u * F.l[:, None]) / 2 ** (1 / 3), 6); flip = np.array([tuple(v) < tuple(-v) for v in way])
    own = np.where(flip, F.j, F.i); way = np.where(flip[:, None], -way, way)
    kinds = sorted({tuple(v) for v in way}); kind = np.array([kinds.index(tuple(v)) for v in way])
    at = np.zeros((F.n, 7), int); at[own, kind] = np.arange(F.m)
    H = np.zeros((F.n, 7, 7))
    for a in range(7):
        d = np.zeros(F.m); d[at[0, a]] = h
        H[:, :, a] = ((noise(F, ks, d, True)[1] - noise(F, ks, -d, True)[1]) / (2 * h))[at]
    qs = np.array(list(itertools.product(range(m), repeat=3))) @ (2 * np.pi * np.linalg.inv(L).T)
    extra = 2 * np.pi / 2 ** (1 / 3) * np.array([1, 0, 0])                       # the second half of the zone of a lattice with a voxel in the cube's middle
    qs = np.concatenate([qs, qs + extra]); d = F.X - F.X[0]
    W = np.array([np.einsum('n,nab->ab', np.exp(-1j * d @ q), H) for q in qs])
    ev, U = np.linalg.eigh(.5 * (W + np.swapaxes(W.conj(), 1, 2)))
    b = np.unravel_index(ev.argmin(), ev.shape); q = qs[b[0]] * 2 ** (1 / 3) / (2 * np.pi)
    one = H[0].diagonal(); sqk = np.array([abs(abs(np.array(v)).max() - 1) < 1e-6 for v in kinds])
    say(out, 'Q2521 box of %d voxels, %d wave numbers for the noise: softest pattern %.4f beats a wall for each (ln gap)^2, %.0f J, at q = (%.2f %.2f %.2f) turns a cube; its walls %s; stiffest %.4f'
        % (F.n, len(ks), ev.min(), ev.min() * BEAT, *q, np.round(abs(U[b[0]][:, b[1]]), 2), ev.max()))
    say(out, '      one wall alone: hexagon %.4f, square %.4f; squares are kinds %s' % (one[~sqk].mean(), one[sqk].mean(), np.nonzero(sqk)[0]))
    say(out, '      one wall 10 per cent thicker has to cost more than %.2f J (half the spring times 0.1 squared), %.2f J by ln 1.1' % (-ev.min() * BEAT * .005, -ev.min() * BEAT * .5 * np.log(1.1) ** 2))
keep(out, 'wl_gap.txt')
