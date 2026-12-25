"""The two voxel tables of the step 'one voxel, two filters', and how the beats of a net of them are found. No line is worked here.

A contact is a matched line that a signal crosses in TC. A voxel answers with a fixed table S. Light has at each port the two sideways directions of its
field, an electron the two parts of its wave. A beat of the net is one at which a wave that goes out of a voxel, through its neighbors and back, fits onto
itself. Lengths in contacts d, beats in c/d."""
from ci_lib import *
from scipy.optimize import brentq
import itertools
from mp_real import parts                                                    # noqa: E402
from mp_lib import N4                                                        # noqa: E402
from store_net import E4                                                     # noqa: E402
from box_tests import HF, P6, P7, P8                                         # noqa: E402

TC, TAU = 1 / 3, 1 / 12
assert np.allclose(E4, N4)

# ---------------------------------------------------------------- the two voxel tables
PE, PH, Q = parts(N4)                                                        # light: even field, even flux (3 patterns each), 2 left over
REST = np.eye(8) - PE - PH


def left_over_turn():
    """the real table that turns one left-over pattern into the other, found from the turns of the tetrahedron alone (as in section 9JA, part c)"""
    P1 = np.zeros((8, 8), complex); om = np.exp(2j * np.pi / 3); n = 0
    for p in itertools.permutations(range(3)):
        for s in itertools.product((1, -1), repeat=3):
            R = np.zeros((3, 3))
            for i in range(3):
                R[i, p[i]] = s[i]
            if np.linalg.det(R) < 0:
                continue
            perm = [int(np.argmin(np.linalg.norm(N4 - v, axis=1))) for v in N4 @ R.T]
            if not all(np.linalg.norm(N4[perm[j]] - R @ N4[j]) < 1e-9 for j in range(4)):
                continue
            M = np.zeros((12, 12)); n += 1
            for j in range(4):
                M[3 * perm[j]:3 * perm[j] + 3, 3 * j:3 * j + 3] = R
            ch = 1
            if abs(np.trace(R)) < 1e-9:
                ax = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]]); keep = [j for j in range(4) if perm[j] == j][0]
                ch = om if ax @ N4[keep] > 0 else om.conjugate()
            P1 += np.conj(ch) * (Q.conj().T @ M @ Q) / 12
    assert n == 12
    return 1j * (P1 - (REST - P1))


J = left_over_turn()
port = lambda S: Q @ S @ Q.conj().T                                          # written in the field's three directions at each port
w_, v_ = np.linalg.eigh(port(REST).real); b2 = Q.conj().T @ v_[:, w_ > .5]
ZAX = np.outer(b2[:, 0], b2[:, 0].conj()) - np.outer(b2[:, 1], b2[:, 1].conj())
store = lambda E, tau: (1 + 1j * E * tau) / (1 - 1j * E * tau)


def light(E, tau=TAU, left=J):
    return store(E, tau) * (PE - PH) + left


def electron(E, m, b=1.0):
    """no store in the voxel: common pattern open at +m and half pattern short at -m, seen from the middle of the contacts"""
    return np.exp(-1j * m * TC) * P6 - np.exp(1j * m * TC) * P7 + (1 + 1j * b) / (1 - 1j * b) * P8


def turns_e(ks):
    d = np.repeat(np.exp(-1j * ks @ E4.T), 2, axis=1)
    U = np.zeros((len(ks), 8, 8), complex); U[:, range(8), range(8)] = d
    return U


def turns_l(ks):
    d = np.repeat(np.exp(-1j * ks @ N4.T), 3, axis=1)
    return np.einsum('ai,ka,aj->kij', Q.conj(), d, Q)


def angles(U, S, E, tc=TC):
    """how far each way of going out and back is from fitting, as angles; S(E) is the same for both kinds of voxel"""
    s = S(E) if callable(S) else S
    L = np.exp(2j * E * tc) * (np.conj(np.swapaxes(U, 1, 2)) @ s @ U @ s)
    return np.angle(np.linalg.eigvals(L))


