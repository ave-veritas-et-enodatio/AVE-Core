"""How much of the electron's spin is in the energy going round in its own electric and magnetic field?
Static Coulomb field and a point magnetic moment (g = 2), outside radius R. Angular momentum density r x (E x B)/(mu0 c^2).
L(R) = q m mu0/(6 pi R) ... checked by a direct integral."""
from math import pi, sin
hbar=1.054571817e-34; e=1.602176634e-19; me=9.1093837e-31; c=299792458.0; mu0=1.25663706127e-6; eps0=8.8541878188e-12
mom=e*hbar/(2*me)            # g = 2
Lc=hbar/(me*c)
def direct(R,nr=4000,nth=400):
    # integrate r sin(th) * S_phi/c^2 over the outside of R, with u = R/r
    s=0.0
    for i in range(nr):
        u=(i+.5)/nr; r=R/u; dr=R/u**2/nr
        for j in range(nth):
            th=(j+.5)*pi/nth
            E=e/(4*pi*eps0*r*r); Bth=mu0*mom*sin(th)/(4*pi*r**3)
            S=E*Bth/mu0
            s+=r*sin(th)*S/c**2*2*pi*r*r*sin(th)*dr*(pi/nth)
    return s
for name,R in (("one electron length",Lc),("the classical radius",e*e/(4*pi*eps0*me*c*c))):
    a=mu0*e*mom/(6*pi*R)     # closed form: q m /(6 pi eps0 c^2 R)
    print("outside %s (%.3g m): %.4f of hbar/2 (closed form), %.4f (direct sum)"%(name,R,a/(hbar/2),direct(R,400,100)/(hbar/2)))
alpha=e*e/(4*pi*eps0*hbar*c); print("2 alpha/3 = %.5f"%(2*alpha/3))
