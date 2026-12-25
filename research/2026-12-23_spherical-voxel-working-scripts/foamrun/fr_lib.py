"""The second run: an electron, its field and a flash of light on a foam. Beside fr_foam.py (the foam) and fr_step.c (the stepper).

Units inside: the mean spacing (a cube with a voxel's room) is 1 long, one tick is 1, hbar = 1. The port rule is the one of the first run
(../voxelrun), with one change: a voxel weighs what comes in at each wall by that wall's area. With four walls alike it is the first run's rule."""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'voxelrun'))
from vb_lib import ALPHA, MEC2, HBARC, EC, DELTA, CLOUD, F_TOP, P_END, HOLD, RAMP, T_END, PULSE_A, PULSE_K, PULSE_S, START, push    # noqa: E402  (the first run's own)
from fr_foam import *                                                                                                              # noqa: E402

NSUB = 5                                                                      # light takes five short steps in each tick, for the smallest walls
SIDES = np.array([44, 32, 32]) * 4 / np.sqrt(3) / 3.6170                      # the first block's sides in the electron's own length


class Run:
    def __init__(self, f, mu, c, delta=DELTA, alpha=ALPHA, light=True):
        self.f, self.mu, self.c = f, mu, c
        self.t = np.array([np.cos(mu), np.sin(mu), np.cos(delta), np.sin(delta)])
        self.H = 2 * f.W
        self.g = 4 * np.pi * alpha * c
        self.p, self.J = np.zeros(self.H), np.zeros(f.W)
        self.cs, self.sn, self.even = np.ones(f.W), np.zeros(f.W), np.zeros(3)
        if light:
            self.coil = c * c * f.seam_len / f.seam_area
            springs = np.bincount(np.repeat(np.arange(f.W), np.diff(f.wp)), weights=self.coil[f.ws], minlength=f.W)
            cap, least = f.area / f.gap, 1.2 * 0.75 * springs / NSUB ** 2                       # walls so small that light would outrun the short step get a little more
            self.cap = np.maximum(cap, least)
            more = float((self.cap * f.gap ** 2).sum() / (cap * f.gap ** 2).sum() - 1)
            self.coil *= 1 + more                                                                # so that long light keeps the speed c
            self.raised = (float((cap < least).mean()), more)
            self.stiff = springs
            self.own = [np.zeros(f.W), np.zeros(f.W), np.zeros(f.S)]
            self.pulse = None

    # ------------------------------------------------------------ the electron
    def park(self, own=True):
        f, z = self.f, np.zeros(1)
        t1 = self.own[0] if own else None
        t2 = self.pulse[0] if own and self.pulse is not None else None
        if t1 is None:
            t1 = np.zeros(f.W)
        LIB.park(I64(f.W), d_(t1), d_(t2) if t2 is not None else None, d_(f.way), d_(self.even), d_(self.cs), d_(self.sn))

    def enter(self, a, b, turn):
        """a, b: complex, [voxel, spin], in smooth space at each voxel's middle; turn: the angle the wave turns by in a tick"""
        f = self.f
        ab = np.empty((f.N, 8))
        ab[:, [0, 2]], ab[:, [1, 3]], ab[:, [4, 6]], ab[:, [5, 7]] = a.real, a.imag, b.real, b.imag
        z = np.array([np.cos(turn), -np.sin(turn)])
        w, F = np.empty(4 * self.H), np.empty(4 * self.H)
        LIB.enter(I64(f.N), i_(f.ptr), k_(f.wl), b_(f.sd), k_(f.tw), d_(f.rA), d_(f.dir), d_(ab), d_(self.cs), d_(self.sn), d_(self.t), d_(z), d_(w), d_(F))
        return w / np.sqrt((w ** 2).sum())

    def electron(self, w, w2):
        f = self.f
        LIB.electron(I64(f.N), i_(f.ptr), k_(f.wl), b_(f.sd), k_(f.tw), d_(f.rA), d_(f.dir), d_(f.rS), d_(w), d_(w2), d_(self.cs), d_(self.sn), d_(self.t), d_(self.p))

    def crossed(self):
        r = np.zeros(3)
        LIB.crossed(I64(self.f.W), k_(self.f.ha), k_(self.f.hb), d_(self.p), d_(self.f.way), d_(self.J), d_(r))
        return r

    def overlap(self, x, y):
        r = np.zeros(2)
        LIB.overlap(I64(2 * self.H), d_(x), d_(y), d_(r))
        return complex(r[0], r[1])

    def shares(self, w, AB=False):
        f, n, r = self.f, np.empty(self.f.N), np.zeros(3)
        ab = np.empty(8 * f.N) if AB else None
        LIB.shares(I64(f.N), i_(f.ptr), k_(f.wl), b_(f.sd), d_(f.rA), d_(f.dir), d_(f.rS), d_(w), d_(n), d_(ab) if AB else None, d_(r))
        return (n, r, ab.reshape(-1, 8)) if AB else (n, r)

    # ------------------------------------------------------------ light
    def light(self, q, J=None):
        """one tick of light: five short steps, the charge that crossed goes in with the first. q = [Park angle at the half tick, force, ring sums before].
        res: field energy at the next whole tick and the work done on the electron, in hbar a tick"""
        f, r, h = self.f, np.zeros(3), 1.0 / NSUB
        for s in range(NSUB):
            LIB.light(I64(f.W), I64(f.S), k_(f.sw), d_(self.coil), i_(f.wp), k_(f.ws), b_(f.wg), d_(self.cw), d_(q[0]), d_(q[1]), d_(q[2]),
                      d_(J) if s == 0 and J is not None else None, ct.c_double(h), ct.c_double(self.g), d_(r))
            if s == 0:
                work = r[2]
                self.after = q[1].copy() if J is not None and not J.any() else None            # a field that takes no charge: its force just after the crossing
            if s == NSUB // 2:
                now = r[0]
            if s == NSUB // 2 + 1:
                energy = (now + r[1]) / (2 * self.g)                          # at the whole tick, between two ring sums
        return energy, work

    @property
    def cw(self):
        if not hasattr(self, '_cw'):
            self._cw = 1 / self.cap
        return self._cw

    def held(self, q):
        """the energy in a light field as it stands before a tick"""
        R = self.rings(q[0])
        return float(((q[1] ** 2 * self.cap).sum() + (self.coil * R * q[2]).sum()) / (2 * self.g))

    def out_of(self, D_):
        o = np.empty(self.f.N)
        LIB.out_of(I64(self.f.N), i_(self.f.ptr), k_(self.f.wl), b_(self.f.sd), d_(D_), d_(o))
        return o

    def level(self, rhs, tol=1e-11):
        """the level map whose slopes, times the walls' capacitors, flow out of the voxels as told (conjugate gradients)"""
        f = self.f
        if not hasattr(self, 'nb'):
            self.nb = f.of[f.tw].astype(np.int32)
            self.diag = np.bincount(np.concatenate([f.a, f.b]), weights=np.tile(self.cap, 2), minlength=f.N)
        rhs = rhs - rhs.mean()

        def act(x):
            y = np.empty_like(x)
            LIB.slopes(I64(f.N), i_(f.ptr), k_(f.wl), k_(self.nb), d_(self.cap), d_(x), d_(y))
            return y
        return cg(act, rhs, 1 / self.diag, tol)

    def coulomb(self, n):
        """the force on each wall from the charge as it stands"""
        x, its = self.level(self.g * (n - n.mean()))
        return x[self.f.a] - x[self.f.b]

    def cleaned(self, D_):
        """what flows through the walls, less the part that begins or ends in a voxel"""
        x, its = self.level(self.out_of(D_))
        return D_ - self.cap * (x[self.f.a] - x[self.f.b])

    def gone_round(self, J):
        """of a current, the part that neither begins nor ends in a voxel nor runs evenly through the whole box"""
        J = self.cleaned(J)
        even = self.f.way.T @ J / np.prod(self.f.L)
        return J - self.f.area * (self.f.dir @ even)

    def magnet(self, J, tol=1e-6):
        """the Park angles of a steady current: springs(th) = g J"""
        f = self.f
        rhs = self.g * self.gone_round(J)
        R = np.empty(f.S)

        def act(x):
            y = np.empty_like(x)
            LIB.springs(I64(f.W), I64(f.S), k_(f.sw), d_(self.coil), i_(f.wp), k_(f.ws), b_(f.wg), d_(x), d_(y), d_(R))
            return y
        return cg(act, rhs, 1 / np.maximum(self.stiff, 1e-3 * self.stiff.mean()), tol)

    def rings(self, th):
        R = np.empty(self.f.S)
        LIB.rings(I64(self.f.S), k_(self.f.sw), d_(th), d_(R))
        return R


