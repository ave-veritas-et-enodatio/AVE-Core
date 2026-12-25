"""Q1701: can the vacuum's own waves be the spring between the paces of touching voxels?

(1) The lowest energy of any net whose parts each run at a pace N_i is never bent upward in the N_i. Checked on
    random blocks: light on the four-port net, and a half-filled hopping wave with a rest rate.
(2) Light on the endless four-port net, pace 1 + e cos(q x): second-order change of the zero-point energy, given as
    the spring k between touching voxels that would cost the same. Three rules for a contact between voxels i and j:
    the mean of the two paces, their geometric mean, their harmonic mean. A ring runs at the same kind of mean of its six.
"""

import numpy as np
from net import CELL, DELTA, K, RINGS, U, UK, int_offset, k_grid, light

rng = np.random.default_rng(7)


def block(L):
    """Real-space tables of an L^3 block with its ends joined: contacts (two voxels each), rings (six contacts, signs)."""
    idx = lambda c: int((c[0] % L) * L * L + (c[1] % L) * L + c[2] % L)
    cells = [np.array([x, y, z]) for x in range(L) for y in range(L) for z in range(L)]
    ends = np.zeros((4 * L**3, 2), int)
    C = np.zeros((4 * L**3, 4 * L**3))
    ringvox = np.zeros((4 * L**3, 6), int)
    for c in cells:
        for i in range(4):
            ends[4 * idx(c) + i] = 2 * idx(c), 2 * idx(c + int_offset(DELTA[i] - DELTA[0])) + 1
        for g, (contacts, voxels) in enumerate(RINGS):
            row = 4 * idx(c) + g
            for i, off, sign in contacts:
                C[row, 4 * idx(c + int_offset(off)) + i] += sign
            for n, v in enumerate(voxels):
                s = n % 2
                ringvox[row, n] = 2 * idx(c + int_offset(v - (DELTA[0] if s else 0))) + s
    return ends, C, ringvox


def light_energy(N, ends, C, ringvox, rule):
    nc, nr = rule(N[ends]), rule(N[ringvox])
    B = np.sqrt(K * nr)[:, None] * C * np.sqrt(U * nc)[None, :]
    return 0.5 * np.linalg.svd(B, compute_uv=False).sum()


def hop_energy(N, ends, m=0.4):
    n = len(N)
    H = np.zeros((n, n))
    for a, b in ends:
        H[a, b] += 0.5 * (N[a] + N[b])
        H[b, a] += 0.5 * (N[a] + N[b])
    H += np.diag(m * N * np.where(np.arange(n) % 2 == 0, 1, -1))
    e = np.linalg.eigvalsh(H)
    return e[: n // 2].sum()


MEAN = {
    "mean": lambda x: x.mean(-1),
    "geometric": lambda x: np.exp(np.log(x).mean(-1)),
    "harmonic": lambda x: 1 / (1 / x).mean(-1),
}


def bend(L=3, tries=40):
    ends, C, rv = block(L)
    n = 2 * L**3
    out = {}
    for name in MEAN:
        worst = -1e9
        for _ in range(tries):
            N0 = np.exp(rng.normal(0, 0.3, n))
            d = rng.normal(0, 1, n)
            d *= 0.2 * N0.min() / np.abs(d).max()
            f = lambda s: light_energy(N0 + s * d, ends, C, rv, MEAN[name])
            worst = max(worst, (f(1) + f(-1) - 2 * f(0)) / f(0))
        out["light, " + name] = worst
    worst = -1e9
    for _ in range(tries):
        N0 = np.exp(rng.normal(0, 0.3, n))
        d = rng.normal(0, 1, n)
        d *= 0.2 * N0.min() / np.abs(d).max()
        f = lambda s: hop_energy(N0 + s * d, ends)
        worst = max(worst, (f(1) + f(-1) - 2 * f(0)) / abs(f(0)))
    out["filled hopping wave, mean"] = worst
    return out


def wave_spring(q, L=24):
    """Second order in e for pace 1 + e cos(q.x), rule 'mean': energy per voxel, and as a spring between touching voxels."""
    k1 = k_grid(L, (0.25, 0.375, 0.4375))
    k2 = q - k1
    w1, a1, b1 = light(k1)
    w2, a2, b2 = light(k2)
    con = np.array([0.5 * (1 + np.exp(1j * q @ DELTA[i])) for i in range(4)])
    ring = np.array([np.mean([np.exp(1j * q @ v) for v in voxels]) for _, voxels in RINGS])
    rt = np.sqrt(w1[:, :, None] * w2[:, None, :])
    # pair made from nothing, wave numbers k1 and q - k1
    pn = np.einsum("kia,i,kib->kab", a1.conj(), con, a2.conj())
    pp = UK * np.einsum("kia,i,kib->kab", b1.conj(), ring, b2.conj())
    M = 0.5 * (pp / rt - rt * pn)
    e2 = -(1 / 8) * (np.abs(M) ** 2 / (w1[:, :, None] + w2[:, None, :])).sum() / len(k1)
    return e2


def springlike(q):
    return 0.25 * sum(1 - np.cos(q @ DELTA[i]) for i in range(4))


if __name__ == "__main__":
    print("(1) largest upward bend found, as a share of the energy (a positive number would break the rule)")
    for name, v in bend().items():
        print(f"   {name}: {v:.2e}")
    print("\n(2) light on the endless net, rule 'mean'. q d, direction, energy per voxel over e^2, as a spring k in hbar c/d")
    dirs = {"100": (1, 0, 0), "110": (1, 1, 0), "111": (1, 1, 1), "123": (1, 2, 3)}
    for L in (16, 24, 32):
        print(f"  grid {L}^3")
        for name, v in dirs.items():
            v = np.array(v, float) / np.linalg.norm(v)
            row = []
            for x in (0.1, 0.2, 0.4, 0.8):
                row.append(wave_spring(x * v, L) / springlike(x * v))
            print("   ", name, "  ".join(f"q d={x}: {y:+.6f}" for x, y in zip((0.1, 0.2, 0.4, 0.8), row)))
    # Added after: the two other rules differ from the mean by the scatter of the paces that meet at a part, to
    # second order minus half of it (geometric) or minus the whole of it (harmonic), times the energy at rest there.
    w, a, b = light(k_grid(32, (0.5, 0.5, 0.5)))
    at_rest = 0.5 * w.sum() / len(w) / 2 / 4
    print("\nzero-point energy per contact", round(at_rest, 5), "hbar c/d, the same per ring")
    print("added after, long sags (q d = 0.02): the waves' share of the spring for the three rules")
    for name, v in dirs.items():
        q = 0.02 * np.array(v, float) / np.linalg.norm(v)
        v2 = np.mean([0.5 * (1 - abs(0.5 * (1 + np.exp(1j * q @ DELTA[i]))) ** 2) for i in range(4)])
        v6 = np.mean([0.5 * (1 - abs(np.mean([np.exp(1j * q @ x) for x in vox])) ** 2) for _, vox in RINGS])
        scatter = at_rest * (2 * v2 + 2 * v6)  # two contacts and two rings to a voxel
        print("   ", name, "  mean 0   geometric %.4f   harmonic %.4f hbar c/d" % (-0.5 * scatter / springlike(q), -scatter / springlike(q)))
