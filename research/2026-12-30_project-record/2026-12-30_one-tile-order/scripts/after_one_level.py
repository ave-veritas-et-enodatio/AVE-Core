"""DOES EACH ELECTRON WAVE HAVE ONE LEVEL, AND A CHANCE ABOVE NOUGHT? Asked by the framings thread (2026-12-30, 20:16Z), which found that on the grid with 24 links it doesn't
(key-framings/worked-again-2026-12-30/electron_on_24_links.py). Here by another road, and then for points strewn at random.
Checked at 21:54 UTC by the audit thread (independent-audit/one-tile-electron-fold-noise-2026-12-30/CHECK.md): the test and the fold hold. THE PRICE PRINTED BELOW IS TOO LOW (it says some 1e8 layers): free waves need 1e9 to 1e11, and
with light's noise folds in time have to be 1.4 to 1.8e17 layers apart. Links of 1.6e-27 m are now 2.1 to 2.4e-27. "Needs a fold" is for links to nearest neighbors only.
Chance: what a source gives at its own mirror image. A net of real waves gives a number above nought there for every mixture of places (the sums below are the lowest and the highest).
A. 24 links, read layer by layer. All links between two layers run slantwise, so all four parts of the wave get across. Then a source gives nothing at its own instant, and that nothing is the
   sum of the chances of all levels: one above nought needs one under nought. What crosses is [A spin(time) + i sum sin k_i spin(i)] / root 2 - r A, with A = sum cos k_i, r the 1 in the step
   rule. It lets half of the wave through only where 2 r^2 A^2 = A^2 - sum sin^2 k_i. No r does that for every wave, so no rule that treats the 24 links alike, with one electron at each place, will do.
B. Points strewn at random with a mirror in time. Links through the mirror are square to it, and (1 - spin along the link) / 2 then lets exactly half through: one wave for each way of spinning.
C. The same with some points ON the mirror: their links run slantwise again.
D. A way to mend 24 links: a FOLD. Every L layers one layer is laid down twice, face to face, and the grid goes on backwards. Links through a fold are square to it.
   Walls from the rooms: 2 through the fold, root 2 / 3 slantwise, in a layer root 2 / 6 on each side, or root 2 / 4 on the side of a fold (two layers one step apart). Measured here, too.
Borrowed: the electron's step rule, and reading a wave's fade as a beat. Lumped, lossless, small signal, free waves, no noise, no force.   python3 after_one_level.py"""
import sys, numpy as np, itertools
sys.dont_write_bytecode = True; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from scipy.spatial import HalfspaceIntersection
from after_mirror import net, swings, size
from after_electron_in_time import law, rooms, G
gt, I, A0 = G[3], np.eye(4), 2**.5 / 3; pairs = list(itertools.combinations(range(3), 2)); H = lambda X: (X + X.conj().T) / 2
def gives(M, n, N=240):
    """what a source gives n repeats later: the mean of z^n / law(z) round the unit circle"""
    return sum(x**n * np.linalg.inv(M[0] / x + M[1] + x * M[2]) for x in np.exp(2j * np.pi * (np.arange(N) + 0.5) / N)) / N
def chance(M, to, back):
    """lowest and highest chance: sinks at the places 'to' one repeat later, sources at their mirror images 'back'"""
    f = lambda p: np.concatenate([np.arange(4 * j, 4 * j + 4) for j in p]); K = gives(M, 1)[np.ix_(f(to), f(back))] @ np.kron(np.eye(len(to)), gt); assert np.abs(K - K.conj().T).max() < 1e-9 * np.abs(K).max(); return np.linalg.eigvalsh(H(K))
def links(k, r):
    sl = [((gt + s * G[i]) / 2**.5, np.exp(1j * s * k[i])) for i in range(3) for s in (1, -1)]; inn = [((s * G[i] + t * G[j]) / 2**.5, np.exp(1j * (s * k[i] + t * k[j]))) for i, j in pairs for s, t in itertools.product((1, -1), repeat=2)]
    return sum((e - r * I) * p for e, p in sl) / 2, sum((-e - r * I) / p for e, p in sl) / 2, sum((e - r * I) * p for e, p in inn) / 2
