"""AN ELECTRON WITH TIME AS A FOURTH LIKE DIRECTION, asked for by the independent check. Checked 2026-12-30, 21:54 UTC, by the audit thread (independent-audit/one-tile-electron-fold-noise-2026-12-30/CHECK.md):
it holds for free waves. The miss printed below is the MEAN of the two hands of a wave; the gap between them falls only with the length (after_hands_and_pull.py). One ruler for time is put in for light and
electron. Light's noise parts the two again by about 1 percent over the steps between two mirrors in time.
Question. On points strewn in space and time, with one even stuff everywhere, does an electron get light's top speed without a setting, and does every one of its waves have one real beat?
Law (borrowed: the electron's step rule, a four-part wave). A step from part a to part b goes as the wall's area times (1 - spin along the line, time included) / 2, each part weighs its room.
Why it should hold. The arrows of a room's walls add up to nought, so an even wave of all four parts rests exactly at nought. Walls times distances add up to the box alike in all
four directions, so long waves run at one pace. And only links from a part to its own mirror image cross the mirror in time, so one repeat has a law of the form R*R.
No part may lie ON the mirror: its links would run slantwise. Whether each wave's chance is above nought, too, is asked in after_one_level.py.
Read off: the swing z after one repeat, beat = -ln z. Lumped, lossless, small signal, no noise, no force. On the net the wave only fades, reading that as a beat is borrowed.
python3 after_electron_in_time.py"""
import sys, numpy as np, itertools
sys.dont_write_bytecode = True; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from after_mirror import net, swings, both, near
s0, sx, sy, sz = np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]); G = [np.kron(sx, s) for s in (sx, sy, sz)] + [np.kron(sy, s0)]                          # four directions, all alike
G5 = np.kron(sz, s0); assert all(np.allclose(a @ b + b @ a, 2 * np.eye(4) * (i == j)) for i, a in enumerate(G) for j, b in enumerate(G))
def law(P, E, q, m, room, pair=1.0):
    """M-/z + M0 + z M+ for the electron. pair: the 1 in (1 - spin)/2"""
    n, d = P.shape; M = np.zeros((3, 4 * n, 4 * n), complex); I = np.eye(4); g = G[:d - 1] + [G[3]]
    for (a, b), w in E.items():
        i, j = a[0], b[0]; v = P[j] + np.array(b[1]) - P[i]; r = np.linalg.norm(v); A = w * r; s = sum(x * y for x, y in zip(v / r, g)); ph = np.exp(1j * np.dot(q, b[1][:-1])); t = b[1][-1]
        M[1 + t][4*i:4*i+4, 4*j:4*j+4] += A / 2 * (s - pair * I) * ph; M[1 - t][4*j:4*j+4, 4*i:4*i+4] += A / 2 * (-s - pair * I) / ph
        for x in (i, j): M[1][4*x:4*x+4, 4*x:4*x+4] += pair * A / 2 * I
    for i in range(n): M[1][4*i:4*i+4, 4*i:4*i+4] += m * room[i] * I
    return M
def rooms(P, E):
    """each part's room: walls times half the distance, a pyramid over each wall"""
    n, d = P.shape; V = np.zeros(n)
    for (a, b), w in E.items(): v = np.linalg.norm(P[b[0]] + np.array(b[1]) - P[a[0]]); V[a[0]] += w * v * v / 2 / d; V[b[0]] += w * v * v / 2 / d
    return V
beat = lambda z: np.sort(-np.log(np.abs(z)))
def main():
    for d, half in ((3, 12), (4, 8)):
        for sd in (1, 2, 3):
            r = np.random.default_rng(sd); A = r.uniform(0, 1, (half, d)); A[:, -1] *= 0.5; B = A.copy(); B[:, -1] = 1 - B[:, -1]; P = np.vstack([A, B]); E, L, miss = net(P); V = rooms(P, E); q = np.array([1.1, 0.7, 0.4])[:d - 1]
            print('%d + 1 directions, %d points, draw %d. The rooms fill the box but for %.0e' % (d - 1, 2 * half, sd, abs(V.sum() - 1)))
            M = law(P, E, 0 * q, 0, V).sum(0); e = np.kron(np.ones(2 * half), np.eye(4)).T; print('   an even wave of all four parts at rest: what is left of the law %.1e (both hands, so neither is shifted)' % np.abs(M @ e).max())
            for m in (0.0, 0.5):
                z = swings(law(P, E, q, m, V)); print('   weight %.1f, a wave of %.1f boxes: %2d waves get across, farthest from a real z above nought %.1e' % (m, 2 * np.pi / np.linalg.norm(q), len(z), (np.abs(z - np.abs(z)) / np.abs(z)).max()))
            for k in (0.2, 0.1, 0.05):
                row = []
                for u in ((1, 0, 0), (1, 1, 1), (2, -1, .5)):
                    u = np.array(u[:d - 1]) / np.linalg.norm(u[:d - 1]); a, b = both(P, E, L, k * u); x = beat(swings(law(P, E, k * u, 0, V)))[:2] / k; row.append((x.mean() / (np.sort(-np.log(abs(b)))[:d - 2] / k).mean() - 1, x[1] - x[0], x.mean()))
                print('   waves of %3.0f boxes: electron\'s pace over light\'s, minus 1, in three directions: %s   (its own pace %s)' % (2 * np.pi / k, ' '.join('%+.1e' % x[0] for x in row), ' '.join('%.6f' % x[2] for x in row)))
            row = []
            for m in (0.2, 0.1, 0.05):
                e0 = beat(swings(law(P, E, 0 * q, m, V)))[:2].mean(); c = [(beat(swings(law(P, E, 0.02 * np.eye(d - 1)[a], m, V)))[:2].mean()**2 - e0**2) / 0.02**2 for a in range(d - 1)]; row.append('%.2f: %.5f, %s' % (m, e0 / m, ' '.join('%.4f' % x for x in c)))
            print('   weight put in: beat at rest over it, and pace squared by direction. ' + '; '.join(row))
            z = swings(law(P, near(P, 1.6 * (2 * half)**(-1 / d)), q, 0, V)); print('   alike links to all within 1.6 spacings instead: farthest from a real z above nought %.1e' % (np.abs(z - np.abs(z)) / np.abs(z)).max(), flush=True)
if __name__ == '__main__': main()
