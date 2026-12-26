"""The foam of alike voxels with 14 walls (Kelvin's; centers on a body-centered net). Walls are the links between voxels, seams the triangles of three links.

Lengths in half edges of the cube: voxels at (even, even, even) and (odd, odd, odd). One voxel fills 4 units of volume. 7 walls (4 six-sided, 3 four-sided) and 12 seams to a voxel; three walls meet at a seam.
"""
from lr_lib import *

HEX = np.array([(1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)]); SQ = np.array([(2, 0, 0), (0, 2, 0), (0, 0, 2)]); STEP = np.vstack([HEX, SQ]); ROOM = 4.; WIDTH = ROOM ** (1 / 3)


class Foam:
    def __init__(self, nx, ny, nz, open_z=False):
        self.box = np.array([2 * nx, 2 * ny, 2 * nz]); self.open_z = open_z; b = self.box
        self.vox = np.array([(x, y, z) for z in range(b[2]) for y in range(z % 2, b[1], 2) for x in range(z % 2, b[0], 2)]); self.index = {tuple(v): i for i, v in enumerate(self.vox)}
        nv = len(self.vox); self.nv = nv; self.nw = 7 * nv; self.ns = 12 * nv
        self.wall_at = np.array([v + STEP[t] / 2 for v in self.vox for t in range(7)]); self.wall_ends = []; self.kind = np.tile(np.arange(7) >= 4, nv).astype(int)      # 0 six-sided, 1 four-sided
        for v in self.vox:
            for t in range(7): self.wall_ends.append((self.index[tuple(v % b)], self.index[tuple((v + STEP[t]) % b)]))
        self.wall_ends = np.array(self.wall_ends); rows, cols, sign, wrap = [], [], [], []; self.seam_at = []; self.seam_vox = []

        def link(p, d):                                                                          # wall from place p in direction d (any sign): number, sign, how often its base is wrapped round the box
            s = 1; c = np.array(d)
            t = np.where((STEP == c).all(1))[0]
            if len(t) == 0: s = -1; p = p + c; c = -c; t = np.where((STEP == c).all(1))[0]
            q = p % b; return self.index[tuple(q)] * 7 + int(t[0]), s, (p - q) // b
        n = 0
        for v in self.vox:
            for i in range(3):
                e = np.eye(3, dtype=int)[i]; j, k = np.eye(3, dtype=int)[(i + 1) % 3], np.eye(3, dtype=int)[(i + 2) % 3]
                for sj in (1, -1):
                    for sk in (1, -1):
                        h = e + sj * j + sk * k
                        for p, d, sg in ((v, h, 1), (v + h, 2 * e - h, 1), (v, 2 * e, -1)):
                            c, s, w = link(p, d); rows.append(n); cols.append(c); sign.append(sg * s); wrap.append(w)
                        self.seam_at.append(v + (h + 2 * e) / 3); self.seam_vox.append([self.index[tuple(x % b)] for x in (v, v + h, v + 2 * e)]); n += 1
        self.rows, self.cols, self.sign, self.wrap = np.array(rows), np.array(cols), np.array(sign, float), np.array(wrap); self.seam_at = np.array(self.seam_at); self.seam_vox = np.array(self.seam_vox)

    def turn(self, k=(0, 0, 0)):                                                                 # the sum of the three links round each seam, for waves of wave vector k (per unit length)
        D = np.zeros((self.ns, self.nw), complex); np.add.at(D, (self.rows, self.cols), self.sign * np.exp(1j * (self.wrap * self.box) @ np.asarray(k, float))); return D

    def grid(self, n):
        n = (n,) * 3 if np.isscalar(n) else n
        return [2 * np.pi * (np.array(m) + .5) / np.array(n) / self.box for m in np.ndindex(*n)]

    def hum(self, lnC, lnL, turns, pushes=False):
        """Zero-point energy of the box (mean over the wave vectors), in hbar times the rate 1/sqrt(LC) of an even wall and seam."""
        c, l = np.exp(-lnC / 2), np.exp(-lnL / 2); e = 0.; pc, pl = np.zeros(self.nw), np.zeros(self.ns)
        for D in turns:
            B = l[:, None] * D * c[None]
            if pushes:
                U, s, Vt = np.linalg.svd(B, full_matrices=False); s0 = np.where(s > 1e-9 * s[0], 1., 0.); W = np.real(np.conj((U * s0) @ Vt) * B); pc += .25 * W.sum(0); pl += .25 * W.sum(1)
            else: s = np.linalg.svd(B, compute_uv=False)
            e += .5 * s.sum()
        n = len(turns); return (e / n, pc / n, pl / n) if pushes else e / n

    def modes(self, k, lnC=None, lnL=None):
        lnC = np.zeros(self.nw) if lnC is None else lnC; lnL = np.zeros(self.ns) if lnL is None else lnL
        D = self.turn(k); B = np.exp(-lnL / 2)[:, None] * D * np.exp(-lnC / 2)[None]; _, s, Vt = np.linalg.svd(B, full_matrices=False); i = np.argsort(s); return s[i], np.conj(Vt[i]).T * np.exp(-lnC / 2)[:, None], D


def light_speed():
    f = Foam(1, 1, 1); k = 1e-3; r = {}
    for name, d in (("along an edge", (0, 0, 1)), ("face diagonal", (1, 1, 0)), ("body diagonal", (1, 1, 1))):
        d = np.array(d) / np.linalg.norm(d); w = f.modes(k * d)[0]; r[name] = [w[2] / k, w[3] / k]                                         # two waves of no rate (one for each voxel), then light's two
    return r
