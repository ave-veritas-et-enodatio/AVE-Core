# Four things that a vacuum of flashes can't have all at once.
# (1) smallest size: each flash has a finite noise v, so for two flashes |<a_i a_j>| <= v  (Cauchy-Schwarz)
# (2) no state of rest: the average over the throws looks alike to all steady observers
# (3) chances never under zero
# (4) nothing below the vacuum's level: no energy from nothing
# (2)+(3)+(4) => (Kaellen, Lehmann) W(r) = sum over masses, weights >= 0, of m K1(m r)/(4 pi^2 r)   [no spin]
# and that grows without end as r -> 0, against (1).
# Numbers: how close two flashes have to be until (2)+(3)+(4) asks for more than the noise of one flash.
import math
def K1(x):
    # integral representation, plain trapezoid
    n=4000; tmax=math.acosh(700/x+1) if x<700 else 1
    h=tmax/n; s=0
    for i in range(n+1):
        t=i*h; w=0.5 if i in (0,n) else 1
        s+=w*math.exp(-x*math.cosh(t))*math.cosh(t)
    return s*h
print("check K1(1) = %.6f (0.601907)"%K1(1.0))
# lengths in units of the spacing l; light-like wave (m = 0): W = 1/(4 pi^2 r^2)
W0=lambda r: 1/(4*math.pi**2*r*r)
for r in (3,1,0.3,0.1,0.03,0.01):
    print("r = %5.2f l : a lossless vacuum without a state of rest asks for %.3g / l^2"%(r,W0(r)))
# noise at a flash for a net wave cut at the spacing: some 0.1 to 0.25 / l^2  -> crossing
for v in (0.03,0.1,0.25):
    print("noise of one flash %.2f/l^2 is passed for flashes closer than %.2f l"%(v,1/(2*math.pi*math.sqrt(v))))
# any mixture of masses does the same: 3 examples, total weight 1
for mix in ([(0.0,1.0)],[(1.0,1.0)],[(0.5,0.3),(3.0,0.7)]):
    out=[]
    for r in (1,0.1,0.01,0.001):
        s=0
        for m,w in mix:
            s+= w*(W0(r) if m==0 else m*K1(m*r)/(4*math.pi**2*r))
        out.append(s*r*r*4*math.pi**2)
    print("mixture",mix,"W(r) times 4 pi^2 r^2 at r = 1, 0.1, 0.01, 0.001:",["%.3f"%x for x in out])
# how many pairs of flashes in a throw are closer than x l in every sense (|proper distance| small)? infinitely many (light cone),
# so 'closer' is meant along space for some observer: r^2 = -s^2
# electron: never two alike on a flash => |<a_i a_j+>| <= 1, while (2)+(3)+(4) ask for 1/(2 pi^2 r^3)
E0=lambda r: 1/(2*math.pi**2*r**3)
print("electron: passes 1/l^3 for flashes closer than %.2f l"%((1/(2*math.pi**2))**(1/3)))
