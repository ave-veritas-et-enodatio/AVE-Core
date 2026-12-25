"""Shared parts for the step 'one voxel, two filters' (section 9YA, lines Q1900 to Q1916).

Lengths in contacts d, beats in c/d, impedances in units of free space, unless a name says otherwise.
Waves of fixed nets, one wave number or one beat at a time. Nothing is stepped in time.
"""
import json
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
for sub in ('map', 'blackbox'):
    sys.path.insert(0, os.path.join(HERE, '..', sub))
from mp_lib import four, dirs, slope, N4                                  # noqa: E402  (the map step's four-port net)

RT3 = np.sqrt(3.0)
NET = four()
C0 = 6 * NET.V / NET.z                                                    # contact capacitor, eps0 d: 4/sqrt3
L0 = 4 / RT3                                                              # ring coil, mu0 d: 4/sqrt3
G = 2 * np.pi * np.linalg.inv(NET.cell).T                                 # rows: steps of the reciprocal lattice

# measured and defined numbers (CODATA 2022; the spacing is this branch's ceiling for four ports)
HBAR, H, Q, C, KB = 1.054571817e-34, 6.62607015e-34, 1.602176634e-19, 299792458.0, 1.380649e-23
MU0, EPS0 = 1.25663706127e-6, 8.8541878188e-12
ALPHA, ME = 7.2973525643e-3, 9.1093837139e-31
Z0 = MU0 * C
LAM = HBAR / (ME * C)
W0 = ME * C ** 2 / HBAR
ES = ME ** 2 * C ** 3 / (Q * HBAR)
MEV = ME * C ** 2 / Q / 1e6
D = 3.5e-29


def rings_of(ks, net=NET):
    """ring sums for many wave numbers at once: K[k, ring, contact]"""
    ks = np.atleast_2d(ks)
    M = np.zeros((len(ks), len(net.rings), len(net.contacts)), complex)
    for r, (st, area, cen) in enumerate(net.rings):
        for q, sg, c in st:
            M[:, r, q] += sg * np.exp(1j * ks @ (net.mid[q] + np.array(c) @ net.cell - cen))
    return M


def closed_form(ks):
    """light's beat on the four-port net, squared"""
    a, b, c = (2 * np.asarray(ks) / RT3).T
    return 0.75 * (3 - np.cos(a) * np.cos(b) - np.cos(b) * np.cos(c) - np.cos(c) * np.cos(a))


def save(name, out):
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    json.dump(out, open(os.path.join(HERE, 'out', name + '.json'), 'w'), indent=1, default=float)
    print(name, json.dumps(out, indent=1, default=float)[:6000])
