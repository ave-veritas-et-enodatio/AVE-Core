"""Whole-number points of space-time: how many partners one step away does each event have, up to a reach T in time?
Partners at length one across: x^2 + y^2 + z^2 - t^2 = 1. All of them are alike under the turns and boosts, so a rule that
picks no state of rest has to use all or none."""
import numpy as np
def r3(n):
    m = int(n**.5) + 1; c = 0; x = np.arange(-m, m + 1); s = (x[:, None]**2 + x[None]**2).ravel(); s = s[s <= n]; z2 = n - s; z = np.rint(np.sqrt(z2)).astype(int); ok = z * z == z2; return int((ok * np.where(z == 0, 1, 2)).sum())
tot = 0; marks = {0, 1, 3, 10, 30, 100, 300}
for t in range(0, 301):
    tot += r3(1 + t * t) * (1 if t == 0 else 2)
    if t in marks: print(f'reach {t:4d} steps: {tot:9d} partners, over reach squared {tot / max(t, 1)**2:.2f}')
hc = 197.3269804e-9 * 1.602176634e-19; print('smallest push such a lattice can give: 2 pi hbar c / s =', f'{2 * np.pi * hc / 1e-31:.2e} J at 1e-31 m')
