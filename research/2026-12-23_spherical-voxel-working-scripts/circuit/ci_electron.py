"""Q1904 to Q1906: the electron's lane on the four-port net. Do the electron's filled levels tie light's line to ground, does the box pass one electron and
nothing else, and how does its wave fade under the edge. The box is the one of section 9AI: the pattern 'all ports in step' open at +w0, the half pattern
short at -w0, the third pattern a constant b. Lengths in contacts d, beats in c/d."""
from ci_tables import *
from store_net import hops, TZ                                               # noqa: E402

out = {}
rng = np.random.default_rng(1904)

# ---------------------------------------------------------------- Q1904: the filled levels under an even flux on all contacts
Ro, Co, St, Am = h = hops(1.0)


def tie(M, N, whole=False):
    """second order in an even flux A: the two parts of the energy of the filled levels, for each voxel, in hops. The step takes the flux along: exp(i St.A).
    A wave and the one that runs the other way answer alike, so half of the zone is enough; 'whole' checks that"""
    u = (np.arange(N) + .5) / N
    ks = np.array(np.meshgrid(u if whole else u[:N // 2], u, u, indexing='ij')).reshape(3, -1).T @ G
    first = np.zeros((3, 3)); second = np.zeros((3, 3))
    for part in np.array_split(ks, max(1, len(ks) // 20000)):
        ph = np.exp(1j * part @ St.T) * Am

        def put(c):
            m = np.zeros((len(part), 8, 8), complex)
            np.add.at(m, (slice(None), Ro, Co), ph * c)
            return m
        H = put(1) + M * TZ
        e, W = np.linalg.eigh(H)
        F, X = W[:, :, :4], W[:, :, 4:]
        g = 1 / (e[:, :4, None] - e[:, None, 4:])
        v = [F.conj().transpose(0, 2, 1) @ put(1j * St[:, i]) @ X for i in range(3)]
        for i in range(3):
            for j in range(i, 3):
                w = put(-St[:, i] * St[:, j])
                first[i, j] += np.einsum('kai,kab,kbi->', F.conj(), w, F).real
                second[i, j] += 2 * np.einsum('kij,kij,kij->', v[i], v[j].conj(), g).real
    return first / len(ks) / 2, second / len(ks) / 2


rows = []
for m, N in ((1.0, 24), (.6, 28), (.3, 44), (-.3, 44), (-.6, 28), (-1.0, 24)):
    a, b = tie(4 + m, N)
    rows.append([m, N, float(a[0, 0]), float(b[0, 0]), float(abs(a + b).max() / abs(a[0, 0]))])
grid = []
for N in (8, 16, 24, 32):
    a, b = tie(4.3, N)
    grid.append([N, float(abs(a + b).max() / abs(a[0, 0]))])
half, full = tie(4.3, 8), tie(4.3, 8, True)
out['Q1904'] = dict(columns='weight in hops, points along the zone, first part, second part, their sum over the first', rows=rows, worst=max(r[4] for r in rows),
                    falls_with_the_grid_at_0p3=grid, half_zone_against_whole=float(max(abs(half[0] - full[0]).max(), abs(half[1] - full[1]).max())))


# ---------------------------------------------------------------- Q1905: every level of the box over the zone
ks = rng.random((6000, 3)) @ G
small = dirs(1500, 5) * (0.6 * rng.random((1500, 1)) ** (1 / 2))             # more of them where the electron runs
allk = np.vstack([ks, small]); kk = fold(allk)
res = {}
for b in (1.0, -1.0, 2.0, .5, -.4):
    for m in (.01, .1):
        ev = levels(allk, m, b=b)
        under, worst, count, floor_other = 0, 0, set(), 9.
        for e, k in zip(ev, kk):
            low = e[abs(e) < .5]
            law = np.sqrt(m * m + k * k)
            under += len(low)
            if len(low):
                worst = max(worst, float(abs(abs(low) / law - 1).max()))
            count.add((len(low), int((low > 0).sum())))
            floor_other = min(floor_other, float(np.sort(abs(e))[4]))          # the first that is not one of the electron's four
        gap = levels([[0, 0, 0]], m, b=b)[0]
        res[f'b={b}, w0={m}'] = dict(levels_under_half=under, worst_miss_of_the_law=worst, how_many_and_how_many_up=sorted(count), least_beat_of_any_other=floor_other,
                                     lower_edge_over_w0_less_1=float(np.min(gap[gap > 0]) / m - 1), upper_edge_of_the_other_side=float(np.max(gap[gap < 0]) / m + 1))
square = {}
for b in (1.0, -1.0, 2.0):
    r = []
    for k in (.05, .1, .2, .4):
        e = np.concatenate([[q for q in x if 0 < q < .7][:2] for x in levels(dirs(40, 3) * k, 1e-9, b=b)])
        r.append([k, float((e / k - 1).min()), float((e / k - 1).max())])
    square[b] = dict(rows=r, power=slope([q[0] for q in r], [max(abs(q[1]), abs(q[2])) for q in r]), factor=[r[0][1] / r[0][0] ** 2, r[0][2] / r[0][0] ** 2])
out['Q1905'] = dict(zone=res, wave_numbers=len(allk), miss_with_wave_number=square)


# ---------------------------------------------------------------- Q1906: under the edge
def fade(E, m, u, b=1.0, al=1 / 6, be=1 / 6):
    """the rate at which a wave that does not run dies out along u: k = i kappa u, found as a zero of the net's own table"""
    Y = al * (E - m) * P6 - 1 / (be * (E + m)) * P7 + b * P8

    def f(kap):
        r = np.repeat(np.exp(.5 * kap * E4 @ u), 2)
        M = r[:, None] * Y / r + Y * r / r[:, None]
        e = np.linalg.eigvalsh((M + M.conj().T) / 2)
        return e[np.argmin(abs(e))]
    ask = np.sqrt(m * m - E * E)
    g = ask * np.linspace(.8, 1.2, 9)
    v = [f(x) for x in g]
    for i in range(8):
        if v[i] * v[i + 1] < 0 and abs(v[i]) < 1 and abs(v[i + 1]) < 1:
            return brentq(f, g[i], g[i + 1], xtol=1e-16, rtol=1e-14) / ask
    return np.nan


uu = np.vstack([dirs(24, 9), [[1, 0, 0]], [[1, 1, 1] / np.sqrt(3)], [[1, 1, 0] / np.sqrt(2)]])
rows = {}
for b in (1.0, -1.0, 2.0):
    for x in (0., .5, -.5, .9):
        r = []
        for m in (.08, .04, .02, .01):
            f = np.array([fade(x * m, m, u, b) for u in uu])
            r.append([m, float(f.min() - 1), float(f.max() - 1)])
        rows[f'b={b}, beat {x} w0'] = dict(rows=r, power=slope([q[0] for q in r], [max(abs(q[1]), abs(q[2])) for q in r]))
A = 1e-10
out['Q1906'] = dict(columns='w0 (that is d over the electron length), least and largest fade over the law, less 1', rows=rows, dB_for_a_fade_length=float(20 * np.log10(np.e)),
                    tunnel={eV: [float(np.sqrt(2 * eV / (MEV * 1e6) - (eV / (MEV * 1e6)) ** 2) / LAM * A), float(20 * np.log10(np.e) * np.sqrt(2 * eV / (MEV * 1e6) - (eV / (MEV * 1e6)) ** 2) / LAM * A)] for eV in (4., 4.5, 5.)},
                    note='tunnel: fade rate for each angstrom, dB for each angstrom, at so many eV under the edge')
save('electron', out)
