"""Numbers for the energy ledger of the electron on all parts."""
import numpy as np

import ap_nets as nets
from ap_noise import box

ME, HBARC, HBAR = 510998.95, 197.3269804e-9, 6.582119569e-16      # eV, eV m, eV s

for name, net in (("cubic, a film", nets.cubic(3)), ("24 grips, the room of one beat, a film", nets.layer_of_twentyfour())):
    q = box(16, 3)
    lev = np.linalg.eigvalsh(1j * net.bloch(q))
    s = net.start
    K = net.bloch(q)
    up, down = K[:, s[2]:s[3], s[1]:s[2]], K[:, s[1]:s[2], s[0]:s[1]]
    om = np.sqrt(np.clip(np.linalg.eigvalsh(np.conj(np.swapaxes(up, 1, 2)) @ up), 0, None))
    print(f"{name}: filled levels under nought {lev[lev < 0].sum() / len(q):.2f} a voxel, light's rest noise {0.5 * om.sum() / len(q):+.2f}, in units of hbar c over the length in which the net is given"
          f" (spacing {1 if net.count[1] == 3 else 2**0.5:.3f})")

line, lam = 5.87433e-6, 2.8843e-15                                          # hydrogen's 21 cm line: eV, times a second
for name, gap in (("cubic", 2205.0), ("24 grips, the room of one beat", 2259.0)):
    rate = 3 * lam * (gap / line) ** 3
    print(f"{name}: an electron in the upper kind sheds {gap:.0f} eV after some {1 / rate * 1e12:.1f} picoseconds, by the 21 cm line's own rate times the cube of the energies (three ways down)")
for lo, hi, how in ((0.000775, 0.001210, "one mean phase"), (0.000995, 0.001606, "mean of ties")):
    print(f"second electron at 100 GeV, {how}: the first gets {lo * 1e5:.0f} to {hi * 1e5:.0f} MeV, {lo * 1e11 / ME:.0f} to {hi * 1e11 / ME:.0f} times its weight")
k = ME / HBARC
for d in (2.8e-30, 1.616e-35):                                              # two tied voxels; a layer is that over the root of two
    a = 8.4e-5 / 0.05**2 * (k * d / 2**0.5) ** 2
    print(f"24 grips at a spacing of {d:.1e} m: a wave as short as the electron's own length joins levels of unlike sign by {a:.0e} of a charge's plain push, a chance of {a * a:.0e}")
