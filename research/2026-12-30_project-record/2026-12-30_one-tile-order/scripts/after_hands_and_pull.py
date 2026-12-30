"""TWO POINTS OF THE INDEPENDENT CHECK, run again with my own programs (2026-12-30, 22:10 UTC; the check: independent-audit/one-tile-electron-fold-noise-2026-12-30/CHECK.md, "what falls" 3 and 5).
1. An electron on points strewn at random, with a mirror in time. A wave has two hands (spin along its way or against it). Their mean miss of light's pace falls with the square of the wave's
   length. Does the gap between them do so, too? after_electron_in_time.py worked it out and didn't print it.
2. The pull (pace squared = 1 + p x weight x spacing, after_pull.py): does it fade with the room or with the stretch of time that repeats?
And four numbers by hand, for the page: hard light on plain rows breaking up into an electron and its opposite, the same on a folded grid, the cap on light splitting into three, light's noise.
Free waves, lumped, lossless, small signal. Borrowed: the step rule, a fade read as a beat, one ruler for time.   python3 after_hands_and_pull.py"""
import sys, numpy as np, itertools, time
sys.dont_write_bytecode = True; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from after_mirror import net, swings, size
from after_electron_in_time import law, rooms, beat, G
from scipy.spatial import Voronoi
def net2(P, B):
    """links of the points P in a box with sides B that repeats all ways, wall over distance"""
    n, d = P.shape; S = np.array(list(itertools.product((-1, 0, 1), repeat=d))); Q = (P[None] + (S * B)[:, None]).reshape(-1, d); Vo = Voronoi(Q); C = Vo.vertices; E = {}
    nm = [(p % n, tuple(int(x) for x in S[p // n])) for p in range(len(Q))]; key = lambda p: (nm[p][1][-1], nm[p][0], nm[p][1])
    for (a, b), v in zip(Vo.ridge_points, Vo.ridge_vertices):
        a, b = sorted((a, b), key=key)
        if nm[a][1] == (0,) * d and -1 not in v and (s := size(C[list(v)], d - 1)) > 1e-12: E[(nm[a], nm[b])] = s / np.linalg.norm(Q[a] - Q[b])
    return E
def law2(P, B, E, q, m):
    n, d = P.shape; M = np.zeros((3, 4 * n, 4 * n), complex); I = np.eye(4); g = G[:d - 1] + [G[3]]; room = np.zeros(n)
    for (a, b), w in E.items():
        i, j = a[0], b[0]; v = P[j] + np.array(b[1]) * B - P[i]; r = np.linalg.norm(v); A = w * r; s = sum(x * y for x, y in zip(v / r, g)); ph = np.exp(1j * np.dot(q, np.array(b[1][:-1]) * B[:-1])); t = b[1][-1]
        M[1 + t][4*i:4*i+4, 4*j:4*j+4] += A / 2 * (s - I) * ph; M[1 - t][4*j:4*j+4, 4*i:4*i+4] += A / 2 * (-s - I) / ph
        for x in (i, j): M[1][4*x:4*x+4, 4*x:4*x+4] += A / 2 * I; room[x] += w * r * r / 2 / d
    for i in range(n): M[1][4*i:4*i+4, 4*i:4*i+4] += m * room[i] * I
    return M
def beats(M, T): return np.sort(-np.log(np.abs(swings(M))))[:2] / T
def main():
    print('1. 3 + 1 directions, 16 points, mean of three directions. Gap = half of the difference between the hands, both as a share of the pace')
    for sd in (1, 2, 3):
        r = np.random.default_rng(sd); A = r.uniform(0, 1, (8, 4)); A[:, -1] *= 0.5; B = A.copy(); B[:, -1] = 1 - B[:, -1]; P = np.vstack([A, B]); E, L, miss = net(P); V = rooms(P, E); row = []
        for k in (0.2, 0.1, 0.05, 0.025):
            w = [beat(swings(law(P, E, k * np.array(u) / np.linalg.norm(u), 0, V)))[:2] / k for u in ((1, 0, 0), (1, 1, 1), (2, -1, .5))]; row.append((np.mean([(x[1] - x[0]) / 2 for x in w]), np.mean([x.mean() - 1 for x in w])))
        g = row[-1][0] / (0.025 * 16**-0.25); print('   draw %d: ' % sd + '; '.join('%d boxes long: gap %.1e, mean miss %.1e' % (round(2 * np.pi / k), a, b) for k, (a, b) in zip((0.2, 0.1, 0.05, 0.025), row)) + '. At 2.3e15 eV and 1e-31 m a gap of %.1e' % (g * 2.3e15 / 1.97327e-7 * 1e-31), flush=True)
    print('2. 2 + 1 directions, one part in each unit of room, eight draws (fewer for the largest)')
    for nx, nt in ((3, 2), (3, 3), (3, 4), (3, 6), (3, 8), (2, 4), (4, 4), (5, 4)):
        out = []; t0 = time.time()
        for sd in range(1, 9):
            r = np.random.default_rng(sd + 100); half = nx * nx * nt // 2; B = np.array([nx, nx, nt], float); A = r.uniform(0, 1, (half, 3)) * B; A[:, -1] *= 0.5; C = A.copy(); C[:, -1] = nt - C[:, -1]; P = np.vstack([A, C]); E = net2(P, B); m = k = 0.01
            e0 = beats(law2(P, B, E, np.zeros(2), m), nt).mean(); out += [((beats(law2(P, B, E, k * np.eye(2)[a], m), nt).mean()**2 - e0**2) / k**2 - 1) / m for a in (0, 1)]
            if time.time() - t0 > 20: break
        print('   room %d x %d, stretch of time %d: p = %.2f +- %.2f, p x stretch = %.2f' % (nx, nx, nt, np.mean(out), np.std(out) / np.sqrt(len(out)), np.mean(out) * nt), flush=True)
    print('3. By hand'); K = 3.05e15 / 1.97327e-7; mk = 0.511e6 / 3.05e15; y = np.linspace(1e-4, 0.25, 20001)                                                          # y = x (1 - x), x the share of one of the two
    # light's miss -a (k l)^2, the electron's -c (k l)^2: room for a pair if c (1 - 3 y) - a > (m/k)^2 / (2 y (k l)^2)
    pair = lambda a, c: 1 / np.sqrt(max(2 * y * (c * (1 - 3 * y) - a))) * mk / K
    for n, S4 in (('an edge', 1.0), ('a face', 0.5), ('the body', 1 / 3)): print('   8 links along %-8s: light misses by %.4f, the plainest electron by %.4f (k link)^2. Light of 3.05e15 eV breaks up above %.1e m' % (n, (1 + S4) / 24, (1 + S4) / 6, pair((1 + S4) / 24, (1 + S4) / 6)))
    f = lambda l: (l / pair(0.033, 0.261))**2; print('   24 links with folds in time, body\'s diagonal (light 0.033/L by the check, the electron 0.261/L): at least %.0e layers at 1.6e-27 m and %.0e at 2.1e-27 m, by the same test' % (f(1.6e-27), f(2.1e-27)))
    eB = lambda mG: mG * 1e-3 * 5.92e-3; eta = lambda mG, w: (0.408 * eB(mG) / (0.511e6**2 * w))**2; g = lambda mG, w, l: 3 * 0.25 * (l / 1.97327e-7)**2 / eta(mG, w)
    print('   The Crab\'s glow at 1e8 eV from electrons that lag by 0.25/L (k link)^2: %.0e layers in a field of 0.6 mG, %.0e in 0.11 mG, at 1.6e-27 m. If a third of that beat is enough: %.0e and %.0e' % (g(.6, 1e8, 1.6e-27), g(.11, 1e8, 1.6e-27), g(.6, 1e8 / 3, 1.6e-27), g(.11, 1e8 / 3, 1.6e-27)))
    cap = 17 / (2**7 * 3**6 * 5**3 * np.pi**3) / 137.036**4; print('   Light into three: a carrier with weight falls apart at 17 a^4 / (2^7 3^6 5^3 pi^3) = %.3e (0807.3279). 5e-14 in print for light that runs ahead is %.0f times more. With 4.4e-17 instead 1.6e-27 m becomes %.2e' % (cap, 5e-14 / cap, 1.6e-27 * (5e-14 / 4.42e-17)**0.05))
    n = 96; c = np.cos(2 * np.pi * (np.arange(n) + 0.5) / n); s = 3 - c[:, None, None] - c[None, :, None] - c[None, None, :]; J = 3.16153e-26 / 1e-31
    print('   Light\'s noise in a cube of 1e-31 m: %.0f J with a clock that runs, %.0f J with a step in time like a step in space' % (np.sqrt(2 * s).mean() * J, np.arccosh(1 + s).mean() * J))
    print('   Noise on the electron\'s weight, plain rows: 51.43 / (16 pi^2) x 4 pi / 137 = %.4f of a step (the number is in textbooks), %.1e electron weights at 1e-31 m' % (51.43 / (16 * np.pi**2) * 4 * np.pi / 137.036, 51.43 / (16 * np.pi**2) * 4 * np.pi / 137.036 * 1.97327e-7 / 1e-31 / 0.511e6))
    print('Energy: free waves, nothing in or out. Light\'s noise is paid by nobody.')
if __name__ == '__main__': main()
