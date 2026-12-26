"""Does an end keep its half unit of turning if a crossing turns every half at the walls that come before it once fully round (the reading of section 9CL, written as a full turn)? The end then excludes its like. A turn of the
voxel moves its walls, so the order in which they are read has to be restored: a minus for every two lit walls whose order the turn has reversed. Checked for all 2^14 ways to light the walls of Kelvin's voxel: four quarter
turns bring that sign back to plus, and two half turns about axes at right angles give the same sign in either order. So the sign of the order is a plain table of the turns, and the minus of an odd number of half units stays.
Use: ht_order.py"""
import itertools
import numpy as np
P = np.array([p for p in itertools.product((-1, 0, 1), repeat=3) if sum(map(abs, p)) in (1, 3)])          # the 14 walls: six squares, eight hexagons, in some fixed order
def moved(R): return [int(np.where((P == R@p).all(1))[0][0]) for p in P]
def sign(m, lit):                                                                                       # the order restored after the walls have moved: -1 for each reversed pair of lit walls
    to = [m[i] for i in lit]; return (-1)**sum(a > b for a, b in itertools.combinations(to, 2)), tuple(sorted(to))
if __name__ == '__main__':
    quarter = moved(np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]])); hx = moved(np.diag([1, -1, -1])); hy = moved(np.diag([-1, 1, -1])); bad4 = badxy = same = n = 0
    for bits in range(2**14):
        lit = tuple(i for i in range(14) if bits >> i & 1); s, l = 1, lit; n += 1
        for _ in range(4): t, l = sign(quarter, l); s *= t
        bad4 += s != 1 or l != lit; a, l1 = sign(hx, lit); b, l1 = sign(hy, l1); c, l2 = sign(hy, lit); d, l2 = sign(hx, l2); badxy += a*b != c*d or l1 != l2
    s = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]])]; flip = np.abs(s[0]@s[1]+s[1]@s[0]).max()
    print('%d ways to light 14 walls: four quarter turns do not come home with plus in %d, half turns about two axes at right angles differ by their order in %d' % (n, bad4, badxy))
    print('for one half unit the two half turns differ by a minus, to %.0e. So an odd number of halves keeps its minus: the end has half a unit and excludes' % flip)
