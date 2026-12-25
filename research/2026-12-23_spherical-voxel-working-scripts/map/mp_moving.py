#!/usr/bin/env python3
"""Numbers behind the moving picture: light and an electron crossing the four-port net.

Two sides are worked separately and then compared.
  Voxel side: the net's own exact waves (contacts are capacitors, rings of six are coils).
  Wave side : Maxwell's equations in smooth space.
Nothing is stepped in time. Each wave is written down with its own rate, for any moment.

Units: one hop d = 1, light's speed c = 1, charge in units of the electron's.
A reading q is the charge displaced along a contact, counted from voxel A to voxel B.
For an even field q_j = (4/sqrt3) D.n_j, with D in charges per hop squared.
"""
import json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)

N = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
U = 1 / np.sqrt(3)              # a quarter of the cube's edge, in hops
KAPPA = 4 / np.sqrt(3)          # reading per unit of smooth displacement
VOXEL = 8 / (3 * np.sqrt(3))    # volume of one voxel, in cubic hops
SIGMA = 1.6                     # spread of the chance to find the charge, in hops
BETA = 1 / 3                    # the electron's speed over light's, put in
SHEETS = np.array([0.5, -1.5, 2.5, -3.5])   # heights of contact middles, in U
DX = 0.25
XS = np.arange(-20, 20 + DX / 2, DX)        # hops ahead of or behind the electron
YS = np.arange(-12, 12) + 0.5               # rows of contact middles, in U


