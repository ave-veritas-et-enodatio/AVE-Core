"""Added after the lines were run. On the foam an even push still leaves walls and seams 6 per cent of the shift apart, however broad the hump. Is that the net's doing? The hum's mixed term between a ripple of the delay and one of the ohms, on the foam and on the cubic net, where walls and seams are each other's mirror image (four seams round a wall, four walls at a seam)."""
from lr_foam_lib import *


class Cubic(Foam):
    """Voxels on a cubic net, spacing 1. 3 walls (links) and 3 seams (squares of four links) to a voxel."""
    def __init__(self, nx, ny, nz):
        b = np.array([nx, ny, nz]); self.box = b; self.vox = np.array([(x, y, z) for z in range(nz) for y in range(ny) for x in range(nx)]); self.index = {tuple(v): i for i, v in enumerate(self.vox)}; e = np.eye(3, dtype=int)
        self.nv = nv = len(self.vox); self.nw = 3 * nv; self.ns = 3 * nv; self.wall_at = np.array([v + e[t] / 2 for v in self.vox for t in range(3)]); self.seam_at = np.array([v + (e[(t + 1) % 3] + e[(t + 2) % 3]) / 2 for v in self.vox for t in range(3)]); rows, cols, sign, wrap = [], [], [], []
        for v in self.vox:
            for t in range(3):
                i, j = (t + 1) % 3, (t + 2) % 3
                for p, d, s in ((v, i, 1), (v + e[i], j, 1), (v + e[j], i, -1), (v, j, -1)): q = p % b; rows.append(3 * self.index[tuple(v)] + t); cols.append(3 * self.index[tuple(q)] + d); sign.append(s); wrap.append((p - q) // b)
        self.rows, self.cols, self.sign, self.wrap = np.array(rows), np.array(cols), np.array(sign, float), np.array(wrap)


def mixed(net, n, a=.02):
    T = [net.turn(k) for k in net.grid(n)]; e0, pc, pl = net.hum(np.zeros(net.nw), np.zeros(net.ns), T, True); q = 2 * np.pi / net.box[2]; cw, cs = np.cos(q * net.wall_at[:, 2]), np.cos(q * net.seam_at[:, 2])

    def E(g, s): lc, ll = (g - s) * cw, (g + s) * cs; return (net.hum(lc, ll, T) + pc @ lc + pl @ ll - e0) / net.nv / (a * a / 2)
    Ag, As, X = E(a, 0) + E(-a, 0), E(0, a) + E(0, -a), (E(a, a) + E(-a, -a) - E(a, -a) - E(-a, a)) / 4
    return {"stiffness of the delay, of the ohms, mixed term, per voxel": [Ag, As, X], "shift of the ohms (ln) for each unit of the delay's shift": -X / As}


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    jobs = {"foam, %d voxel layers" % (2 * M): (Foam, (1, 1, M), (6, 6, 1)) for M in (4, 6, 8, 12)}; jobs.update({"cubic net, %d layers" % M: (Cubic, (1, 1, M), (12, 12, 1)) for M in (8, 16, 24)})
    with ProcessPoolExecutor(4) as ex:
        res = {k: ex.submit(mixed, c(*a), n) for k, (c, a, n) in jobs.items()}; save("cross", {k: v.result() for k, v in res.items()})
