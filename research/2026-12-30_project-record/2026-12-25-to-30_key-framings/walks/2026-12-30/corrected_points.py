# Small sums behind the corrections of December 30 on weight, the scalar and the dark part.
# Known physics in numbers, nothing new. Run: python3 -I corrected_points.py
from math import sqrt, sin, sinh, cosh, tanh, pi
c=299792458.0; h=6.62607015e-34; hbar=h/2/pi; me=9.1093837139e-31; e=1.602176634e-19
G=6.67430e-11; ME=5.9722e24; RE=6.371e6
def ok(name,got,want,tol):
    good=abs(got-want)<=tol*abs(want)
    print(("ok   " if good else "MISS ")+f"{name}: {got:.6g}  (page says {want:g})")
    return good
r=[]
L=hbar/(me*c)
r.append(ok("length on which a wave at beat zero falls by e, fm", L*1e15, 386, 2e-3))
r.append(ok("step up of an ideal transformer per fm, percent", (1e-15/L)*100, 0.26, 5e-3+0.01))
r.append(ok("rest beat, 1e20 Hz", me*c*c/h/1e20, 1.24, 5e-3))
r.append(ok("stop band with the positron's side, MeV", 2*me*c*c/e/1e6, 1.022, 1e-3))
# reflected share of a slice of length L between matched lines, two-component (Dirac) line
def R(x,ml=1.0):            # x = beat / rest beat
    if x<1:
        k=sqrt(1-x*x); s=sinh(k*ml)**2/k**2
    elif x==1:
        s=ml**2
    else:
        k=sqrt(x*x-1); s=sin(k*ml)**2/k**2
    return s/(1+s)
r.append(ok("386 fm at the rest beat sends back", R(1.0), 0.5, 1e-9))
r.append(ok("386 fm at beat zero sends back", R(0.0), 0.58, 5e-3))
r.append(ok("386 fm at twice the rest beat sends back", R(2.0), 0.25, 2.5e-2))
r.append(ok("one percent more bias, keV for each electron", 0.01*me*c*c/e/1e3, 5.1, 5e-3))
r.append(ok("the same in 1e-16 J", 0.01*me*c*c/1e-16, 8.2, 5e-3))
v=sqrt(2*G*ME/RE)
r.append(ok("a medium that falls in with constant density loses, percent a second at the ground", 1.5*v/RE*100, 0.26, 2e-2))
r.append(ok("numbers at a point: a level, a flow, a stretch", 1+3+6, 10, 0))
# dark energy's own books for what is one cubic metre today
u=5.25; then=u/1.5**3
r.append(ok("dark energy in it at redshift 0.5, 1e-10 J", then, 1.56, 5e-3))
r.append(ok("put in since by its own pull, 1e-10 J", u-then, 3.69, 5e-3))
print(f"{sum(r)} of {len(r)} ok")
