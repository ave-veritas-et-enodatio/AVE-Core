"""Q1705: how much of each kind of energy loads the pace of a voxel, on a small uneven block of the four-port net.

Every voxel has its own pace N_i. A contact runs at the mean pace of its two voxels, a ring at that of its six.
For each kind of energy the load on voxel i is read off as dE/dN_i (what the energy gains if that place alone runs
faster), and set beside the energy that sits there in the voxel's own units. Whole counts and hbar are kept fixed.
"""

import numpy as np
from waves_as_a_spring import block

from net import K, RINGS, U

rng = np.random.default_rng(3)
L = 3
ends, C, rv = block(L)
nv, nc, nr = 2 * L**3, 4 * L**3, 4 * L**3
div = np.zeros((nv, nc))
for c, (a, b) in enumerate(ends):
    div[a, c] += 1
    div[b, c] -= 1


def paces(N, load):
    """Pace of contacts and of rings. load 'both': all parts follow; 'C alone': contacts only."""
    return N[ends].mean(1), (N[rv].mean(1) if load == "both" else np.ones(nr))


def wave(N, load, which=40):
    """One quantum of one light wave: its energy, and the energy that sits on each contact and ring."""
    pc, pr = paces(N, load)
    B = np.sqrt(K * pr)[:, None] * C * np.sqrt(U * pc)[None, :]
    u, s, vt = np.linalg.svd(B)
    m = np.argsort(s)[::-1][which]
    return s[m], 0.5 * s[m] * vt[m] ** 2, 0.5 * s[m] * u[:, m] ** 2


def field(N, load):
    """The field between a charge +1 and a charge -1 two steps apart: lines share themselves out at least cost."""
    pc, _ = paces(N, load)
    q = np.zeros(nv)
    q[ends[0, 0]], q[ends[5, 1]] = 1, -1
    w = 1 / (U * pc)
    lap = div @ (w[:, None] * div.T)
    phi = np.linalg.lstsq(lap, q, rcond=None)[0]
    n = w * (div.T @ phi)
    assert np.allclose(div @ n, q)
    e = 0.5 * U * pc * n**2
    return e.sum(), e, np.zeros(nr)


# An even magnetic field through the block whose ends are joined: each ring gets field times its area. No contact
# angles can make or undo it, and no flux starts or ends anywhere.
AREA = np.array([0.5 * sum(np.cross(v[n], v[(n + 1) % 6]) for n in range(6)) for _, v in RINGS])
KEPT = np.tile(AREA @ np.array([0.3, 0.5, -0.4]), L**3)


def flux(N, load):
    """That kept flux, sharing itself out at least cost."""
    _, pr = paces(N, load)
    w = K * pr
    th = np.linalg.lstsq(np.sqrt(w)[:, None] * C, -np.sqrt(w) * KEPT, rcond=None)[0]
    f = KEPT + C @ th
    e = 0.5 * w * f**2
    return e.sum(), np.zeros(nc), e


def resting(N, load, m=0.4, which=0):
    """A hopping wave with a rest rate: steps run at the contacts' pace, the rest rate at the voxel's own."""
    pc = N[ends].mean(1) if load == "both" else np.ones(nc)
    own = N if load == "both" else np.ones(nv)
    H = np.zeros((nv, nv))
    for c, (a, b) in enumerate(ends):
        H[a, b] += 0.5 * pc[c]
        H[b, a] += 0.5 * pc[c]
    H += np.diag(m * own * np.where(np.arange(nv) % 2 == 0, 1, -1))
    e, v = np.linalg.eigh(H)
    return e[-1 - which]


def slope(f, N, i, h=1e-3):
    """dE/dN_i by the five-point rule."""
    def g(x):
        p = N.copy()
        p[i] *= 1 + x
        return f(p)

    return (8 * (g(h) - g(-h)) - (g(2 * h) - g(-2 * h))) / (12 * h * N[i])


if __name__ == "__main__":
    print("(a) one pace for every part, on a block whose paces scatter by a tenth")
    N = np.exp(rng.normal(0, 0.1, nv))
    for name, f in (("a light wave", wave), ("the field between two charges", field), ("a kept flux", flux)):
        E, ec, er = f(N, "both")
        pc, pr = paces(N, "both")
        there = np.zeros(nv)  # energy on each voxel in its own units: half a contact, a sixth of a ring
        for c in range(nc):
            there[ends[c]] += 0.5 * ec[c] / pc[c]
        for r in range(nr):
            np.add.at(there, rv[r], er[r] / pr[r] / 6)
        s = np.array([slope(lambda x: f(x, "both")[0], N, i) for i in range(nv)])
        print("   %-30s sum N dE/dN over E = %.10f   voxel by voxel, largest gap from the energy there: %.1e of the largest" % (name, (N * s).sum() / E, np.abs(s - there).max() / there.max()))
    f = lambda x: resting(x, "both")
    s = np.array([slope(f, N, i) for i in range(nv)])
    print("   %-30s sum N dE/dN over E = %.10f" % ("a wave with a rest rate", (N * s).sum() / f(N)))

    print("(b) the load on the capacitors alone: share of its energy that each kind loads, on an even block")
    one = np.ones(nv)
    for name, f in (("a light wave", lambda x: wave(x, "C alone")[0]), ("the field between two charges", lambda x: field(x, "C alone")[0]), ("a kept flux", lambda x: flux(x, "C alone")[0]), ("a wave with a rest rate", lambda x: resting(x, "C alone"))):
        h = 1e-5
        E = f(one)
        print("   %-30s %.8f" % (name, (f(one * (1 + h)) - f(one * (1 - h))) / (2 * h) / E))
