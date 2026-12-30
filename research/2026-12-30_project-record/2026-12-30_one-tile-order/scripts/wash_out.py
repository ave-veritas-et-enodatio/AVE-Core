"""CORRECTION, 2026-12-30, 16:45 UTC. The audit thread found that one burst can't limit the parting of light's two STRAIGHT waves. This runs its
argument again from scratch.
Light starts straight-polarized at an angle to the faster of the two straight waves. The part along that wave keeps its polarization for good.
Only the part at 45 degrees gets mixed. So what is left after a complete wash is |cos(2 angle)|, and nobody knows the angle.
Phase between the two waves: a (E/800 keV)^3. Band 250 to 800 keV, number of photons as E^-n. Lossless, small signal."""
import numpy as np
E = np.linspace(250, 800, 20001); th = np.linspace(0, np.pi / 2, 18001)[:-1]; x = (E / 800)**3
def mixed(a, n): w = E**-float(n); w = w / w.sum(); return complex((w * np.exp(1j * a * x)).sum())
def left(a, n, top=1.0): m = abs(mixed(a, n)); return top * np.sqrt(np.cos(2 * th)**2 + (np.sin(2 * th) * m)**2)
print('share of all starting angles at which a source still shows more than p after a complete wash (nothing left of the mixed part)')
for top in (1.0, .7):
    print(f'   source {top:.0%} polarized:', {p: round(float((top * np.abs(np.cos(2 * th)) > p).mean()), 3) for p in (.33, .6)})
print('what is left at the worst angle (45 degrees), by the phase spread over the band and by the fall of the spectrum E^-n')
for spread in (1, 2, 4, 8, 20):
    a = spread * np.pi / (1 - x[0]); print(f'   spread {spread:2d} pi:', {n: round(abs(mixed(a, n)), 2) for n in (1, 2, 2.5, 3)})
print('share of angles left above 0.33, by the phase spread (n = 2.5):', {s: round(float((left(s * np.pi / (1 - x[0]), 2.5) > .33).mean()), 3) for s in (1, 2, 4, 8, 20, 100)})
print('for a hand the two waves are round, the angle itself turns, and every starting angle washes out alike: left is', round(abs((E**-2.5 / (E**-2.5).sum() * np.exp(1j * 20 * np.pi * (E / 800)**2)).sum()), 3), 'at a spread of about 20 pi')
