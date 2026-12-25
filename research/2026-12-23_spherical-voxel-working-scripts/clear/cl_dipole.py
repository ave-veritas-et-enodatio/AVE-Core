"""If the weight stands a quarter turn from the second tie, does the electron show an electric dipole? (added after)

For long waves the second tie is (r s/2) D^2 between the halves, D the slope with light's links. Beside a weight beta m a quarter turn away it reads
i beta gamma5 (r s/2) D^2. By head: D^2 = (sigma.D)^2 + e sigma.B, and the part (sigma.D)^2 can be turned away by a turn of the amplitudes that costs
(r s/4) e beta Sigma.E. That is an electric dipole of r s/4 times the charge.
Checked here on a line: an electron of weight 1 in a lopsided potential V(z), 4 numbers a place, plane waves up to a cut. The mean of the tie's term in
each of the lowest states above nought is set beside the mean of (r s/4) beta Sigma_z dV/dz in the same state. They have to be one number.
Writes out/dipole.json."""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
SZ = np.diag([1.0, -1.0]).astype(complex)
ONE, NIL = np.eye(2), np.zeros((2, 2))
BETA = np.block([[ONE, NIL], [NIL, -ONE]]).astype(complex)
G5 = np.block([[NIL, ONE], [ONE, NIL]]).astype(complex)
ALPHA = np.block([[NIL, SZ], [SZ, NIL]])
SIGMA = np.block([[SZ, NIL], [NIL, SZ]])


def main(box=20.0, cut=60, rs=1.0):
    n = np.arange(-cut, cut + 1)
    p = 2 * np.pi * n / box
    q = 2 * np.pi / box
    size = len(n)
    waves = {1: 0.30, 2: 0.22j, 3: 0.15 - 0.1j}                          # V(z) = sum c e^{i j q z} + its mirror: no middle about which it is even
    V = np.zeros((size, size), complex)
    dV = np.zeros((size, size), complex)
    for j, c in waves.items():
        for a in range(size):
            if 0 <= a - j:
                V[a, a - j] += c
                dV[a, a - j] += 1j * j * q * c
            if a + j < size:
                V[a, a + j] += np.conj(c)
                dV[a, a + j] += -1j * j * q * np.conj(c)
    H = np.kron(np.diag(p), ALPHA) + np.kron(np.eye(size), BETA) + np.kron(V, np.eye(4))
    tie = np.kron(np.diag(rs / 2 * p ** 2), 1j * BETA @ G5)
    dipole = np.kron(dV, rs / 4 * BETA @ SIGMA)                         # the charge's energy is V, so its force is -dV/dz
    lev, vec = np.linalg.eigh(H)
    up = np.where(lev > 0)[0][:12]
    rows = []
    for g in range(0, 12, 2):                                           # two states lie together: spin up and spin down
        v = vec[:, up[g:g + 2]]
        a, b = (np.sort(np.linalg.eigvalsh(v.conj().T @ X @ v)) for X in (tie, dipole))
        rows.append(dict(level=float(lev[up[g]]), tie=a.tolist(), dipole=b.tolist(), dipole_turned=(-b[::-1]).tolist()))
        print(f"level {lev[up[g]]:+.6f} and {lev[up[g + 1]]:+.6f}: tie {a[0]:+.6e} {a[1]:+.6e}   dipole {b[0]:+.6e} {b[1]:+.6e}")
    spin = [float(np.real(np.trace(vec[:, up[g:g + 2]].conj().T @ tie @ vec[:, up[g:g + 2]] @ (vec[:, up[g:g + 2]].conj().T @ np.kron(np.eye(size), SIGMA) @ vec[:, up[g:g + 2]]))) /
                  np.trace(vec[:, up[g:g + 2]].conj().T @ dipole @ vec[:, up[g:g + 2]] @ (vec[:, up[g:g + 2]].conj().T @ np.kron(np.eye(size), SIGMA) @ vec[:, up[g:g + 2]])).real) for g in range(0, 12, 2)]
    print("tie over dipole, with the spin's own sign:", [f"{x:+.9f}" for x in spin])
    LIMIT = 4.1e-32                                                     # m times the charge: 4.1e-30 e cm (Roussy and others, 2023)
    most = 4 * LIMIT
    print(f"dipole r s/4 under {LIMIT:.1e} m: r s under {most:.2e} m")
    json.dump(dict(rows=rows, ratio=spin, limit=LIMIT, most_rs=most), open(os.path.join(OUT, "dipole.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