def rings(k):
    """Sum of the readings round the four rings of six, phases taken at contact middles."""
    k = np.atleast_2d(k)
    R = np.zeros((len(k), 4, 4), complex)
    for r, (i, j, l) in enumerate([(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]):
        pos = np.zeros(3)
        for s, m in ((1, i), (-1, j), (1, l), (-1, i), (1, j), (-1, l)):
            mid = pos + s * N[m] / 2
            R[:, r, m] += s * np.exp(1j * k @ mid)
            pos = pos + s * N[m]
        assert np.allclose(pos, 0)
    return R


def light_rate(k):
    return np.sqrt(3) * np.sin(k / np.sqrt(3))


def check_light():
    """Along x, swinging along y: is the simple pattern an exact wave of the net?"""
    worst = 0
    for lam in (4, 6, 8, 12, 20, 200):
        k = 2 * np.pi / lam
        R = rings([k, 0, 0])[0]
        W = 3 / 16 * R.conj().T @ R
        v = np.array([1, -1, 1, -1.0])
        w2 = light_rate(k) ** 2
        worst = max(worst, np.abs(W @ v - w2 * v).max() / w2)
    return worst


def electron_waves(kmax=3.7, L=120.0, sigma=SIGMA, beta=BETA, moving=True):
    """Readings of the electron's own field for each wave, on a grid shifted by half a step.

    The shift makes the periodic copies alternate in sign, so no background is needed.
    """
    dk = 2 * np.pi / L
    ax = (np.arange(-int(kmax / dk) - 1, int(kmax / dk) + 1) + 0.5) * dk
    n = len(ax)
    out = np.zeros((n, n, n), complex)           # port 1 only, the others follow by symmetry
    allports = {}
    for a, kx in enumerate(ax):
        ky, kz = np.meshgrid(ax, ax, indexing="ij")
        k = np.stack([np.full(ky.size, kx), ky.ravel(), kz.ravel()], 1)
        out[a] = solve_ports(k, sigma, beta, moving)[:, 0].reshape(n, n)
    return ax, dk, out


def solve_ports(k, sigma=SIGMA, beta=BETA, moving=True):
    Q = VOXEL * np.exp(-sigma ** 2 * (k ** 2).sum(1) / 2)
    p = np.exp(0.5j * k @ N.T)                   # phase from voxel A to the middle of contact j
    h = (p ** 2).sum(1)
    det = 16 - np.abs(h) ** 2
    fA, fB = (4 + h) * Q / det, (4 + h.conj()) * Q / det
    q = fA[:, None] * p.conj() - fB[:, None] * p
    if not moving:
        return q
    w = k[:, 0] * beta
    J = 1.5 * Q[:, None] * beta * N[None, :, 0] * np.ones((len(k), 1)) + 0j
    G = np.stack([p.conj(), -p], 2)
    GG = np.linalg.inv(np.einsum("nji,njl->nil", G.conj(), G))
    P = np.einsum("nij,njk,nlk->nil", G, GG, G.conj())
    JT = J - np.einsum("nij,nj->ni", P, J)
    R = rings(k)
    W = 3 / 16 * np.einsum("nji,njl->nil", R.conj(), R)
    M = W + P - (w ** 2)[:, None, None] * np.eye(4)
    return q + np.linalg.solve(M, (1j * w)[:, None, None] * JT[:, :, None])[:, :, 0]


def table(ax, dk, F, xs, ys, zs):
    """Turn the waves into readings at contact middles, ahead of the electron by (x, y, z)."""
    ex, ey, ez = (np.exp(1j * np.outer(v, ax)) for v in (xs, ys * U, zs * U))
    t = np.einsum("abc,zc->abz", F, ez)
    t = np.einsum("abz,yb->ayz", t, ey)
    t = np.einsum("ayz,xa->zyx", t, ex)
    return (t * (dk / 2 / np.pi) ** 3).real


# ---- smooth side ------------------------------------------------------------------------------
GL_X, GL_W = np.polynomial.legendre.leggauss(40)


def smooth_D(r, sigma=SIGMA, beta=BETA):
    """Displacement of a gliding round cloud of one unit of charge (Maxwell, any speed below c)."""
    r = np.atleast_2d(r).astype(float)
    g = 1 / np.sqrt(1 - beta ** 2)
    X = r * np.array([g, 1, 1])
    s2 = 2 * (sigma * np.array([g, 1, 1])) ** 2
    th = (GL_X + 1) * np.pi / 4                  # u = tan(theta)/sigma
    u = np.tan(th) / sigma
    du = GL_W * np.pi / 4 / np.cos(th) ** 2 / sigma
    den = 1 + s2[None, :] * u[:, None] ** 2
    e = np.exp(-(X[:, None, :] ** 2 * u[None, :, None] ** 2 / den[None]).sum(2)) / np.sqrt(den.prod(1))[None]
    grad = 2 / np.sqrt(np.pi) * (e[:, :, None] * 2 * X[:, None, :] * (u ** 2)[None, :, None] / den[None] * du[None, :, None]).sum(1)
    D = g * grad / (4 * np.pi)
    D[:, 0] /= g                                 # x: d/dx = g d/dX and the factor 1 - beta^2
    return D


def smooth_reading(mid, j, **kw):
    t, w = np.polynomial.legendre.leggauss(5)
    return KAPPA * sum(wi / 2 * smooth_D(mid + ti / 2 * N[j], **kw) @ N[j] for ti, wi in zip(t, w))


# ---- one whole count on one voxel --------------------------------------------------------------
def point_table(M=64, half=9):
    a = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]]) * 2 * U
    s = (np.arange(M) + 0.5) / M
    s1, s2, s3 = np.meshgrid(s, s, s, indexing="ij")
    b = 2 * np.pi * np.linalg.inv(a).T
    k = np.stack([s1, s2, s3], -1).reshape(-1, 3) @ b
    q = np.zeros((M ** 3, 4), complex)
    hop = np.exp(1j * k @ N.T)                   # to the B voxel of the same cell and its neighbors
    h = hop.sum(1)
    det = 16 - np.abs(h) ** 2
    fA, fB = 4 / det, h.conj() / det
    for j in range(4):
        q[:, j] = fA - fB * hop[:, j]
    grid = np.fft.ifftn(q.reshape(M, M, M, 4), axes=(0, 1, 2))
    inv = np.linalg.inv(a)

    def reading(XA, j):                          # XA: voxel A in units of U, exact lattice point
        c = np.rint(XA * U @ inv).astype(int)
        assert np.allclose(c @ a, XA * U)
        ph = np.exp(1j * np.pi * c.sum() / M)
        return (grid[tuple(c % M)][j] * ph).real
    T = np.zeros((2 * half + 1, 2 * half + 1, len(SHEETS)))
    for ix in range(2 * half + 1):
        for iy in range(2 * half + 1):
            for iz, z in enumerate(SHEETS):
                XA = np.array([2 * (ix - half), 2 * (iy - half), int(z - 0.5)])
                if (XA.sum() // 2) % 2 == 0:     # only then is there a voxel A at that place
                    T[ix, iy, iz] = reading(XA, 0)
    return T, reading


def site(X, Y):
    """Kind and height (in U) of the voxel drawn at column (X, Y), seen from a voxel A at the origin."""
    odd = (X + Y) // 2 % 2
    return ("A", 2 if odd else 0) if X % 2 == 0 else ("B", 1 if odd else -1)


def f0(tab, x, y, z):
    """Cubic reading of the table, as the page does it."""
    iz = int(np.where(np.isclose(SHEETS, z))[0][0])
    iy = int(round(y - YS[0]))
    f = (x - XS[0]) / DX
    i = int(np.floor(f)); t = f - i
    p = tab[iz, iy, i - 1:i + 3]
    return p[1] + .5 * t * (p[2] - p[0] + t * (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3] + t * (3 * (p[1] - p[2]) + p[3] - p[0])))


