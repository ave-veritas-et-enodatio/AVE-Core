"""Does an order without repeats get rid of the electron's unwanted twin?
A lone half (two-part wave) hopping between parts by the plain rule: from part a to part b with strength (wall area) x
(spin along the line to b), divided by the root of the two rooms. An even wave is then an exact solution with no beat on
every net (the walls of a cell add up to nothing). Count how many more slow waves there are than the one we asked for:
the number of states below a small energy, over the number one light half would have there.
Also exact: on a net whose loops all have an even number of links, flipping the sign from each part to the next turns the
rule into minus itself, so each half comes with a twin of the other hand, repeats or not."""
import sys, json, numpy as np; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from nets3d import *
SX = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
def rooms(net):
    v = np.zeros(net.n); d = np.linalg.norm(net.vec, axis=1); w = net.C * d * d / 6; np.add.at(v, net.tail, w); np.add.at(v, net.head, w); return v
def energies(net, k, box, room):
    d = np.linalg.norm(net.vec, axis=1); A = net.C * d; n = net.vec / d[:, None]; H = np.zeros((2 * net.n, 2 * net.n), complex); ph = np.exp(1j * (net.shift * box) @ k)
    h = -0.5j * A[:, None, None] * np.einsum('li,iab->lab', n, SX) / np.sqrt(room[net.tail] * room[net.head])[:, None, None]
    for l in range(len(d)):
        a, b = net.tail[l], net.head[l]; H[2*a:2*a+2, 2*b:2*b+2] += h[l] * ph[l]; H[2*b:2*b+2, 2*a:2*a+2] += h[l].conj().T * ph[l].conj()
    return np.linalg.eigvalsh(H)
def species(net, m, E, box=None):
    """states with |energy| < E over the whole zone, over those of one light half: V k^3/(6 pi^2) x 2"""
    b = Bench(net, box=box); room = rooms(net); g = (np.arange(m) + 0.5) / m * 2 * np.pi; r = np.random.default_rng(0); cnt = np.zeros(len(E)); q = 0
    for x in g:
        for y in g:
            for z in g:
                e = np.abs(energies(net, (np.array([x, y, z]) + r.uniform(-.5, .5, 3) * 2 * np.pi / m) / b.box, b.box, room)); cnt += [(e < t).sum() for t in E]; q += 1
    s = b.s; return cnt / q / (2 * b.vol * np.array(E)**3 / (6 * np.pi**2)), s
if __name__ == '__main__':
    out = {}
    def go(nm, net, m, box=None):
        s = (net.volume / net.n)**(1/3); E = np.array([0.3, 0.45, 0.6]) / s; c, _ = species(net, m, E, box); k0 = np.abs(energies(net, np.zeros(3), Bench(net, box=box).box, rooms(net))); out[nm] = c.tolist()
        print(f'{nm:34s} still states at zero: {(k0 < 1e-6).sum()}   light halves found below 0.3, 0.45, 0.6 /s:', c.round(2), flush=True)
    go('cubes', N.cubes(), 40)
    go("Kelvin's cells", crystal([(0, 0, 0), (.5, .5, .5)], 1, 'x'), 22) if False else go("Kelvin's cells", crystal([(0, 0, 0), (.5, .5, .5)], 2, 'x'), 10)
    X, w, box, S = approximant(((1, 1),) * 3); go('icosahedral, two bricks 1/1', from_points(X, box[0], 'x'), 7)
    X, w, box, S = approximant(((2, 1),) * 3); go('icosahedral, two bricks 2/1', from_points(X, box[0], 'x'), 4)
    go('foam 64', N.foam(64, 1), 5); go('evened foam 64', N.foam(64, 1, even=3), 5)
    json.dump(out, open('/tmp/work/out/twin.json', 'w'), indent=1)
