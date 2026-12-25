"""Q1674, the other side of it: where can a tiny swing come from without setting a coupling by hand?  Waves that run along lines against waves that run in all directions."""
import numpy as np
from scipy.special import ellipk
# net electron on a line: E^2 = sin^2 k + D^2 (hops); a coupling g makes its own swing where 1/g = mean of 1/E
line = lambda D: 2/np.pi*ellipk(1/(1 + D*D))/np.sqrt(1 + D*D)
for D in (1e-2, 1e-4): 
    k = np.linspace(0, np.pi/2, 2000001); y = 1/np.sqrt(np.sin(k)**2 + D*D); print(f"check at swing {D}: closed form {line(D):.6f}, summed {np.trapezoid(y, k)/(np.pi/2):.6f}")
def I(D): return 2/np.pi*np.log(4/D)                                           # the closed form for a small swing
for D in (9.06e-17, 2.59e-19):
    g = 1/I(D); d = .01; D2 = 4*np.exp(-np.pi/2/(g*(1+d)))
    print(f"swing {D:.2e} of a beat: on lines it asks for a coupling of {g:.4f} hops; one per cent more coupling makes the swing {D2/D:.2f} times as large")
print("in all directions (hops.py): a threshold at 1.0981 hops, and the same swing asks for a coupling within 7e-32 of it")
print("a force that grows slowly toward long distance (color is the known case) makes a level exp(-2 pi / (b x strength)) under the grain's: for 9.06e-17 b x strength =", round(2*np.pi/np.log(1/9.06e-17), 3))