def dense(k, r=1.0): up, dn, inn = links(k, r); return A0 * np.array([dn, 12 * r * I + inn, up])
def folded(k, L):
    """2 L layers, a fold after each L. Law of one repeat, for the wave k in steps of a layer (a link is root 2)"""
    n = 2 * L; M = np.zeros((3, 4 * n, 4 * n), complex); up, dn, inn = links(k, 1.0); b = lambda j: slice(4 * j, 4 * j + 4)
    for j in range(n):
        f = [j % L == 0, j % L == L - 1]; a = sum(2**.5 / 4 if x else A0 / 2 for x in f); M[1][b(j), b(j)] += a * (6 * I + inn) + sum(1.0 if x else 3 * A0 for x in f) * I
        o, h = (j + 1) // n, b((j + 1) % n); M[1 + o][b(j), h] += (gt - I) if f[1] else A0 * up; M[1 - o][h, b(j)] += (-gt - I) if f[1] else A0 * dn
    return M
def plain(k, L):
    n = 2 * L; M = np.zeros((3, n, n), complex); c = np.cos(k); inn = 4 * (c[0] * c[1] + c[0] * c[2] + c[1] * c[2])
    for j in range(n):
        f = [j % L == 0, j % L == L - 1]; a = sum(2**.5 / 4 if x else A0 / 2 for x in f); w = 2.0 if f[1] else A0 / 2**.5 * 2 * c.sum(); M[1][j, j] += a / 2**.5 * (12 - inn) + sum(2.0 if x else 6 * A0 / 2**.5 for x in f); o = (j + 1) // n; M[1 + o][j, (j + 1) % n] -= w; M[1 - o][(j + 1) % n, j] -= w
    return M
