"""Own checks for the 10:32 Pacific message (foam seams, three-phase power)."""
from math import pi, sin, acos, degrees
def ripple(n,N=2000):
    p=[sum(sin(2*pi*t/N-2*pi*k/n)**2 for k in range(n)) for t in range(N)]
    s=[sum(sin(2*pi*t/N-2*pi*k/n) for k in range(n)) for t in range(N)]
    return max(p)-min(p), max(abs(x) for x in s)
for n in (1,2,3,4,5): print("%d evenly spaced phases: power swings by %.3f, neutral current at most %.3f"%((n,)+ripple(n)))
print("angle between two seams at a foam corner: %.2f degrees"%degrees(acos(-1/3)))
# in any foam where 3 cells share an edge and 4 share a corner: V corners, E=2V edges; Euler for cells: C - F + E - V = 0 (periodic box) -> F = C + V
# faces per cell f = 2F/C ; Kelvin: V/C = 6 -> F/C = 7 -> f = 14 ; Weaire-Phelan: V/C = 5.75 -> f = 13.5
for name,v in (("Kelvin",6.0),("Weaire-Phelan",5.75)): print("%s: %.2f neighbors for each cell, %.2f corners and %.2f seams for each cell"%(name,2*(1+v),v,2*v))
