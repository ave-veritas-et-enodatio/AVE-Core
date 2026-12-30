#!/usr/bin/env python3
"""Simple arithmetic behind the sixth independent check's list (row of waves, hold-time window).
By hand, by the thread that keeps the framings doc. hbar, c and the measured masses are inputs.
Nothing here is a run of the row or of the foam."""
from math import log10, pi, sqrt, exp
hbar=1.054571817e-34; c=2.99792458e8; e=1.602176634e-19; G=6.67430e-11
lP=sqrt(hbar*G/c**3)
def beat_J(d): return hbar*c/d
def beat_eV(d): return beat_J(d)/e
dB=lambda r:20*log10(r)
v=174.1e9; me=510998.95
print("## Two zeros of one scale (R1)")
print(f"174.1 GeV down to 0.511 MeV          {dB(v/me):8.2f} dB")
for d in (3.5e-29,4.0e-29,2.0e-32):
    print(f"one beat at {d:.1e} m = {beat_eV(d):.3e} eV: down to 0.511 MeV {dB(beat_eV(d)/me):7.1f} dB, "
          f"down to 174.1 GeV {dB(beat_eV(d)/v):7.1f} dB")
b=beat_eV(4.0e-29)
for x in (125,139):
    print(f"{x} dB under one beat at 4.0e-29 m    {b*10**(-x/20):.2e} eV = {b*10**(-x/20)/me:.1e} electron weights")
print("28 stages for 110.6 dB:", f"{110.65/28:.2f} dB a stage; at 3.89 dB a stage {110.65/3.89:.1f} stages")
print()
print("## Caps from gravity and what they become at another size (W6)")
for name,cap,p in (("g = 50",43000.,1),("g = 1",305000.,1),("swaps cost only their hop",1.9e11,2)):
    row=[f"{name:28s}"]
    for d in (3.5e-29,1e-31,2e-32):
        row.append(f"{d:.0e} m: {cap*(d/3.5e-29)**p:10.3g}")
    print("  ".join(row))
print()
print("## How well bending and sliding would have to match (W5), at 100 beats and 3.5e-29 m")
print("  quoted from the check, not worked here: 1 part in 1e5 (swaps cost only their hop), 2e7 (g = 1), 1e9 (g = 50)")
print("  worked here on 25 December for the first: 100 beats would slow gravity's waves some 90,000 times too much")
print()
print("## Earth's turning: how rarely a voxel would have to change neighbors")
for d in (3.5e-29,):
    # sliding over the net: strain rate from the Earth's turning in the vacuum's frame, taken as given in the check
    N=8.5e49
    t=d/c
    print(f"  one swap a voxel in {N:.1e} beats = {N*t:.2e} s = {N*t/3.156e7:.2e} years")
print()
print("## Spin on a corner: two ways of counting (W8)")
print(f"  37,000 whole turns' worth -> by the hold's own definition 37,000 / 2 pi = {37000/(2*pi):.0f} beats")
print()
print("## Hold needed (R4)")
print("  one bubble moved alone, neighbors clamped: 8 to 15 times light's hold")
print("  all bubbles free:                          15 to 30 times")
