# own retrace of eq 13/14 of 1711.05183 as two readers transcribed it, independent of their scripts
import math
from math import pi,sqrt
mt=172.57; mp=1.2209e19; g=106.75
hbarc=1.973269804e-16 # GeV m
def eps(T,n=200000,cut=2.0,m=mt):
    Te=max(m*cut/ (1.0),0) # placeholder
    # mass m(T)=mt*sqrt(1-(x/T)^2), end where cut*m(x)=x
    # x^2 = cut^2 mt^2 (1-x^2/T^2) -> x = cut mt /sqrt(1+cut^2 mt^2/T^2)
    xe=cut*mt/sqrt(1+(cut*mt/T)**2)
    s=0;h=(T-xe)/n
    for i in range(n):
        x=xe+(i+.5)*h; s+=(1-(x/T)**2)**2*x*x
    return 3/T**3*s*h
Lobs=1.1e-52*hbarc**2 # GeV^2
for T in (100,130,159.5):
    e=eps(T,20000)
    L=16*sqrt(5*pi**3/g)*mt**4*T**3/mp**5*e
    print(T,"eps %.2e"%e,"Lambda/alpha/obs %.1f"%(L/Lobs),"alpha %.4f = 1/%.0f"%(Lobs/L,L/Lobs))
# ledger: growth since T
T0=2.7255*8.617333e-14 # GeV
for T in (100,159.5):
    r=(T/T0)*(g/3.909)**(1/3)
    rho=pi**2/30*g*T**4/(hbarc**3)*1.602176634e-10 # J/m3
    print(T,"volume grew %.2e"%r**3,"plasma J/m3 %.2e"%rho,"share paid %.1e"%(5.25e-10/rho))
# speeds etc
hc=1.054571817e-34*299792458/1e-31
print("hbar c/a",hc,"over LHC proton %.2e"%(hc/(6.8e12*1.602e-19)))
for n,l in ((28,"plus"),):
    pass
c=2.387602243/2
print("naive all known: %.1f hbarc/a = %.1f million J"%(c*(28-90),c*(28-90)*hc/1e6), "P5 range", -49*hc/1e6,-124*hc/1e6)
# Higgs formula of 0912.0208 eq 12 as S1 extracted
for t in (171.3,172.57,173.0,173.34):
    mh=126.3+4.1*(t-171.2)/2.1-1.5*(0.1180-0.1176)/0.002
    print(t,"%.1f"%mh,"off %.1f, %.1f own errors"%(mh-125.13,(mh-125.13)/2.2))
