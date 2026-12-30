"""What the farthest light says about cut lines: a cut rate as a leak in the circuit. Written for the second reading, 2026-12-30.
Lines of one kind that are cut at the rate g (each wall loses its lines once in 1/g) make a wave's height fall as exp(-g t/2), because only
half of the wave's energy sits in that kind. Electric lines: g = leak/eps0, a conductor beside each capacitor. Magnetic lines: g = resistance/mu0, a resistor
in series with each coil. If both kinds are cut at the rate g, the height falls as exp(-g t). Plain textbook line theory, lossy, small signal. Nothing steps in time.
Run: python3 leak.py"""
from math import pi, sqrt
import cmath
c, Z0 = 299792458.0, 376.730313; eps0, mu0 = 1/(Z0*c), Z0/c; year = 3.15576e7
D = 1.3e26; t = D/c; g = 2/t                                   # height down to 1/2.7 over D
print('the light has run %.3g m = %.2f billion years' % (D, t/year/1e9))
print('one kind cut: each wall loses its lines once in %.2f billion years (or less often)' % (1/g/year/1e9))
print('  electric lines: a leak of %.2e siemens for each meter, across the capacitors' % (g*eps0))
print('  magnetic lines: %.2e ohm for each meter, in series with the coils' % (g*mu0))
print('both kinds cut alike: once in %.2f billion years' % (t/year/1e9))
w = 2*pi*c/5e-7; k = cmath.sqrt(complex(w*w, w*g))/c           # check against the full law w^2 + i w g = c^2 k^2, green light
print('check, height left after D by the full law: %.6f, wanted %.6f' % (cmath.exp(1j*(k - w/c)*D).__abs__(), 1/2.718281828))
print('a wall of 1e-31 m: capacitor %.1e F, beside it a leak of %.1e S' % (eps0*1e-31, g*eps0*1e-31))
