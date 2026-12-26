"""Do endless rows of voxels through a foam have half a unit at an end, if walls hold as their area says (Q2079, Q2080)?

Usage: re_half.py <even|flat|alike> <kelvin|seed of the foam> <path> [states kept] [patience]
  even    contacts resist twisting as firmly as sliding and roll freely; strength goes as area times r squared
  flat    walls glued evenly over their area: sliding, twisting and rolling as the wall's own width says
  alike   even contacts, all of one strength (a check: this is the straight row of 1987 seen in other frames)
The row is a random path of eight walls, repeated without end. It is relaxed as in section 9CB, from random complex numbers; then film is
run backwards twice: -1 is half a unit at an end, +1 is none. `memory` near 1 means that the row is of two minds and the sign says nothing.
"""
import sys

import numpy as np
import scipy.linalg as sla

import re_common as re
from re_common import rw


def relax(H, keep, seed, patience=1):
    """Lowest state of an endless row with the given contacts (nine by nine tables, one after the other), as in rw_rows.endless."""
    p = len(H)
    rng = np.random.default_rng(seed)
    B = []
    for _ in range(p):
        t = rng.normal(size=(1, 3, 1)) + 1j * rng.normal(size=(1, 3, 1))
        B.append(t / np.linalg.norm(t))
    weights = [np.ones(1) for _ in range(p)]
    for tau, count in ((0.1, 400 * patience), (0.03, 500 * patience), (0.01, 800), (0, 40)):
        full = [sla.expm(-tau * h).reshape(3, 3, 3, 3) for h in H]
        half = [sla.expm(-tau / 2 * h).reshape(3, 3, 3, 3) for h in H]
        for step in range(count):
            layers = [(half if step == 0 else full, 0), (full, 1)] + ([(half, 0)] if step == count - 1 else [])
            for gates, start in layers:
                for i in range(start, p, 2):
                    j = (i + 1) % p
                    pair = np.tensordot(B[i], B[j], (2, 0))
                    pair = np.tensordot(gates[i], pair, ((2, 3), (1, 2))).transpose(2, 0, 1, 3)
                    a, _, _, b = pair.shape
                    whole = (weights[i][:, None, None, None] * pair).reshape(3 * a, 3 * b)
                    try:
                        _, s, v = sla.svd(whole, full_matrices=False, lapack_driver="gesdd", check_finite=False)
                    except np.linalg.LinAlgError:
                        _, s, v = sla.svd(whole, full_matrices=False, lapack_driver="gesvd", check_finite=False)
                    m = min(keep, int((s > 1e-9 * s[0]).sum()))
                    s = s[:m] / np.linalg.norm(s[:m])
                    B[j] = v[:m].reshape(m, 3, b)
                    weights[j] = s
                    new = np.tensordot(pair, B[j].conj(), ((2, 3), (1, 2)))
                    B[i] = new / np.sqrt(np.linalg.norm(weights[i][:, None, None] * new) ** 2)
    return B, weights


def run(kind, which, path, keep, patience):
    f = re.foam(which)
    way = re.Walls(f).path(np.random.default_rng(1000 * (0 if which == "kelvin" else int(which) + 1) + path), 8, closed=True)
    strength, twist, roll, H = [], [], [], []
    for w, area in way:
        s, x, y = re.flat_wall(w, area)
        if kind != "flat":
            x, y = 1., 0.
        strength.append(1. if kind == "alike" else s)
        twist.append(x)
        roll.append(y)
        H.append(rw.contact(re.straight(w), x, y))
    strength = np.array(strength) / np.mean(strength)
    H = [s * h for s, h in zip(strength, H)]
    B, weights = relax(H, keep, 11 + path, patience)
    same, sign = rw.backward_twice(B, weights)
    left = rw.memory(B)
    p = len(H)
    energy, standing = 0., 0.
    for i in range(p):
        w = weights[i][:, None, None] * B[i]
        rho = np.einsum("asb,atb->st", w, w.conj())
        standing = max(standing, float(np.linalg.norm([np.real(np.trace(rho @ a)) for a in re.L])))
        two = np.tensordot(w, B[(i + 1) % p], (2, 0))
        acted = np.tensordot(H[i].reshape(3, 3, 3, 3), two, ((2, 3), (1, 2))).transpose(2, 0, 1, 3)
        energy += float(np.real(np.vdot(two, acted))) / p
    s = weights[0][: 2 * (len(weights[0]) // 2)]
    out = dict(kind=kind, foam=which, path=path, keep=keep, patience=patience, strength=strength, twisting=twist, rolling=roll, backward_twice=sign, reads_same_backward=same,
               memory_after_one_repeat=left, standing_unit=standing, energy_per_contact=energy, largest_weights=weights[0][:6],
               unpaired_share=float(np.sum((s[0::2] - s[1::2]) ** 2) / np.sum((s[0::2] + s[1::2]) ** 2)))
    re.save("half_%s_%s_%d%s.json" % (kind, which, path, "" if keep == 32 else "_%d" % keep), out)
    print(kind, which, path, "sign %.4f same %.6f memory %.3f standing %.3f strengths %s twist %s" % (
        sign, same, left, standing, np.round(strength, 2), np.round(twist, 2)))


if __name__ == "__main__":
    k, w, p = sys.argv[1:4]
    run(k, w, int(p), int(sys.argv[4]) if len(sys.argv) > 4 else 32, int(sys.argv[5]) if len(sys.argv) > 5 else 1)
