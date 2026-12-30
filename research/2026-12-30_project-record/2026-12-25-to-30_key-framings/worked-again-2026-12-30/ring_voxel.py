# Koide's ring, told electron and muon: the tau at rest, and with the ring set at a voxel (light's load on top)
import math
me,mm,mt,dt=0.51099895,105.6583755,1776.93,0.09
al=1/137.035999
def tau(a,b):
    # (a+b+x^2) = 2/3 (sqrt a + sqrt b + x)^2, larger root
    s=math.sqrt(a)+math.sqrt(b); # x^2/3 - 4/3 s x + (a+b) - 2/3 s^2 = 0
    A,B,C=1/3,-4/3*s,(a+b)-2/3*s*s
    x=(-B+math.sqrt(B*B-4*A*C))/(2*A); return x*x
t=tau(me,mm)
S=math.sqrt(me)+math.sqrt(mm)+math.sqrt(t); A=S/3
cosv=(math.sqrt(t)/A-1)/math.sqrt(2)
print('at rest: tau %.3f MeV, off %.2f uncertainties, %.1f ppm; twist %.2f deg'%(t,(t-mt)/dt,(t/mt-1)*1e6,math.degrees(math.acos(cosv))))
print('sum %.1f MeV = %.3e J; common part %.4f of it'%(me+mm+t,(me+mm+t)*1.602176634e-13,3*A*A/(me+mm+t)))
# light's load, summed up (exponentiated), fixed alpha; common rate Q: m(Q)=M*exp(-k ln(Q/M)), same constant part for all three
k=3*al/(2*math.pi)
for name,Q in (('tau own rate',1776.97),('1e5 GeV',1e8),('voxel 1e-31 m',197.3269804e-15/1e-31)):
    f=lambda M:M*math.exp(-k*math.log(Q/M)) if Q>M else M
    a,b=f(me),f(mm); x=tau(a,b)
    # back to rest: solve M*exp(-k ln(Q/M))=x
    lo,hi=1000.,3000.
    for _ in range(200):
        c=(lo+hi)/2
        if f(c)<x: lo=c
        else: hi=c
    # Q of the rule at the common rate, with measured tau
    m=[f(me),f(mm),f(mt)]
    q=sum(m)/sum(map(math.sqrt,m))**2
    print('%-14s ring set there gives a tau of %.1f MeV at rest (%.1f off); the rule reads %.5f, off 2/3 by %.2f %%'%(name,c,c-1776.97,q,(q*1.5-1)*100))
    # first order only
    g=lambda M:M*(1-k*math.log(Q/M))
    x1=tau(g(me),g(mm)); lo,hi=1000.,3000.
    for _ in range(200):
        c=(lo+hi)/2
        if g(c)<x1: lo=c
        else: hi=c
    print('               first order only: %.1f off'%(c-1776.97))
