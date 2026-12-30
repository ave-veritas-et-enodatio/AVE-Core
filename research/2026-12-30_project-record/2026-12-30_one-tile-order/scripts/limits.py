"""Size limits from light, for each order. All use W(k)/k^2 = 1 - B(ks)^2 +- (S/2)(ks)^2 +- 2h(ks): lag B, split S, hand h.
Path through a growing universe: flat, H0 = 70 km/s/Mpc, 0.3 matter (a choice; the size limit moves with its square root).
CORRECTED 2026-12-30, 16:45 UTC: the part on the SPLIT gives NO limit. One burst of unknown angle stays polarized at most angles, however far the two
straight waves part (found by the audit thread, shown in wash_out.py). Its lines are kept only to show what was wrong. Lag and hand aren't touched."""
import numpy as np, json
from scipy.integrate import quad
hc = 197.3269804e-9                      # eV m (hbar c)
GEV = 1e-9                               # one per GeV is 1e-9 per eV
c_H = 299792.458 / 70 * 3.0857e22        # Hubble length in m
def path(z, p): return c_H * quad(lambda x: (1 + x)**p / np.sqrt(0.3 * (1 + x)**3 + 0.7), 0, z)[0]
B = {'plain cubes': 0.0519, "Kelvin's cells": 0.0238, 'twelve-sided cells': 0.0230, 'two-kinds cells (A15)': 0.0233, 'icosahedral, two bricks': 0.0250, 'foam as it fell': 0.0532, '3D one-shape order (width of one of its cubes)': 0.0519}
S = {"Kelvin's cells": 0.0083, 'two-kinds cells (A15)': 0.0024, '3D one-shape order, lopsided': 0.003, 'icosahedral box 3/2': 3.2e-5, 'icosahedral box 5/3': 3.1e-5}
print('lag: widest part the Crab allows for any handoff rule, scaled from 3.65e-31 m at B = 0.0532 (test 11)')
for k, v in B.items(): print(f'   {k:48s} {3.65e-31 * np.sqrt(0.0532 / v):.2e} m')
print('split, NO LIMIT (see wash_out.py), sizes at which light at 45 degrees starts to wash out: phase between the two straight waves = (S/2) s^2 k0^3 * integral (1+z)^2 c dz/H; washed out if it differs by more than pi over the band')
for name, z, E1, E2 in (('GRB 061122, best redshift', 1.33, 250e3, 800e3), ('GRB 061122, lowest redshift (90 percent)', 0.57, 250e3, 800e3), ('Crab nebula', None, 200e3, 800e3)):
    L = path(z, 2) if z else 2000 * 3.0857e16; d = (E2 / hc)**3 - (E1 / hc)**3; lim = np.pi * 2 / (L * d)
    print(f'  {name}: S s^2 < {lim:.2e} m^2'); [print(f'      {k:44s} s < {np.sqrt(lim / v):.1e} m') for k, v in S.items()]
print('hand: angle = h s k0^2 * integral (1+z) c dz/H ; straight light is washed out if it differs by more than pi/2 over the band')
lims = {'GRB 061122 as published, xi < 3.4e-16': 3.4e-16 * hc / 1.2209e28, 'four bursts by direction, 7e-35 per GeV': 7e-35 * GEV * hc, 'the weakest of them, 2e-34 per GeV': 2e-34 * GEV * hc}
for nm, z in (('mine, GRB 061122 at redshift 1.33', 1.33), ('mine, at redshift 0.57', 0.57)): lims[nm] = np.pi / 2 / (path(z, 1) * ((800e3 / hc)**2 - (250e3 / hc)**2))
for nm, x in lims.items(): print(f'   {nm:42s} h s < {x:.1e} m')
top = lims['the weakest of them, 2e-34 per GeV']
for h in (5e-4, 1e-10): print(f'      with the weakest limit, a hand of {h}: s < {top / h:.1e} m (Planck length 1.6e-35 m)')
print(f'      a part of 1e-31 m may have a hand of at most {top / 1e-31:.1e}; a part of one Planck length at most {top / 1.616e-35:.1e}')
print('skew at (ks)^2, cubes 0.0555, for green light (500 nm) and a part of 1e-31 m:', f'{0.0555 / 2 * (2 * np.pi / 5e-7 * 1e-31)**2:.1e}', '; measured limit 1e-18')
print('           icosahedral order, next power:', f'{4e-4 * (2 * np.pi / 5e-7 * 1e-31)**4:.1e}')
print('unevenness of lopsided parts in the one-shape order over one wavelength of green light: about', f'{0.1 * (1e-31 / 5e-7)**2:.0e}')
