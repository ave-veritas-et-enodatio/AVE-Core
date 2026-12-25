"""Shared parts for the 'two halves' step (section 9HA, lines Q800 to Q815).

Networks of voxels joined by contacts. A contact only delays (tau) and passes both parts of a wave
unchanged. A voxel answers with a fixed matrix S. Levels are the phases of one fixed unitary matrix
U(k) for each wave number k: exp(-i omega tau) = eigenvalue of U(k). Nothing is stepped in time.
Units: d = 1 (contact length), tau = 1, so a contact's speed is 1.
"""
import numpy as np

s0 = np.eye(2, dtype=complex)
sx = np.array([[0, 1], [1, 0]], dtype=complex)
sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
sz = np.array([[1, 0], [0, -1]], dtype=complex)
SIG = np.array([sx, sy, sz])


def ports(z):
    """Unit vectors of z like ports."""
    if z == 3:
        return np.array([[np.cos(a), np.sin(a), 0.0] for a in 2 * np.pi * np.arange(3) / 3])
    if z == 4:
        return np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
    if z == 6:
        return np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], float)
    if z == 8:
        return np.array([[a, b, c] for a in (1, -1) for b in (1, -1) for c in (1, -1)]) / np.sqrt(3)
    if z == 12:
        out = []
        for a in (1, -1):
            for b in (1, -1):
                out += [[a, b, 0], [a, 0, b], [0, a, b]]
        return np.array(out) / np.sqrt(2)
    raise ValueError(z)


def nsig(n):
    """n . sigma"""
    return np.einsum('i,ijk->jk', n, SIG)


def common(z):
    """2z x 2: the same spin state at every port, normalised."""
    return np.vstack([s0] * z) / np.sqrt(z)


def half(n):
    """2z x 2: (n_j . sigma) chi at port j, normalised."""
    return np.vstack([nsig(v) for v in n]) / np.sqrt(len(n))


def opposite(n):
    """index of the straight opposite port, or None if there is one without"""
    idx = []
    for v in n:
        w = np.where(np.linalg.norm(n + v, axis=1) < 1e-9)[0]
        if len(w) == 0:
            return None
        idx.append(int(w[0]))
    return np.array(idx)


def S_two_part(n, sc=1.0, sh=-1.0, s3=1j):
    """answer of a voxel to two-part waves: common, half, and one phase for all the rest"""
    z = len(n)
    C, H = common(z), half(n)
    Pc, Ph = C @ C.conj().T, H @ H.conj().T
    return sc * Pc + sh * Ph + s3 * (np.eye(2 * z) - Pc - Ph)


def U_four(k, n, SA, SB=None, twist=None):
    """four-port net (two kinds of voxel, A with ports n_j, B with ports -n_j), incoming amplitudes (a, b).
    twist: function j, sign -> 2x2 matrix put on the contact (for the weak-field test)"""
    SB = SA if SB is None else SB
    m = SA.shape[0] // len(n)
    one = np.eye(m)
    ph = np.exp(-1j * (n @ k))
    if twist is None:
        D = np.kron(np.diag(ph), one)
        Ds = np.kron(np.diag(ph.conj()), one)
    else:
        N = SA.shape[0]
        D = np.zeros((N, N), complex)
        Ds = np.zeros((N, N), complex)
        for j in range(len(n)):
            sl = slice(m * j, m * j + m)
            D[sl, sl] = ph[j] * twist(j, +1)
            Ds[sl, sl] = ph[j].conj() * twist(j, -1)
    N = SA.shape[0]
    U = np.zeros((2 * N, 2 * N), complex)
    U[:N, N:] = Ds @ SB          # a' = D* S b
    U[N:, :N] = D @ SA           # b' = D S a
    return U


def U_opp(k, n, S, twist=None):
    """net with one voxel to a cell and straight opposite ports; what leaves by port j arrives at port jbar"""
    z = len(n)
    m = S.shape[0] // z
    op = opposite(n)
    M = np.zeros((m * z, m * z), complex)
    for j in range(z):
        t = np.exp(-1j * (n[j] @ k)) * (np.eye(m) if twist is None else twist(j, +1))
        M[m * op[j]:m * op[j] + m, m * j:m * j + m] = t
    return M @ S


def levels(U):
    """omega tau in (-pi, pi], sorted"""
    return np.sort(-np.angle(np.linalg.eigvals(U)))


def rand_dirs(m, seed=1):
    rng = np.random.default_rng(seed)
    v = rng.normal(size=(m, 3))
    return v / np.linalg.norm(v, axis=1)[:, None]
