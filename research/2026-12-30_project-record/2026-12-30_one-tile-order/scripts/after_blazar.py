"""After the audit, point 8: only the SIZE of the new limit on Kelvin's cells. At which width have the two straight waves of X-rays (3 to 5 keV) from a far blazar parted by a
full turn of phase? phase = (S/2) s^2 k0^3 * integral (1+z)^2 c dz/H, S = 0.0083 (best direction, walls three to one). The limit itself, about 1e-26 m, is the audit's sum."""
import numpy as np
from scipy.integrate import quad
hc = 197.3269804e-9; cH = 299792.458 / 70 * 3.0857e22; S = 0.0083
L = lambda z: cH * quad(lambda x: (1 + x)**2 / np.sqrt(.3 * (1 + x)**3 + .7), 0, z)[0]
for nm, z in (('Mrk 421', .031), ('Mrk 501', .034), ('PG 1553+113, some', .43), ('S5 0716+714, some', .3)):
    for E in (3e3, 5e3): print(f'{nm:20s} z {z}: a phase of 2 pi at {E/1e3:.0f} keV at s = {np.sqrt(2*np.pi*2/(S*(E/hc)**3*L(z))):.1e} m in the best direction')
# published strict limit, visible light, dimension 6: 7 to 8e-18 per GeV^2
k = 7.5e-18 * 1e-18  # per eV^2
print('from the published 7.5e-18 per GeV^2: S/2 s^2 of the order', k * hc**2, 'm^2, s about', f'{np.sqrt(k*hc**2*2/S):.1e} m')
