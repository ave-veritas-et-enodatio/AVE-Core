"""What if the hands of a foam's seams stood still while light ran free (Q2109), and the flux a rest state holds (Q2102).

python3 mo_frozen.py part <0..3> | sum
The wall currents of the lowest states found, (e/hbar) J sin(step), run from middle to middle, so nothing piles up at any
voxel. Their field at a wave arrow k is mu0 i k x j / k^2; its strength S is per direction: <B_i B_j> = S (1 - kk), in
tesla^2 m^3. Second way: every seam with a hand taken as a small magnet, its own ring current times its triangle, at its
own place, and nothing else. Everything goes with the couplings, taken as SUM joules for each voxel.
"""
import sys
import numpy as np
import mo_lib as m
import mo_foam_ids as ids
from mo_lib import HBAR, H, Q, MU0, D

SUM = 20.0                                                         # J per voxel, all its walls: the edge by averages
WAVES = np.array([v for v in np.ndindex(5, 5, 5)]) - 2
WAVES = np.array([v for v in WAVES if 0 < v @ v <= 4])


def spectrum(f, amp, h):
    """S for currents amp (A) on the walls, and for the hands alone, by wave number."""
    L = f.N ** (1 / 3)
    ring = (amp[f.seam_w] * f.seam_s).mean(1) * (h != 0)
    mid = np.array([np.mean([f.pos(v) for v in k], axis=0) for k in f.seams])
    out = {}
    for v in WAVES:
        k = 2 * np.pi / L * v
        j = ((amp * np.sinc(f.r @ k / 2 / np.pi) * np.exp(-1j * f.wall_x @ k))[:, None] * f.r).sum(0)
        B = np.cross(k, j) / (k @ k)
        M = ((ring * np.exp(-1j * mid @ k))[:, None] * f.seam_a).sum(0)
        M = M - k * (k @ M) / (k @ k)
        out.setdefault(int(v @ v), []).append([(abs(B) ** 2).sum() / f.N / 2, (abs(M) ** 2).sum() / f.N / 2])
    unit = MU0 ** 2 * D                                            # currents in A, lengths in d
    return {q: (np.mean(x, axis=0) * unit).tolist() for q, x in out.items()}


def currents(f, th):
    J = f.coupling('gap')
    return Q / HBAR * J * SUM / (2 * J.sum() / f.N) * np.sin(th[f.wj] - th[f.wi])


if sys.argv[1] == 'part':
    part = int(sys.argv[2])
    rows = [r for p in range(4) for r in m.load(f'foam_part{p}') if r['rule'] == 'gap' and r['N'] == 200]
    out = []
    for r in rows[part::4]:
        f = ids.foam(r['foam'], r['N'])
        th = np.array(r['phases'])
        amp = currents(f, th)
        h, d, size = m.hands(f, th)
        pile = np.zeros(f.N)
        np.add.at(pile, f.wi, amp)
        np.add.at(pile, f.wj, -amp)
        flux = abs(m.Coils(f).flux(amp)) * MU0 * D / (H / Q)
        a = f.seam_a / np.linalg.norm(f.seam_a, axis=1)[:, None]
        out.append(dict(foam=f.name, N=f.N, given=True, piles_up=float(abs(pile).max() / abs(amp).max()), S=spectrum(f, amp, h),
                        flux_median=float(np.median(flux)), flux_99=float(np.percentile(flux, 99)), flux_most=float(flux.max()), over=float((flux > 1e-4).mean()),
                        lean=float(np.linalg.norm((h[:, None] * a).sum(0)) / (h != 0).sum())))
    sizes = [(N, s) for N, n in ((100, 16), (400, 12), (800, 8)) for s in range(31, 31 + n)]
    for N, s in sizes[part::4]:
        f = m.thrown(s, N)
        e, sp, es = m.lowest(f, f.coupling('gap'), 2, 12, 2000, seed=s)
        th = np.arctan2(sp[:, 1], sp[:, 0])
        h, d, size = m.hands(f, th)
        out.append(dict(foam=f.name, N=N, given=False, S=spectrum(f, currents(f, th), h), hand=float((h != 0).mean()), level=float(-e / f.coupling('gap').sum())))
    m.save(f'frozen_part{part}', out)

