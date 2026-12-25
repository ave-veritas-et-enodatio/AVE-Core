"""Shared parts for the 'one voxel port in two languages' step (lines Q2200 to Q2217).

A biquaternion is an array (..., 4) of complex numbers: scalar, i, j, k. The square root of -1 inside those
numbers is I, which commutes with i, j, k. Products are Hamilton's, written out by hand here; two by two
tables (Pauli) are used only on the textbook side, so that the two sides are worked by different code.
"""
import json
import os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def save(name, obj):
    with open(os.path.join(HERE, 'out', name), 'w') as f:
        json.dump(obj, f, indent=1)


# ------------------------------------------------------------------ biquaternions
def qmul(a, b):
    a, b = np.broadcast_arrays(np.asarray(a, complex), np.asarray(b, complex))
    a0, a1, a2, a3 = np.moveaxis(a, -1, 0)
    b0, b1, b2, b3 = np.moveaxis(b, -1, 0)
    return np.stack([a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3,
                     a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2,
                     a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1,
                     a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0], -1)


def star(a):
    """I -> -I, directions left alone"""
    return np.conj(a)


def bar(a):
    """directions turned round, I left alone"""
    return np.asarray(a) * np.array([1, -1, -1, -1])


def dag(a):
    """both"""
    return np.conj(bar(a))


def vec(v):
    v = np.asarray(v, complex)
    return np.concatenate([np.zeros(v.shape[:-1] + (1,), complex), v], -1)


def sca(s):
    s = np.asarray(s, complex)
    return np.stack([s, 0 * s, 0 * s, 0 * s], -1)


ONE = np.array([1, 0, 0, 0], complex)
QI, QJ, QK = np.eye(4, dtype=complex)[1:]
I = 1j


def qexp(axis, angle):
    """e^{angle * axis}, axis a unit direction, angle may be complex"""
    angle = np.asarray(angle, complex)
    return sca(np.cos(angle)) + vec(np.asarray(axis)) * np.sin(angle)[..., None]


# ------------------------------------------------------------------ textbook side
SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
S0 = np.eye(2, dtype=complex)
Z2 = np.zeros((2, 2), complex)
ALPHA = np.array([np.block([[Z2, s], [s, Z2]]) for s in SIG])      # Dirac's own tables
BETA = np.diag([1, 1, -1, -1]).astype(complex)


def halves(psi):
    """right and left half of a textbook four-number wave (..., 4)"""
    u, l = psi[..., :2], psi[..., 2:]
    return (u + l) / np.sqrt(2), (u - l) / np.sqrt(2)


def table_to_q(M):
    """two by two table -> biquaternion, with i, j, k standing for -i times Pauli's tables"""
    s = np.trace(M, axis1=-2, axis2=-1) / 2
    v = [1j * np.einsum('...ab,ba->...', M, m) / 2 for m in SIG]
    return np.stack([s] + v, -1)


def q_to_table(q):
    q = np.asarray(q, complex)
    return q[..., 0, None, None] * S0 - 1j * np.einsum('...m,mab->...ab', q[..., 1:], SIG)


def phi_of(R, L):
    """the one biquaternion of an electron: columns psi_R and i sigma_2 psi_L*"""
    c = np.conj(L)
    second = np.stack([c[..., 1], -c[..., 0]], -1)
    return table_to_q(np.stack([R, second], -1))


def unit(rng, n=None):
    v = rng.normal(size=(3,) if n is None else (n, 3))
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def crand(rng, *shape):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)


PORTS4 = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