def cg(act, rhs, pre, tol, most=4000):
    x = np.zeros_like(rhs)
    r = rhs.copy()
    z = pre * r
    p, rz, r0 = z.copy(), r @ z, np.sqrt(rhs @ rhs)
    for i in range(most):
        y = act(p)
        a = rz / (p @ y)
        x += a * p
        r -= a * y
        if np.sqrt(r @ r) < tol * r0:
            break
        z = pre * r
        n = r @ z
        p = z + n / rz * p
        rz = n
    return x, i + 1


def plane(r, k, c, spin=0):
    """an electron's wave of wave number k as smooth space has it, twisted away into the Park angles; returns its ports' waves and the turn guessed"""
    mu, k = r.mu, np.asarray(k, float)
    w = np.sqrt(mu * mu + c * c * (k @ k))
    chi = np.eye(2)[spin].astype(complex)
    sk = np.array([[k[2], k[0] - 1j * k[1]], [k[0] + 1j * k[1], -k[2]]])
    a, b = (w + mu) / (2 * w) * chi, -c * sk @ chi / (2 * w)
    r.even[:] = -k
    r.park(own=False)
    N = r.f.N
    return r.enter(np.tile(a, (N, 1)), np.tile(b, (N, 1)), w), w


def follow(r, v, ticks):
    """how a wave goes on: its overlap with itself after 0, 1, 2 ... ticks (Park angles held)"""
    C, w, w2 = [r.overlap(v, v)], v.copy(), np.empty_like(v)
    for _ in range(ticks):
        r.electron(w, w2)
        w, w2 = w2, w
        C.append(r.overlap(v, w))
    return np.array(C), w


def turn_of(C, guess, skip=0):
    """the main turn a tick in C(t) and how fast it fades: straight line through angle and log, with weights that fall to nought at both ends"""
    t = np.arange(len(C))
    ph = np.unwrap(np.angle(C * np.exp(1j * guess * t)))
    w = np.sin(np.pi * (t - skip + 1) / (len(C) - skip + 1)) ** 2 * (t >= skip)
    m = (w * t).sum() / w.sum()
    s = lambda y: (w * (t - m) * y).sum() / (w * (t - m) ** 2).sum()
    return guess - s(ph), -2 * s(np.log(abs(C)))
