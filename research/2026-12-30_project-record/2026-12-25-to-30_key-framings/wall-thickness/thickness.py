# Kelvin's foam, one thickness for all walls against one share of each wall's own distance.
# Voxels are perfect conductors, the field lives in the gaps only.
import numpy as np
a=1.0; V=8*2**.5*a**3
Ah=1.5*3**.5*a*a; Dh=6**.5*a; As=a*a; Ds=2*2**.5*a
print("sum A D n_z^2 / V, has to be 1:",(4*Ah*Dh+3*As*Ds)/3/V)
def eps(th,ts): return (4*Ah*Dh**2/th+3*As*Ds**2/ts)/3/V
def mu0th(th,ts): return (4*Ah*th+3*As*ts)*2/3/V      # field along each wall as applied, no give
s=0.02
v0=1/np.sqrt(eps(s*Dh,s*Ds)*mu0th(s*Dh,s*Ds)); t=s*Dh
v1=1/np.sqrt(eps(t,t)*mu0th(t,t))
print("speed with one share, of light in the gaps:",v0," with one thickness:",v1," change in percent:",100*(v1/v0-1))
# how much light without order asks: scatter goes as sigma^2 d^3, fixed by the checked pair of figures
lp=1.616e-35
for d0,s0 in ((3.5e-29,5e-12),(1e-31,3e-8)):
    for sig in (0.1,0.15,0.2,0.3):
        d=d0*(s0/sig)**(2/3); print(d0,"spread",sig,"-> voxels under",d,"m =",round(d/lp,3),"Planck lengths")
