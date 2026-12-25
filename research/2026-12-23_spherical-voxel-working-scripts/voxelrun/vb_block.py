"""The block itself: which voxel meets which, the cloud and the light put into it, and the stepper around vb_step.c."""
import ctypes as ct
import subprocess
import tempfile
from vb_lib import *

I64, PD, PI = ct.c_int64, ct.POINTER(ct.c_double), ct.POINTER(ct.c_int32)


def compiled():
    so = os.path.join(tempfile.mkdtemp(), 'vb_step.so')
    subprocess.run(['gcc', '-O3', '-march=native', '-ffast-math', '-fopenmp', '-shared', '-fPIC', '-o', so, os.path.join(HERE, 'vb_step.c')], check=True)
    return ct.CDLL(so)


LIB = compiled()
d_ = lambda x: x.ctypes.data_as(PD)
i_ = lambda x: x.ctypes.data_as(PI)


class Block:
    """cells: cubes of eight voxels along x, y, z; the block closes on itself in all three"""

    def __init__(self, cells):
        self.cells = tuple(cells)
        cx, cy, cz = np.meshgrid(*[np.arange(q) for q in cells], indexing='ij')
        base = np.array([[0, 0, 0], [0, 2, 2], [2, 0, 2], [2, 2, 0]])
        r = (np.stack([cx, cy, cz], -1).reshape(-1, 1, 3) * 4 + base).reshape(-1, 3)          # A voxels, in units of 1/sqrt3
        self.N, self.r, self.L = len(r), r, 4 * np.array(cells)
        look = np.full(tuple(self.L // 2), -1, np.int32)
        look[tuple((r // 2).T)] = np.arange(self.N)
        at = lambda q: look[tuple(((q % self.L) // 2).T)]
        self.nb = np.stack([at(r + INT4[j] - 1) for j in range(4)]).astype(np.int32)           # B voxel q sits at r[q] + (1, 1, 1)
        self.sh = np.stack([at(r + INT4[u] - INT4[v]) for u in range(4) for v in range(4)]).astype(np.int32)
        assert (self.nb >= 0).all() and (self.sh >= 0).all()
        self.len = self.L / np.sqrt(3)                                                          # sides in contacts
        self.xa, self.xb = r / np.sqrt(3), (r + 1) / np.sqrt(3)

    # -------------------------------------------------------------- waves
    def waves(self, M, psi, r0):
        """sum over plane waves with wave numbers 2 pi M / side: for A and for B voxels, [port, spin, re/im, voxel]"""
        out = []
        k = 2 * np.pi * M / self.len
        for half_, off in ((0, 0), (1, 1)):
            w = np.zeros((8, self.N // 4, 4), complex)
            for b, base in enumerate(np.array([[0, 0, 0], [0, 2, 2], [2, 0, 2], [2, 2, 0]]) + off):
                g = np.zeros((8,) + self.cells, complex)
                ph = np.exp(1j * k @ (base / np.sqrt(3) - r0))
                np.add.at(g, (slice(None),) + tuple((M % self.cells).T), (psi[:, 8 * half_:8 * half_ + 8] * ph[:, None]).T)
                w[:, :, b] = (np.fft.ifftn(g, axes=(1, 2, 3)) * np.prod(self.cells)).reshape(8, -1)
            w = w.reshape(8, self.N)
            out.append(np.ascontiguousarray(np.stack([w.real, w.imag], 1).reshape(16, self.N)))
        n = sum((q ** 2).sum() for q in out)
        return [q / np.sqrt(n) for q in out]

    # -------------------------------------------------------------- fields at rest
    def out_of(self, F):
        """sum of the four contacts' fields, outward: at A and at B"""
        a = F.sum(0)
        b = np.zeros(self.N)
        for j in range(4):
            b[self.nb[j]] -= F[j]
        return a, b

    def slope_of(self, fa, fb):
        return np.stack([fa - fb[self.nb[j]] for j in range(4)])

    def spread(self, f):
        """values on A voxels (or on what is counted by them) as sums of plane waves"""
        g = np.zeros(tuple(self.L // 2))
        g[tuple((self.r // 2).T)] = f
        return np.fft.rfftn(g)

    def gather(self, F):
        return np.fft.irfftn(F, s=tuple(self.L // 2), axes=(0, 1, 2))[tuple((self.r // 2).T)]

    def wave_numbers(self):
        q = [2 * np.pi * np.fft.fftfreq(m) for m in self.L // 2]
        q[2] = q[2][:self.L[2] // 4 + 1]
        return np.stack(np.meshgrid(*q, indexing='ij'), -1)                                     # for one step of 2/sqrt3 along each side

    def levels_from(self, ra, rb):
        """the two level maps whose slopes flow out of the voxels as told: 4 f_A - sum of the four f_B = ra, and the same for B"""
        k = self.wave_numbers()
        h = sum(np.exp(1j * k @ ((INT4[j] - 1) // 2)) for j in range(4))
        A, B = self.spread(ra), self.spread(rb)
        det = 16 - abs(h) ** 2
        flat = det < 1e-9
        det[flat] = 1
        fa, fb = (4 * A + h * B) / det, (np.conj(h) * A + 4 * B) / det
        fa[flat] = (A - B)[flat] / 16; fb[flat] = -fa[flat]                                     # even over the whole block: only A against B counts
        return self.gather(fa), self.gather(fb)

    def coulomb(self, na, nb, g):
        """the field of the charge as it stands: nothing in it goes round"""
        m = (na.sum() + nb.sum()) / (2 * self.N)
        return self.slope_of(*self.levels_from(g * (na - m), g * (nb - m)))

    def rings(self, th):
        R = np.zeros((4, self.N))
        for m, (p, q, s) in enumerate([(1, 2, 3), (0, 2, 3), (0, 1, 3), (0, 1, 2)]):
            i1, i2 = self.sh[4 * p + q], self.sh[4 * s + q]
            R[m] = th[p] - th[s] + th[s][i1] - th[q][i1] + th[q][i2] - th[p][i2]
        return R

    def rings_back(self, R):
        f = np.zeros((4, self.N))
        for m, (p, q, s) in enumerate([(1, 2, 3), (0, 2, 3), (0, 1, 3), (0, 1, 2)]):
            i1, i2 = self.sh[4 * p + q], self.sh[4 * s + q]
            f[p] += R[m]; f[s] -= R[m]
            f[s][i1] += R[m]; f[q][i1] -= R[m]                                                 # each voxel is met once, so this adds up rightly
            f[q][i2] += R[m]; f[p][i2] -= R[m]
        return f

    def magnet(self, J, kr, g):
        """the steady field of a steady current: kr K'K th = g J, for the part of J that comes from nowhere and ends nowhere.
        On a wave K'K is one number for both of light's waves: 4 (3 - cos a cos b - cos b cos c - cos c cos a)"""
        Jt = J - self.slope_of(*self.levels_from(*self.out_of(J)))
        c = np.cos(self.wave_numbers())
        lam = 4 * (3 - c[..., 0] * c[..., 1] - c[..., 1] * c[..., 2] - c[..., 2] * c[..., 0])
        flat = lam < 1e-9
        lam[flat] = 1
        out = []
        for j in range(4):
            x = self.spread(Jt[j]) / lam
            x[flat] = 0
            out.append(self.gather(x))
        return g / kr * np.stack(out)

    def light_pulse(self, t, c, lam, a0k, x0, along=1):
        """Park angles of a flat pulse that runs along +x, exact on the net for leapfrog; a0k its strength in wave number"""
        L = self.len[0]
        m = np.arange(-self.cells[0], self.cells[0] + 1)
        k = 2 * np.pi * m / L
        K, s = PULSE_K / lam, PULSE_S * lam
        amp = 0.5 * s * np.sqrt(2 * np.pi) / L * (np.exp(-(k - K) ** 2 * s * s / 2) + np.exp(-(k + K) ** 2 * s * s / 2))
        sec = 2 / np.sqrt(3)
        om = 2 * np.arcsin(c / sec * np.sin(k * sec / 2))
        th = np.zeros((4, self.N))
        for j in range(4):
            x = self.xa[:, 0] + N4[j, 0] / 2
            u, inv = np.unique(np.round(x * 2 * np.sqrt(3)).astype(int), return_inverse=True)
            val = (amp * np.exp(1j * (k * (u[:, None] / (2 * np.sqrt(3)) - x0) - om * t))).sum(1).real
            th[j] = a0k * N4[j, along] * val[inv]
        return th


class Run:
    """the stepper: electron, its own light field, and a second light field for the pulse beside it"""

    def __init__(self, blk, mu, c, delta=DELTA, alpha=ALPHA):
        self.b, self.mu, self.c, self.N = blk, mu, c, blk.N
        self.kr, self.g = 3 / 16 * c * c, np.sqrt(3) * np.pi * alpha * c
        self.t = np.array([np.cos(mu), np.sin(mu), np.cos(delta), np.sin(delta)])
        z = lambda: np.zeros((4, self.N))
        self.own, self.pulse = [z(), z(), z()], [z(), z(), z()]                                  # Park angle (half tick), force (whole tick), ring sums (half tick before)
        self.J, self.even = z(), np.zeros(4)
        self.oa, self.ob = np.zeros((16, self.N)), np.zeros((16, self.N))
        self.w = None

    def put(self, wa, wb):
        self.w = [wa, wb]
        self.w2 = [np.zeros_like(wa), np.zeros_like(wb)]
        self.w0 = [np.zeros_like(wa), np.zeros_like(wb)]
        self.na, self.nb = np.zeros(self.N), np.zeros(self.N)

    def look(self):
        r1, r2 = np.zeros(3), np.zeros(3)
        LIB.shares(I64(self.N), d_(self.w[0]), d_(self.na), d_(r1)); LIB.shares(I64(self.N), d_(self.w[1]), d_(self.nb), d_(r2))
        return r1 + r2

    def electron_tick(self):
        s = np.zeros(4)
        LIB.electron(I64(self.N), i_(self.b.nb), d_(self.w[0]), d_(self.w[1]), d_(self.w2[0]), d_(self.w2[1]), d_(self.oa), d_(self.ob),
                     d_(self.own[0]), d_(self.pulse[0]), d_(self.even), d_(self.t), d_(self.J), d_(s))
        return s

    def light_tick(self, field, g):
        r = np.zeros(3)
        LIB.light(I64(self.N), i_(self.b.sh), d_(field[0]), d_(field[1]), d_(field[2]), d_(self.J), ct.c_double(self.kr), ct.c_double(g), d_(r))
        return r

    def overlap(self, x, y):
        r = np.zeros(2); s = np.zeros(2)
        LIB.overlap(I64(self.N), d_(x[0]), d_(y[0]), d_(r)); LIB.overlap(I64(self.N), d_(x[1]), d_(y[1]), d_(s))
        return r + s