def beats(U, S, lo, hi, n=26):
    """all beats between lo and hi for many wave numbers: the angles only grow with the beat, so every crossing of nought is one beat, found by secant steps"""
    g = np.linspace(lo, hi, n)
    A = [np.sort(angles(U, S, E), axis=1) for E in g]
    found = [[] for _ in range(len(U))]
    for i in range(n - 1):
        up0, up1 = (A[i] > 0).sum(1), (A[i + 1] > 0).sum(1)
        a0, a1 = A[i], A[i + 1]
        # crossings of nought minus crossings of half a turn = change in the number of positive angles; near nought only
        c0 = ((a0 > -1.2) & (a0 <= 0)).sum(1)
        for q in np.nonzero(c0 > 0)[0]:
            neg = a0[q][(a0[q] <= 0) & (a0[q] > -1.2)]
            for r in range(len(neg)):
                # the r-th negative angle under nought: is it over nought at the end of this step?
                h = lambda E, r=r, q=q: np.sort(np.where(np.abs(x := angles(U[q:q + 1], S, E)[0]) < 1.6, x, -9))
                x1 = h(g[i + 1])
                k_pos0 = (h(g[i]) > 0).sum(); k_pos1 = (x1 > 0).sum()
                if k_pos1 - k_pos0 > r:
                    idx = -(k_pos0 + r + 1)
                    f = lambda E: h(E)[idx]
                    found[q].append(brentq(f, g[i], g[i + 1], xtol=1e-13))
    return [sorted(x) for x in found]


near = np.array(np.meshgrid(*[(-1, 0, 1)] * 3)).reshape(3, -1).T @ G
fold = lambda ks: np.linalg.norm(near[None] - ks[:, None], axis=2).min(1)

# ---------------------------------------------------------------- the electron's box with its two tanks inside the voxel and bare contacts
def levels(ks, m, al=1 / 6, be=1 / 6, b=1.0, at=0.0137):
    """all beats at once, as an eigenvalue problem: (A + E B) x = 0, with the contact voltages (4 x 2) and the half pattern's current in each of the two
    voxels as unknowns. B is not invertible (contacts that see no tank), so 1/(E - at) is worked instead of E; beats that are not there come out as inf"""
    ks = np.atleast_2d(ks)
    n = len(ks)
    A = np.zeros((n, 12, 12), complex); B = np.zeros((n, 12, 12), complex)
    U = np.repeat(np.exp(.5j * ks @ E4.T), 2, axis=1)
    for q, u in enumerate((U, U.conj())):                                    # voxel A and voxel B see the contact's voltage from its two ends
        A[:, :8, :8] += u.conj()[:, :, None] * (-al * m * P6 + b * P8) * u[:, None, :]
        B[:, :8, :8] += u.conj()[:, :, None] * (al * P6) * u[:, None, :]
        s = slice(8 + 2 * q, 10 + 2 * q)
        A[:, :8, s] = u.conj()[:, :, None] * HF
        A[:, s, :8] = np.conj(np.swapaxes(A[:, :8, s], 1, 2))
        A[:, s, s] = be * m * np.eye(2)
        B[:, s, s] = be * np.eye(2)
    w, V = np.linalg.eigh(B)
    R = (V * np.sqrt(np.clip(w, 0, None))[:, None, :]) @ np.conj(np.swapaxes(V, 1, 2))
    K = R @ np.linalg.solve(A + at * B, R)
    mu = np.linalg.eigvalsh((K + np.conj(np.swapaxes(K, 1, 2))) / 2)
    with np.errstate(divide='ignore'):
        return np.sort(np.where(abs(mu) > 1e-7, at - 1 / np.where(abs(mu) > 1e-7, mu, 1), np.inf), axis=1)


# ---------------------------------------------------------------- a stretch of voxels across a cube axis
UP, DN = [0, 1], [2, 3]                                                      # along the first cube axis: ports 1, 2 of voxel A look ahead, 3, 4 back
ix = lambda p: [2 * j + s for j in p for s in (0, 1)]


def slab(N, S0, E, tc=TC):
    """the electron: N layers of voxels across a cube axis, straight in, between lines that match the contacts. Returns the slab's table and its waves"""
    S = S0 * np.exp(1j * E * tc)
    n = 8 * N
    M = np.eye(n, dtype=complex); src = np.zeros((n, 8), complex); rd = np.zeros((8, n), complex)
    for v in range(N):
        kind = v % 2
        ahead, back = (UP, DN) if kind == 0 else (DN, UP)                     # the neighbor's ports look the other way
        for ports, w in ((ahead, v + 1), (back, v - 1)):
            here = [8 * v + i for i in ix(ports)]
            if 0 <= w < N:
                M[np.ix_(here, range(8 * w, 8 * w + 8))] -= S[ix(ports)]     # what comes in here went out there, on the same contact
            else:
                c = 0 if w < 0 else 4
                src[here, range(c, c + 4)] = 1
                rd[np.ix_(range(c, c + 4), range(8 * v, 8 * v + 8))] = S[ix(ports)]
    a = np.linalg.solve(M, src)                                              # what comes in at every port, for each of the 8 ways to drive the slab
    return rd @ a, a
