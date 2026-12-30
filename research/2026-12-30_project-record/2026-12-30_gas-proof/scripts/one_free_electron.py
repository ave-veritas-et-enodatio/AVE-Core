"""Added 2026-12-30, 16:05 UTC, to back two boxes of the limit cards: on a net of cubes that stands still, how far do long waves miss
known physics? Light: beat^2 = (2c/a)^2 sum sin^2(k a/2). One free electron, two ways, in units where c = hbar = 1:
plain (extra copies left in) E^2 = sum (sin(k a)/a)^2 + m^2; with stages that lift the extra copies (Wilson's way) E^2 = sum (sin(k a)/a)^2 + (m + sum(1-cos(k a))/a)^2.
The weight m is put in by hand. Closed formulas, no fit.
My first card said "misses grow with the square" for the electron. That is WRONG for a lone electron made Wilson's way: there they grow in step."""
import numpy as np
n = np.array([1, 2, 3.])/np.sqrt(14); m = 1.0; k = 1.0*n
light = lambda a: np.sqrt(np.sum((2/a*np.sin(k*a/2))**2))/np.linalg.norm(k) - 1
def electron(a, lift):
    w = lift*np.sum(1 - np.cos(k*a))/a; return np.sqrt(np.sum((np.sin(k*a)/a)**2) + (m + w)**2)/np.sqrt(k@k + m*m) - 1
print("step x wave number   light's pace off by   electron's energy off by: extra copies left in, copies lifted")
for a in (0.1, 0.05, 0.025, 0.0125): print("   %7.4f          %+.2e             %+.2e             %+.2e" % (a, light(a), electron(a, 0), electron(a, 1)))
print("halve the step: light's miss falls %.2f times, the electron's %.2f times and %.2f times" % (light(0.025)/light(0.0125), electron(0.025, 0)/electron(0.0125, 0), electron(0.025, 1)/electron(0.0125, 1)))
