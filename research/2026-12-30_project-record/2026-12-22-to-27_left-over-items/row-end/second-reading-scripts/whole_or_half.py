"""Seams tie half units to exclusion, and whole units to none? The six orders again, with 1, 2 or 3 units added up on every voxel of a line,
so that a row ends in 1/2, 1 or 3/2 units. Rows of 1987 (every voxel's units split in halves, half of them bound across each wall), rolling walls.
A wall hands a voxel its units standing straight across (no turning about the wall's own line)."""
import itertools
from math import factorial
import numpy as np
from scipy.linalg import expm


def spin(j):
    m = np.arange(j, -j - 1, -1)
    up = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1)
    return np.array([(up + up.T) / 2, (up - up.T) / 2j, np.diag(m)], complex)


def splitter(S):
    """table that turns two bundles of S halves (spin S/2 each) into one voxel's spin S"""
    a = spin(S / 2)
    d = S + 1
    tot = np.array([np.kron(x, np.eye(d)) + np.kron(np.eye(d), x) for x in a])
    C = sum(t @ t for t in tot)
    e, w = np.linalg.eigh(C)
    B = w[:, np.abs(e - S * (S + 1)) < 1e-6]
    return B, np.array([B.conj().T @ t @ B for t in tot]), a                 # columns: states of the voxel; its own turning table


def shares(S, n):
    """n: ways 0 to 1, 1 to 2, 2 to 0"""
    B, L, a = splitter(S)
    d = S + 1
    T = B.reshape(d, d, -1)                                                 # left bundle, right bundle, voxel
    pair = expm(-1j * np.pi * a[1])                                         # two bundles that add to nought: one is the other turned by half a turn about y
    link = [expm(-1j * np.pi * np.tensordot(w, a, 1)) @ pair for w in n]     # rolling: bound after half a turn about the wall's way
    # ring: voxel v has its left bundle at wall v-1 and its right bundle at wall v
    ring = np.einsum("abi,bc,cdj,de,efk,fa->ijk", T.conj(), link[0], T.conj(), link[1], T.conj(), link[2])
    ring = ring / np.linalg.norm(ring)
    e, v = np.linalg.eigh(L[2])
    zero = v[:, np.argmin(np.abs(e))]
    def arrow(w):                                                           # stands across: the state with no turning about z, brought from z to w the short way (no choice of sign left)
        u = np.array([-w[1], w[0], 0.])
        s = np.linalg.norm(u)
        if s < 1e-12:
            return zero * (1 if w[2] > 0 else (-1) ** S)
        return expm(-1j * np.arctan2(s, w[2]) * np.tensordot(u / s, L, 1)) @ zero
    # turned round it counts (-1)^S: checked here
    states = [arrow(w) for w in n]
    flip = (-1) ** S
    assert max(np.abs(arrow(-w) - flip * arrow(w)).max() for w in n) < 1e-9
    out = []
    for order in ((0, 1, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1), (1, 0, 2), (2, 1, 0)):
        has = {}
        for w in order:
            i, j = w, (w + 1) % 3
            if j not in has:
                has[j] = states[w]                                          # along the way: into j
            if i not in has:
                has[i] = flip * states[w]                                   # against it: into i
        out.append(np.einsum("ijk,i,j,k->", ring.conj(), has[0], has[1], has[2]))
    return np.array(out)


rng = np.random.default_rng(7)
tri = []
while len(tri) < 100:
    p = rng.normal(size=(3, 3))
    n = np.array([p[1] - p[0], p[2] - p[1], p[0] - p[2]])
    n /= np.linalg.norm(n, axis=1)[:, None]
    if all(-n[i - 1] @ n[i] > np.cos(np.radians(85)) for i in range(3)):
        tri.append(n)
kel = np.array([[-.5, 0, 0], [.5, 0, 0], [0, .5, .5]])
kn = np.array([kel[1] - kel[0], kel[2] - kel[1], kel[0] - kel[2]]); kn /= np.linalg.norm(kn, axis=1)[:, None]
for S in (1, 2, 3, 4):
    res = np.array([shares(S, n) for n in tri])
    none, exc = np.abs(res.sum(1)), np.abs(res[:, :3].sum(1) - res[:, 3:].sum(1))
    whole = np.abs(res).sum(1)
    k = shares(S, kn)
    print("units on a voxel %d, a row ends in %s | six orders added, no exclusion: %.2e to %.2e of their sizes; with exclusion: %.2e to %.2e | Kelvin's seam %.4f and %.4f" % (
        S, {1: "1/2", 2: "1", 3: "3/2", 4: "2"}[S], (none / whole).min(), (none / whole).max(), (exc / whole).min(), (exc / whole).max(), abs(k.sum()), abs(k[:3].sum() - k[3:].sum())))
