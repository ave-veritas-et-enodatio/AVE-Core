"""Added after the lines were run. Do least action and least reflection at least rest at the same place?

Ohms that are free and cost nothing: least action is at rest where, in every cell, the seam holds as much energy as the wall. Going back from the far end cell by cell that is a quadratic for e^s, with one positive root if the cell's delay times the rate is below 1. (a) Is the even line the only place of rest? (b) Which way does it tip there, for light that is sent in and for the hum? A zigzag of the ohms, wall by wall, is taken through both.
"""
from lr_lib import *


def rest(w, n_cell, start=None):
    """All sets of ohms at which nothing pushes in any cell: list of (s of the cells, share sent back). The wave leaves to the right into an even line."""
    k = 2 * math.asin(w / 2); h = np.exp(.5j * k); found = []

    def back(j, V, I, s):
        if j < 0:
            a = (I + V * h) / (2 * math.cos(k / 2)); found.append((s[::-1], abs((V - a) / a) ** 2)); return
        nd = n_cell[j]; A, B, D = (1 - (w * nd) ** 2) * abs(I) ** 2, 2 * w * nd * np.imag(np.conj(V) * I), -abs(V) ** 2   # A x^2 - B x + D = 0 from |V - i w n x I|^2 = x^2 |I|^2
        for x in np.roots([A, -B, D]):
            if abs(x.imag) < 1e-9 and x.real > 1e-9:
                x = x.real; U = V - 1j * w * nd * x * I; back(j - 1, U, I - 1j * w * nd / x * U, s + [math.log(x)])
    back(len(n_cell) - 1, 1. + 0j, np.exp(.5j * k) - 1j * w, []); return found


def tip(N=120, m=2):
    """Zigzag of the ohms, +s and -s from cell to cell, on a ring: what it does to the energy of one long wave and to the hum, in share of each one's own."""
    out = []; z = np.where(np.arange(N) % 2 == 0, 1., -1.); e0 = hum(np.zeros(N), np.zeros(N)); w0 = 2 * math.sin(math.pi * m / N)
    for s in np.linspace(-.3, .3, 25):
        r = np.sort(rates(-s * z, s * z)); w = r[2 * m - 1:2 * m + 1].mean(); out.append([s, w / w0 - 1, .5 * r.sum() / e0 - 1])
    return out


if __name__ == "__main__":
    rng = np.random.default_rng(3); res = {}
    for w in (.05, .3, .9): r = rest(w, np.ones(12)); res["12 even delays, rate %.2f: places of rest, largest ohms error, share sent back" % w] = [len(r), max(float(np.abs(x[0]).max()) for x in r), max(x[1] for x in r)]
    for w in (.05, .3):
        n = np.exp(.2 * np.sin(np.arange(12) / 12 * 2 * np.pi)); r = rest(w, n); res["12 uneven delays (20 per cent), rate %.2f: places of rest, largest ohms error, share sent back" % w] = [len(r), max(float(np.abs(x[0]).max()) for x in r), max(x[1] for x in r)]
    res["zigzag of the ohms: s, change of a long wave's energy, change of the hum (shares of their own)"] = tip()
    K = (np.arange(4000) + .5) / 4000 * 2 * np.pi; two = lambda s: np.sqrt(2 + 2 * np.cosh(2 * s) + 4 * abs(np.sin(K / 2))).mean()   # sum of the two rates of a pair of cells, from a table two by two
    res["by a closed form at s = 0.3: long wave 1/cosh(s) - 1, hum"] = [1 / math.cosh(.3) - 1, two(.3) / two(0.) - 1]
    save("balance", res)