if sys.argv[1] == 'sum':
    out = sum((m.load(f'frozen_part{p}') for p in range(4)), [])
    ten = [r for r in out if r['given']]
    print('--- flux through the seams of the ten rest states of 200, in quanta h/e')
    print('  median %.1e, 99 in 100 under %.1e, most %.1e; over 1e-4: %.4f of the seams; currents pile up nowhere, to %.0e' % (
        np.median([r['flux_median'] for r in ten]), max(r['flux_99'] for r in ten), max(r['flux_most'] for r in ten), np.mean([r['over'] for r in ten]), max(r['piles_up'] for r in ten)))
    print('  hands as arrows along the seams, all added up: %.3f to %.3f of what they would be if all lay one way' % (min(r['lean'] for r in ten), max(r['lean'] for r in ten)))
    print('--- strength S of the field at long waves, T^2 m^3: all currents, and hands alone as magnets')
    table = {}
    for N in (100, 200, 400, 800):
        r = [y for y in out if y['N'] == N]
        table[N] = {q: [float(np.mean([y['S'][str(q)][k] for y in r])) for k in (0, 1)] for q in (1, 2, 3, 4)}
        se = np.std([y['S']['1'][0] for y in r]) / np.sqrt(len(r))
        print('  %d voxels, %2d foams: all %s (first give or take %.1g); hands alone %s' % (N, len(r), ['%.2g' % table[N][q][0] for q in table[N]], se, ['%.2g' % table[N][q][1] for q in table[N]]))
    k = np.array([2 * np.pi / N ** (1 / 3) * np.sqrt(q) for N in table for q in table[N]])
    fit = [np.polyfit(np.log(k), np.log([table[N][q][n] for N in table for q in table[N]]), 1) for n in (0, 1)]
    print('  as a power of the wave number: all currents %.2f, hands alone %.2f' % (fit[0][0], fit[1][0]))
    S_all = float(np.mean([r['S']['1'][0] for r in ten]))
    S_hand = float(np.mean([y['S'][q][1] for y in out for q in ('1', '2')]))

    def reach(S):
        way = 4 * np.pi * HBAR ** 2 / (Q ** 2 * S)
        return dict(S=S, ball_1m=float(np.sqrt(2 * S / (4 / 3 * np.pi))), ball_atom=float(np.sqrt(2 * S / (4 / 3 * np.pi * 1e-30))), way=way, weaker=float(np.sqrt(crab / way)), weaker_1m=float(np.sqrt(1 / way)))
    crab = 2.3e15 / (1.12e-8 * 299792458.0)                        # E/(e B c), 2.3 PeV in 112 microgauss
    res = dict(table=table, power=[float(fit[0][0]), float(fit[1][0])], as_fixed=reach(S_all), hands_alone=reach(S_hand), crab_way=crab, sum_J=SUM,
               flux=dict(median=float(np.median([r['flux_median'] for r in ten])), p99=max(r['flux_99'] for r in ten), most=max(r['flux_most'] for r in ten), over=float(np.mean([r['over'] for r in ten]))),
               lean=[min(r['lean'] for r in ten), max(r['lean'] for r in ten)])
    # if the growth to long waves went on, the mean field over a ball of 1 m: S(k) = S1 (k/k1)^p
    p, k1 = fit[0][0], 2 * np.pi / 200 ** (1 / 3) / D
    res['if_growth_went_on_1m'] = float(np.sqrt(2 * S_all / (4 / 3 * np.pi) * k1 ** (-p)))
    for tag in ('as_fixed', 'hands_alone'):
        r = res[tag]
        print('  %-11s S %.2g: mean field over a ball of 1 m %.2g T, over one of 1e-10 m %.2g T; an electron holds its way for %.2g m; 2.3 PeV round the Crab asks for %.2g m: currents %.2g times weaker; one straight metre: %.2g times' % (
            tag, r['S'], r['ball_1m'], r['ball_atom'], r['way'], crab, r['weaker'], r['weaker_1m']))
    print('  if the growth of all currents toward long waves went on to 1 m, the field there would be about %.0e T' % res['if_growth_went_on_1m'])
    m.save('frozen', res)
