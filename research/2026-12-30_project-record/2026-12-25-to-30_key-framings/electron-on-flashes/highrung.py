# If the same trapped electron is watched on a high rung n: jolts of strength k make jumps up and down at a rate (2n+1) times
# that of the lowest rung (matrix elements of a harmonic oscillator, n+1 up, n down). So the same quiet time sets a limit (2n+1) times sharper,
# if single jumps can still be read there and light's own noise in the trap is kept off.
import math
hbar=1.054571817e-34; c=2.99792458e8; eV=1.602176634e-19; GeV=1e9*eV; me=9.1093837e-31
w=2*math.pi*148e9; rate=4.3e-6
toG=lambda k:k*(c/GeV)**2*(hbar/GeV)
for n in (0,100,10000,100000):
    k=rate/(2*n+1)*me*hbar*w/2
    print("rung %6d: k < %.1e GeV^3, energy picked up < %.1e eV/s"%(n,toG(k),2*k/me/eV))
# spontaneous emission: a free electron on rung n falls at n*gamma_c, gamma_c = 4 alpha hbar... in a trap the walls hold it back
al=1/137.036
g=4*al*hbar*w*w/(3*me*c*c)
print("free-space fall from the first rung: %.2f per s (a trap's walls slow it down)"%g)
