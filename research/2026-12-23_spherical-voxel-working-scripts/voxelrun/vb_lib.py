"""Shared parts for the run 'one small block of voxels, stepped in time' (section 9ZB, lines Q2226 to Q2234).

Units inside: one contact is d = 1 long, one tick is tau = 1, hbar = 1. An electron's wave at a port is two complex
numbers. MU is the electron's rest rate for one tick, so a small MU means fine voxels. Everything that is put in
stands in this file.
"""
import json
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'halves'))
from ha_lib import ports, S_two_part, U_four, common, half                    # noqa: E402  (section 9HA's own voxel)

ALPHA, MEC2, HBARC = 7.2973525643e-3, 510.99895, 1.973269804e-13              # measured: 1/137, keV, MeV m
EC = 1.3232855e18                                                             # V/m, m^2 c^3 / (e hbar)
N4 = ports(4)
INT4 = np.rint(N4 * np.sqrt(3)).astype(int)
DELTA = -np.pi / 2                                                            # the answer to the four numbers an electron does not use

# the block and the push, in the electron's own units: lengths in hbar/(m c), times in hbar/(m c^2), forces in m^2 c^3/hbar
CLOUD = 3.0                                                                   # rms width of the cloud in each direction
F_TOP, P_END = 0.2, np.sqrt(3.0)                                              # hardest push, and momentum handed over in units of m c
HOLD, RAMP, T_END = 0.5, 2.5, 15.0
PULSE_A, PULSE_K, PULSE_S = 0.02, 1.0, 2.0                                    # weak light: strength, wave number, half width
START = 9.0                                                                   # where cloud and light start, from the block's left end
BLOCKS = {'coarse': dict(mu=0.1, cells=(44, 32, 32)), 'fine': dict(mu=0.05, cells=(84, 62, 62))}


def save(name, obj):
    with open(os.path.join(HERE, 'out', name), 'w') as f:
        json.dump(obj, f, indent=1, default=float)


def voxel(mu, delta=DELTA):
    """the port rule as a table of 8 by 8: out = e^{-i mu} A - e^{i mu} (n.sigma) B + e^{i delta} rest"""
    return S_two_part(N4, np.exp(-1j * mu), -np.exp(1j * mu), np.exp(1j * delta))


def hops(k, S):
    """one tick for waves of wave number k (many at once): 16 by 16 tables"""
    k = np.atleast_2d(k)
    ph = np.repeat(np.exp(-1j * (k @ N4.T)), 2, axis=1)
    U = np.zeros((len(k), 16, 16), complex)
    U[:, :8, 8:] = ph.conj()[:, :, None] * S
    U[:, 8:, :8] = ph[:, :, None] * S
    return U


def electron_level(k, S, guess):
    """the electron's own level (two spins alike) next to a guess, and the two waves"""
    l, v = np.linalg.eig(hops(k, S))
    om = -np.angle(l)
    i = np.argsort(abs(om - np.asarray(guess)[:, None]), axis=1)[:, :2]
    w = np.take_along_axis(om, i, 1).mean(1)
    V = np.take_along_axis(v, i[:, None, :], 2)
    return w, np.linalg.qr(V)[0]


def inertia_over_rest(mu, delta=DELTA, u=(1., 0, 0)):
    """k^2/(18 x level) for a slow wave: 1 would mean that inertia is rest energy over (1/3)^2"""
    S, u, h = voxel(mu, delta), np.asarray(u), 0.03 * mu
    w = [electron_level([q * h * u], S, [np.sqrt(mu ** 2 + (q * h) ** 2 / 9)])[0][0] for q in (0, 1, 2)]
    c2 = (4 * (w[1] - w[0]) / h ** 2 - (w[2] - w[0]) / (4 * h * h)) / 3
    return 1 / (18 * c2 * mu)


def light_speed(mu, delta=DELTA):
    """light's speed on the contacts, in contacts for a tick. SET BY HAND, once: so that a slow electron's inertia is its rest energy over c^2"""
    return 1 / 3 / np.sqrt(inertia_over_rest(mu, delta))


def push(mu, c):
    """force along the push at whole ticks, in wave number for a tick; the sum is the momentum handed over"""
    n = int(round(T_END / mu))
    t = np.arange(n + 1) * mu
    flat = P_END / F_TOP - RAMP
    up = np.clip((t - HOLD) / RAMP, 0, 1)
    down = np.clip((t - HOLD - RAMP - flat) / RAMP, 0, 1)
    f = np.sin(np.pi / 2 * up) ** 2 * np.cos(np.pi / 2 * down) ** 2
    return f / f.sum() * P_END * mu / c


def cloud_waves(mu, c, cells, cut=9.0):
    """plane waves that make up the cloud: wave numbers that fit the block, and the electron's own waves with spin up along z, no positron in them"""
    L = np.array(cells) * 4 / np.sqrt(3)
    sk = mu / c / (2 * CLOUD)                                                 # spread of the wave number, rms, each direction
    m = [np.arange(-int(cut * sk * q / 2 / np.pi), int(cut * sk * q / 2 / np.pi) + 1) for q in L]
    M = np.stack(np.meshgrid(*m, indexing='ij'), -1).reshape(-1, 3)
    k = 2 * np.pi * M / L
    keep = (k ** 2).sum(1) < (cut * sk) ** 2
    M, k = M[keep], k[keep]
    w, V = electron_level(k, voxel(mu), np.sqrt(mu ** 2 + (k ** 2).sum(1) * c * c))
    ref = np.tile(np.array([1, 0], complex), 8) / np.sqrt(8)                  # the same at every port, spin up
    psi = np.einsum('kab,kcb,c->ka', V, V.conj(), ref) * np.exp(-(k ** 2).sum(1) / (4 * sk ** 2))[:, None]
    psi /= np.sqrt((abs(psi) ** 2).sum())
    return M, k, w, psi, L
