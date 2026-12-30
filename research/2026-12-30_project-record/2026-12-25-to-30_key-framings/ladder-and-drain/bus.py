#!/usr/bin/env python3
"""A black hole as a terminated bus (asked 16:24 Pacific): the ohms that send back at most 0.35 percent."""
from math import sqrt,log10,pi
Z0=376.730; p=0.0035; g=sqrt(p)
print(f"0.35 percent of the power = {g*100:.1f} percent of the wave = {-10*log10(p):.1f} dB return loss")
print(f"edge between {Z0*(1-g)/(1+g):.0f} and {Z0*(1+g)/(1-g):.0f} ohms")
hbar=1.054571817e-34;c=2.99792458e8;G=6.6743e-11;k=1.380649e-23;M=10*1.98847e30
print(f"glow of a ten-sun hole {hbar*c**3/(8*pi*G*M*k):.2e} K")
print(f"open end: comes back upright (+1); shorted: upside down (-1); 377 ohms: nothing")
