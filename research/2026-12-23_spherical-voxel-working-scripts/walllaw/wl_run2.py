"""Q2526, the way round: Kelvin's foam drawn along an edge of its cube is the twelve-walled foam at 1.26; from there drawn along that foam's own corner line.
And what stands on the straight way, near exactly stacked cubes (drawn by 1.587 along the corner line). Light with whole lines."""
from wl_run import *


def edge(f, hair=1e-5, k=6):
    """drawn along an edge of the cube, one voxel to a box"""
    a, c = 2 ** (1 / 3) / np.sqrt(f), 2 ** (1 / 3) * f
    L = np.array([[a, 0, 0], [0, a, 0], [a / 2, a / 2, c / 2]]) @ (np.eye(3) + hair * HAIR); L = L / abs(np.linalg.det(L)) ** (1 / 3)
    F = hd.Foam(np.zeros((1, 3)), np.zeros(1), L, rng=(3, 3, 4)); return F.A.sum(), F.le.sum(), F.lightw(hd.grid(k, L), tol=1e-8), F.m


if __name__ == '__main__':
    out = []; one = edge(1.); law = lambda A, le, a, l: N0 * (a * (A / A1 - 1) + l * (le / L1 - 1))
    say(out, 'along the edge:  f     walls   seams   noise | seams push (0, 2, -3, 0)  walls push (3, -4, 0, 0)')
    top = [0, 0]
    for f in np.r_[np.linspace(1, 1.2, 9), np.arange(1.205, 1.2599, .005), 1.2599, 1.27]:
        A, le, n, m = edge(f); c = [law(A, le, 2, -3) + n - one[2], law(A, le, -4, 0) + n - one[2]]
        if f < 1.26: top = [max(t, x) for t, x in zip(top, c)]
        say(out, '%19.4f %8.4f %7.4f %7.3f | %8.2f %24.2f' % (f, A, le, n, *c))
    say(out, 'rim on the way to the twelve-walled foam: %.2f and %.2f beats a voxel' % tuple(top))
    say(out, 'from there, drawn along its own corner line (f counted from Kelvin\'s foam, 2.5198 is the twelve-walled one):')
    g = []
    for f in np.geomspace(2.5198, 8, 14):
        A, le, n, m = shape(f); g.append(law(A, le, 2, -3) + n - one[2]); say(out, '%19.4f %8.4f %7.4f %7.3f | %8.2f' % (f, A, le, n, g[-1]))
    say(out, 'second rim %.2f beats over the twelve-walled foam' % (max(g) - g[0]))
    say(out, 'near stacked cubes, along the corner line:', *['f %.3f: %.1f' % (f, shape(f)[2]) for f in (1.4, 1.5, 1.55, 1.57, 1.58, 1.586, 1.5874, 1.589, 1.6, 1.62, 1.7)], 'beats of noise; the exact cubes alone', '%.3f' % (np.mean([np.sqrt(4 * sum(np.sin(np.array(q) / 2) ** 2)) for q in itertools.product((np.arange(24) + .5) * np.pi / 12, repeat=3)])))
    keep(out, 'wl_run2.txt')