def reading_of(tab, j, x, y, z):
    s = {0: (1, 1, 1), 1: (1, -1, -1), 2: (-1, 1, -1), 3: (-1, -1, 1)}[j]
    return f0(tab, s[0] * x, s[1] * y, s[2] * z)


if __name__ == "__main__":
    res = {"light_pattern_is_exact_to": check_light()}
    for lam in (4, 6, 8, 12, 20):
        k = 2 * np.pi / lam
        res[f"light_{lam}_hops"] = dict(crest_speed=light_rate(k) / k, pulse_speed=np.cos(k / np.sqrt(3)))
    ax, dk, F = electron_waves()
    tab = table(ax, dk, F, XS, YS, SHEETS)
    # symmetry used by the page: all four ports from port 1
    rng = np.random.default_rng(3)
    k = rng.normal(size=(400, 3)) * .6
    q = solve_ports(k)
    for j, s in ((1, (1, -1, -1)), (2, (-1, 1, -1)), (3, (-1, -1, 1))):
        q0 = solve_ports(k * np.array(s))[:, 0]
        res[f"port_{j+1}_from_port_1_to"] = float(np.abs(q[:, j] - q0).max() / np.abs(q).max())
    # what goes out of a voxel is the charge on it: voxels of all four heights, electron anywhere along x
    worst = 0
    peakQ = VOXEL / (2 * np.pi * SIGMA ** 2) ** 1.5
    for _ in range(400):
        x = rng.uniform(-9, 9)
        X, Y = 2 * rng.integers(-3, 4), 2 * rng.integers(-3, 4)
        kind = rng.integers(0, 2)
        if kind == 0:
            Z = 0 if (X + Y) // 2 % 2 == 0 else 2
            tot = sum(reading_of(tab, j, x + N[j, 0] / 2, Y + np.sign(N[j, 1]) / 2, Z + np.sign(N[j, 2]) / 2) for j in range(4))
            r = np.array([x, Y * U, Z * U])
        else:
            X, Y = X + 1, Y + 1
            Z = 1 if (X + Y) // 2 % 2 == 1 else -1
            tot = -sum(reading_of(tab, j, x - N[j, 0] / 2, Y - np.sign(N[j, 1]) / 2, Z - np.sign(N[j, 2]) / 2) for j in range(4))
            r = np.array([x, Y * U, Z * U])
        worst = max(worst, abs(tot - peakQ * np.exp(-(r ** 2).sum() / 2 / SIGMA ** 2)))
    res["sum_of_four_ports_is_the_charge_to_share_of_peak"] = worst / peakQ
    # net against smooth space, contact by contact
    d, s = [], []
    for _ in range(500):
        j = rng.integers(0, 4)
        z = rng.choice(SHEETS[:3]) * np.sign(N[j, 2])
        x, y = rng.uniform(-10, 10), rng.integers(-11, 11) + .5
        d.append(reading_of(tab, j, x, y, z)); s.append(float(smooth_reading(np.array([x, y * U, z * U]), j)[0]))
    d, s = np.array(d), np.array(s)
    res["net_against_smooth"] = dict(peak=float(np.abs(s).max()), worst_share_of_peak=float(np.abs(d - s).max() / np.abs(s).max()),
                                     rms_share_of_peak=float(np.sqrt(((d - s) ** 2).mean()) / np.abs(s).max()))
    # how much the motion itself changes the field
    _, _, F_still = electron_waves(moving=False)
    st = table(ax, dk, F_still, XS, YS, SHEETS)
    res["motion_changes_the_field_by_share_of_peak"] = float(np.abs(tab - st).max() / np.abs(st).max())
    # one whole count: table, sum rule and the blur of many looks
    T, reading = point_table()
    # many looks, averaged with the chance of each voxel, against the cloud's field at rest (a found charge is worked at rest)
    span = range(-14, 15)
    sites = [(np.array([i, j, l]) * 2, 0) for i in span for j in span for l in span if (i + j + l) % 2 == 0]
    sites += [(p + 1, 1) for p, _ in sites]
    gaps = []
    for XA, j, x0 in ((np.array([2, 0, 2]), 0, .3), (np.array([-4, 2, 2]), 1, -.7), (np.array([0, 6, 2]), 2, 1.1), (np.array([6, -2, 0]), 3, .2)):
        c = np.array([x0, U, 0])                 # middle of the cloud, in hops
        tot = 0
        for p, isB in sites:
            w = peakQ * np.exp(-((p * U - c) ** 2).sum() / 2 / SIGMA ** 2)
            if w < 1e-9 * peakQ:
                continue
            tot += w * (reading(XA - p, j) if not isB else -reading(p - XA - np.sign(N[j]).astype(int), j))
        mid = XA + np.sign(N[j]) / 2
        gaps.append(tot - reading_of(st, j, mid[0] * U - c[0], mid[1] - 1, mid[2]))
    res["average_of_looks_against_field_at_rest_share_of_peak"] = float(np.abs(gaps).max() / np.abs(st).max())
    res["whole_count_four_contacts"] = [reading(np.array([0, 0, 0]), j) for j in range(4)]
    far = []
    for XA in ([12, 4, 0], [-10, 8, 2 if (-10 + 8) // 2 % 2 else 0], [16, -8, 0]):
        for j in range(4):
            r = np.array(XA) * U + N[j] / 2
            far.append(reading(np.array(XA), j) / (KAPPA * r @ N[j] / 4 / np.pi / np.linalg.norm(r) ** 3) - 1)
    res["whole_count_against_coulomb_far_out"] = dict(r_hops="7 to 11", worst=float(np.abs(far).max()))
    peak = float(np.abs(tab).max())
    np.savez_compressed(os.path.join(OUT, "moving_tables.npz"), tab=tab, T=T)
    res["table"] = dict(shape=tab.shape, peak=peak, sigma=SIGMA, beta=BETA, peak_chance_per_voxel=peakQ)
    json.dump(res, open(os.path.join(OUT, "moving.json"), "w"), indent=1, default=float)
    print(json.dumps(res, indent=1, default=float))
