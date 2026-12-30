"""Simple numbers behind the list "What could still be measured" (framings doc, second tab), worked by hand on 2026-12-27, Pacific."""
from math import pi, sqrt
c, hbar, e, eps0, kB, me, G = 2.99792458e8, 1.054571817e-34, 1.602176634e-19, 8.8541878128e-12, 1.380649e-23, 9.1093837e-31, 6.6743e-11
lP = sqrt(hbar * G / c**3); EP = sqrt(hbar * c**5 / G) / e; a = 1e-31; pc = 3.0857e16
print('1  size from arrival times (LHAASO, GRB 221009A): E2 > 6e-8 Planck energies. Ladder: v = c(1 - (ka)^2/8), their form: v = c(1 - 3/2 (E/E2)^2)')
print('   a <', sqrt(12) * hbar * c / e / (6e-8 * EP), 'm')
print('2  pace from voxel to voxel: independent voxels, pace off by d at the same ohms. Light thrown off per meter = k^4 a^3 d^2 / (3 pi)')
k = 3.7e15 * e / (hbar * c); D = 9e3 * pc
for w, name in ((a, '1e-31 m'), (10 * lP, '10 Planck lengths')):
    print('   voxels of', name, ': d <', sqrt(3 * pi / (k**4 * w**3 * D)))
print('   way in light years', D / 9.4607e15)
print('3  strongest laser, 1e23 W/cm2: field', sqrt(2 * 1e27 / (eps0 * c)), 'V/m; pair field', me**2 * c**3 / (e * hbar), 'V/m; ratio', me**2 * c**3 / (e * hbar) / sqrt(2e27 / (eps0 * c)))
print('   a pair:', 2 * me * c**2, 'J')
print('4  weight of 4.6 J:', 4.6 / c**2 * 9.80665, 'N')
f = lambda Z, A: Z / A * 5.48579909e-4
print('5  electrons in atoms: share of the weight, titanium', f(22, 47.867), 'platinum', f(78, 195.084), '; two metals alike to 2.7e-15 -> electrons alike to', sqrt(2.3**2 + 1.5**2) * 1e-15 / (f(22, 47.867) - f(78, 195.084)))
print('   a falling electron gains', me * 9.80665, 'J a meter')
print('6  warmth per acceleration', hbar / (2 * pi * c * kB), 'K per m/s2; electron in 1 GV/m:', e * 1e9 / me, 'm/s2,', hbar * e * 1e9 / me / (2 * pi * c * kB), 'K; the field gives it', e * 1e9, 'J a meter')
print('7  halves trade places', 2 * me * c**2 / (2 * pi * hbar), 'times a second')
H = 67.4e3 / 3.0857e22 * 3.15576e7
print('8  1/137 by the year: |drift| <', (1.8 + 2 * 2.5) * 1e-19, 'a year at 2 sigma; space grows by', H, 'a year in length; ratio', 6.8e-19 / H)
print('9  walls: light evener than 2e-18; unevenness of the pull <', 2e-18 / .75, 'to', 2e-18 / .51)
print('10 hardest ray, 3.2e20 eV:', 3.2e20 * e, 'J;  an electron struck: 2.8e-19 m =', 2.8e-19 / a, 'voxels')
print('11 x-ray laser: 7e4 times the count is', sqrt(7e4), 'times the slowing')
print('12 black hole edge: 0.35 percent of the power is', sqrt(.0035), 'of the swing; ohms', 377 * (1 - sqrt(.0035)) / (1 + sqrt(.0035)), 'to', 377 * (1 + sqrt(.0035)) / (1 - sqrt(.0035)))
