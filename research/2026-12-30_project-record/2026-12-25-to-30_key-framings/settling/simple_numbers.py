"""Simple numbers of the settling test (test 17) and of the page on line 3 under strain, worked again.
Claude's own check for the framings doc, 2026-12-28 (UTC). Constants are CODATA values; nothing is read from the lanes' files.
Run: python3 -I simple_numbers.py"""
from math import pi, sqrt, log

h = 6.62607015e-34; hbar = h/(2*pi); c = 299792458.0; G = 6.67430e-11
e = 1.602176634e-19; me = 9.1093837e-31; alpha = 1/137.035999
Mpc = 3.0857e22; ly = 9.4607e15; Msun = 1.98847e30

a = 1e-31                       # voxel width we quote, m (nobody has measured it)
rho = 5.25e-10                  # dark energy's level, J/m^3 (measured)
beat = hbar*c/a                 # energy of one beat at that width
N = 11.65*beat                  # light's noise in one voxel, in Kelvin's foam (the lane's 11.65 beats)
print("light's noise per voxel      %.3g J" % N)
print("dark energy per voxel        %.3g J" % (rho*a**3))
print("ratio                        %.2g" % (N/(rho*a**3)))

# if growth read the noise: how fast would space double
r = N/a**3
H = sqrt(8*pi*G*r/(3*c**2))
print("noise as a level             %.3g J/m^3, doubling every %.3g s" % (r, log(2)/H))

# leftovers, against the measured level
H0 = 67.4e3/Mpc
tb = a/c
print("one beat                     %.3g s; H0 = %.3g /s" % (tb, H0))
for name, k in (("softest law (hardness 0.49)", 0.49), ("film 1 N, vapor", 0.56), ("stiff 10.4", 10.4), ("stiffest 300", 300.)):
    # a voxel one beat late: the foam is stretched by 3 H t in room, pulls with k*N*3*H*t per voxel room (small change)
    late = k*N*3*H0*tb/(rho*a**3)
    print("  one beat late, %-26s %.2g times the measured level" % (name, late))
R = c/H0
print("horizon                      %.3g m = %.3g billion light-years" % (R, R/ly/1e9))
R = 14.5e9*ly
for s in (0.05, 0.1, 0.5, 1.0, 5.4):     # skin tension in units N/a^2
    # Laplace: a skin presses with 2 sigma/R
    p = 2*s*N/a**2/R
    print("  skin of %.2f N per a^2 presses with %.2g times the measured level" % (s, p/rho))
print("skin share of a ball         3a/R = %.2g" % (3*a/R))
# how far that squeezes one port: strain in width = p v /(3 k N)
for s, k in ((1.0, 2.0), (3.4, 4.7)):
    p = 2*s*N/a**2/R
    print("  squeeze of a voxel's width %.2g (skin %.1f, hardness %.1f)" % (p*a**3/(3*k*N), s, k))

# light that fills space pushes with a third of its level; the foam's answer pulls
u_cmb = 4.17e-14
print("a third of the oldest light  %.3g J/m^3, against dark energy %.2g" % (u_cmb/3, u_cmb/3/rho))

# strewn by chance: sqrt(number)/number of voxel-beats inside the horizon in four dimensions
n4 = (4*pi/3*(c/H0)**3)*(1/H0)/(a**3*tb)
print("voxel-beats in one Hubble 4-volume %.2g, strewn share %.2g, as a level %.2g of the measured one"
      % (n4, 1/sqrt(n4), N/a**3/sqrt(n4)/rho))

# one wall 1 per cent harder; the ledger
print("one wall: in 7249, stored 7233, out 15.7 -> gap %.1f J" % (7249-7233-15.7))
print("all walls: in %.0f (1 per cent of N), stored 36683, out 147 -> gap %.0f J" % (0.01*N, 0.01*N-36683-147))
hexa, sq = 3*sqrt(3)/2, 1.0
print("one hexagon's share of a Kelvin voxel's own walls (4 hexagons + 3 squares): %.3f -> %.0f J" % (hexa/(4*hexa+3*sq), 0.01*N*hexa/(4*hexa+3*sq)))
print("area -0.43, span +0.15 -> capacity %.2f per cent" % (100*((1-0.0043)/(1+0.0015)-1)))
print("gap 1 per cent wider: echo %.2f per cent of the amplitude, %.2g of the energy" % (100*0.01/2.01, (0.01/2.01)**2))

print("\n--- line 3 under strain")
Ec = me**2*c**3/(e*hbar)
lbar = hbar/(me*c)
Ey = sqrt(alpha)*me*c**2/(e*lbar)
print("field that tears out pairs   %.3g V/m;  books' yield %.3g V/m = %.4f of it" % (Ec, Ey, Ey/Ec))
GM = G*1.4*Msun/c**2
print("neutron star, 1.4 Suns, 12 km: offset %.3f, books' strain 7GM/(c^2 R) = %.2f" % (GM/12e3, 7*GM/12e3))
g = 46.6e9/510998.95
print("SLAC electrons 46.6 GeV: gamma %.3g, head on they see a pulse %.3g times stronger" % (g, 2*g))
print("  strain 3.5 in their view -> %.3g V/m in the lab, %.2g times below the yield" % (3.5*Ey/(2*g), 2*g/3.5))
print("CERN's crystals, 8.4 on the books' scale = %.2f of the pair field" % (8.4*Ey/Ec))
# invariants: run after a lone wave and its strength falls
for b in (0.9, 0.99, 0.9999):
    print("  run after a lone wave at %.4f c: its field falls to %.4f; E^2-c^2B^2 stays 0" % (b, sqrt((1-b)/(1+b))))
print("lead nuclei at CERN cross in  %.2g s" % (2*7e-15/2700/c*1.0))
