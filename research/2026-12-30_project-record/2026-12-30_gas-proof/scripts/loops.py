"""S6. Loops. On a net a wave of light needs a closed loop of links (the coil sits round it). How many loops are there that aren't sums of others?
An engineer counts them as mesh currents: links - parts (+1 for a finite piece). In the gas proof the same count is the number of repeat meetings."""
import numpy as np
rng = np.random.default_rng(1)
def rank(parts, links):
    """links: (i, j, shift). The part of the voltages that only relabels phases has as many patterns as parts, for a wave in general direction."""
    k = rng.random(3)*2*np.pi; D = np.zeros((len(links), parts), complex)
    for l, (i, j, s) in enumerate(links): D[l, i] -= 1; D[l, j] += np.exp(1j*np.dot(k, s))
    return np.linalg.matrix_rank(D)
o = (0, 0, 0); X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
nets = {"cubes, 6 neighbors": (1, [(0, 0, X), (0, 0, Y), (0, 0, Z)]),
        "diamond, 4 neighbors": (2, [(0, 1, o), (0, 1, X), (0, 1, Y), (0, 1, Z)]),
        "srs, 3 neighbors": (4, [(0, 1, o), (0, 2, o), (0, 3, o), (1, 2, X), (2, 3, Y), (3, 1, Z)]),
        "body-centered, 8 neighbors": (1, [(0, 0, X), (0, 0, Y), (0, 0, Z), (0, 0, (1, 1, 1))]),
        "Kelvin's foam, 14 walls": (1, [(0, 0, X), (0, 0, Y), (0, 0, Z), (0, 0, (1, 1, 1)), (0, 0, (1, 1, 0)), (0, 0, (0, 1, 1)), (0, 0, (1, 0, 1))]),
        "closest packing, 12 neighbors": (1, [(0, 0, X), (0, 0, Y), (0, 0, Z), (0, 0, (1, -1, 0)), (0, 0, (0, 1, -1)), (0, 0, (1, 0, -1))])}
print("%-32s parts  links  waves = links - rank   per part" % "net, smallest cell")
for nm, (p, L) in nets.items(): r = rank(p, L); print("%-32s %4d %6d %10d %16.1f" % (nm, p, len(L), len(L) - r, (len(L) - r)/p))
print("a tree (no closed loop): links = parts - 1, waves 0")
