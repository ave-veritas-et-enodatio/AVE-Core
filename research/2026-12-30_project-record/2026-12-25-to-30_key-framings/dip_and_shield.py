"""Own checks for the 10:21 Pacific message (skin effect, shape of the bias)."""
from math import pi, log, log10, exp
me=0.51099895e-3; v=246.21965; mh=125.2; hbarc=1.973269804e-16
L=hbarc/me
print("electron's own length %.4g m"%L)
# dip of the bias where an electron at rest sits: dphi = -(me/v) rho / mh^2, rho ~ 1/L^3 (order of size only)
rho=(me)**3
print("dip of the bias over the electron's own length: about %.1e of the bias"%((me/v)*rho/mh**2/v))
# leak through a wall t skin depths thick: exp(-t)
leak=me*2**.5/v
print("leak %.4g -> %.2f skin depths, %.1f dB"%(leak,-log(leak),-20*log10(leak)))