beat = lambda M, T: np.sort(-np.log(np.abs(swings(M))))[0] / T
def main():
    print('A. 24 links, read layer by layer')
    for k in ((1e-3, 0, 0), (0.6, 0.3, 0.1), (1.0, 1.0, 1.0)):
        M = dense(np.array(k)); z = sorted(swings(M), key=lambda x: -abs(x)); row = []
        for x in z[::2]:
            u = 1e-3 * abs(x) * np.exp(2j * np.pi * np.arange(16) / 16); R = sum(np.linalg.inv(M[0] / (x + v) + M[1] + (x + v) * M[2]) * v for v in u) / 16 / x; e = np.linalg.eigvals(R @ gt); row.append(e[np.argmax(abs(e))])
        print('   wave %s: swings a layer %s, cosh of the beat %s, chances %s%s' % (k, ', '.join('%.4f%+.4fi' % (x.real, x.imag) for x in z[::2]), ', '.join('%.4f' % ((x + 1 / x) / 2).real for x in z[::2]), ', '.join('%+.4f' % x.real for x in row) if abs(z[0].imag) < 1e-9 else 'not real', ', sum %.0e' % abs(sum(row)) if abs(z[0].imag) < 1e-9 else ''))
    rng = np.random.default_rng(5); W = rng.uniform(-np.pi, np.pi, (2000, 3))
    for r in (1.0, 0.8, 2**-.5, 0.6):
        s = [swings(dense(k, r)) for k in W]; two = sum(len(z) == 4 and abs(z.imag).max() < 1e-9 for z in s); one = sum(len(z) == 2 for z in s); print('   the 1 in the step rule set to %.3f, 2,000 waves of all lengths: %d have two real levels, %d have none, %d have just one' % (r, two, len(W) - two - one, one))
    def draw(d, half, on, sd):
        r = np.random.default_rng(sd); A = r.uniform(0, 1, (half, d)); A[:, -1] *= 0.5; B = A.copy(); B[:, -1] = 1 - B[:, -1]; C = r.uniform(0, 1, (on, d)); C[:, -1] = 0; P = np.vstack([A, B, C]); E, L, miss = net(P); return P, E, rooms(P, E), r
    for on, name in ((0, 'B. points strewn at random, none on a mirror (chances with weight 0 and 0.5)'), (2, 'C. the same with two points on the mirror')):
        print(name)
        for d, half in ((3, 12), (4, 8)):
            for sd in (1, 2, 3):
                P, E, V, r = draw(d, half, on, sd); to = np.arange(2 * half); back = np.r_[np.arange(half, 2 * half), np.arange(half)]; x = [sum(1 for (a, b), w in E.items() if w > 1e-11 and b[1][-1] == s and abs(P[a[0]][-1] + P[b[0]][-1] + s - 1 - s) < 1e-12 and a[0] % half == b[0] % half and not any(b[1][:-1])) for s in (1, 0)]
                Q = [np.array([1.1, 0.7, 0.4])[:d - 1]] + [r.uniform(-np.pi, np.pi, d - 1) for _ in range(3)]; z = [swings(law(P, E, q, 0.0, V)) for q in Q]; w = [chance(law(P, E, q, m, V), to, back) for q in Q for m in (0.0, 0.5)]
                print('   %d + 1 directions, draw %d: %slevels of four waves %s, farthest from a real swing above nought %.0e, lowest chance over highest %+.0e' % (d - 1, sd, '' if on else 'links through the two mirrors %d and %d, ' % tuple(x), ' '.join(str(len(y)) for y in z), max((np.abs(y - np.abs(y)) / np.abs(y)).max() for y in z), min(y.min() / y.max() for y in w)), flush=True)
    print('D. 24 links with a fold after every L layers, 100 waves of all lengths for each L')
    e4 = np.eye(4); near = [s * e4[i] + t * e4[j] for i, j in pairs for s, t in itertools.product((1, -1), repeat=2)] + [e4[3] + s * e4[i] for i in range(3) for s in (1, -1)] + [-e4[3]] + [2 * s * e4[i] for i in range(3) for s in (1, -1)] + [2 * e4[3]]      # a part next to a fold and all its neighbors
    corner = HalfspaceIntersection(np.array([np.r_[v, -v @ v / 2] for v in near]), np.array([0, 0, 0, 0.05])).intersections; wall = [size(np.unique(np.round(corner[np.abs(corner @ v - v @ v / 2) < 1e-9], 9), axis=0), 3) if (np.abs(corner @ v - v @ v / 2) < 1e-9).sum() > 3 else 0.0 for v in near]
    print('   walls of a room next to a fold: in the layer %.4f (root 2 x 5/12 = %.4f), slantwise %.4f (%.4f), through the fold %.4f, any other %.0e' % (max(wall[:12]), 2**.5 * 5 / 12, max(wall[12:18]), A0, wall[18], max(wall[19:])))
    for L in (1, 2, 3, 4, 6, 12):
        n = 2 * L; T = 2.0 * L; to = np.arange(n); m = []; far = 0.0
        for k in W[:100]:
            M = folded(k, L); w = chance(M, to, to[::-1]); m.append(((w > 1e-9 * w.max()).sum(), w.min() / w.max())); z = swings(M); far = max(far, (np.abs(z - np.abs(z)) / np.abs(z)).max() if len(z) else 0)
        u = [np.array(v) / np.linalg.norm(v) for v in ((1, 0, 0), (1, 1, 0), (1, 1, 1))]; e = [(beat(folded(0.1 * v, L), T) / 0.1 - 1) * L / 0.02 for v in u]; p = [(beat(plain(0.1 * v, L), T) / 0.1 - 1) * L / 0.02 for v in u]
        print('   L = %2d: levels for each wave %s, lowest chance over highest %+.0e, farthest from a real swing above nought %.0e. Pace less 1, times L, over (wave x link)^2: electron %s, plain wave %s' % (L, sorted(set(int(x[0]) for x in m)), min(x[1] for x in m), far, ' '.join('%+.3f' % x for x in e), ' '.join('%+.3f' % x for x in p)), flush=True)
    c, l, link = max(-x for x in e), max(-x for x in p), 1.6e-27; k = 3.05e15 / 1.97327e-7; L0, L1 = (link / 2.0e-31)**2, (c / 4 - l) * (k * link)**2 / (2 * (0.511e6 / 3.05e15)**2)
    print('   So a fold shows a state of rest by the 2nd power again, divided by L. Links of 1.6e-27 m then need folds at least %.0e layers apart if the Crab\'s 2.0e-31 m for 8 links is scaled up by root L,' % L0)
    print('   and %.0e if light of 3.05e15 eV mustn\'t break up into an electron and its opposite (the plain wave stands in for light). %.0e to %.0e s. A rough estimate.' % (L1, L0 * link / 2**.5 / 2.998e8, L1 * link / 2**.5 / 2.998e8))
    print('   At 1e-31 m, if the hardest cosmic ray was iron (8 links: 0.1 to 0.9 Planck lengths): %.0e to %.0e layers apart.' % ((1e-31 / (0.9 * 1.616e-35))**2, (1e-31 / (0.1 * 1.616e-35))**2))
    print('Energy: free waves without force, nothing in or out. A level with a chance under nought would be a wave out of nothing with no payer. B and D have none, A and C have.')
if __name__ == '__main__': main()
