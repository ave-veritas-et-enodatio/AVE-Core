# own rework of the check's numbers (K1, K3, K5, K6, K8, K9), by the thread "Document the key vacuum framings". numpy only, nothing from the check's scripts
import numpy as np
from math import pi,sqrt,log10
hbar=1.054571817e-34; c=2.99792458e8; e=1.602176634e-19; kB=1.380649e-23
hc=hbar*c; a=1e-31; unit=hc/a
print("== K1: matter's leak, arXiv 1711.05183 eq 13 and 14")
mp=1.2209e19; g=106.75; mt=172.57
H0=67.4e3/3.0857e22*hbar/(e*1e9); Lobs=3*H0**2*0.685          # GeV^2
def eps(T,cut,n=400000):
    # top weight m(x)=mt sqrt(1-x^2/T^2) grows as the heat falls from T; stop when cut*m(x)=x
    xe=cut*mt/sqrt(1+(cut*mt/T)**2)
    x=np.linspace(xe,T,n+1); x=(x[1:]+x[:-1])/2; h=(T-xe)/n
    return 3/T**3*np.sum((1-(x/T)**2)**2*x**2)*h, xe
for cut in (1,2,3):
    row=[]
    for T in (100.,130.,159.5):
        ep,xe=eps(T,cut); L=16*sqrt(5*pi**3/g)*mt**4*T**3/mp**5*ep
        row.append("T=%.1f GeV: eps %.1e, level at number 1 = %.1f times measured, so number = %.2g"%(T,ep,L/Lobs,Lobs/L))
    r1=eps(100.,cut)[0]*100**3; r2=eps(159.5,cut)[0]*159.5**3
    print(" stop when %d x weight = heat |"%cut," | ".join(row),"| ratio %.0f"%(r2/r1))
print(" no stop at all: eps = %.4f"%(24/105), "at 100 GeV level = %.0f times"%(16*sqrt(5*pi**3/g)*mt**4*100**3/mp**5*24/105/Lobs))
print(" 100 GeV = %.2e K, 159.5 GeV = %.2e K"%(100e9*e/kB,159.5e9*e/kB))
T0=2.7255*kB/(e*1e9)
for T in (100.,159.5):
    vol=(T/T0)**3*(g/3.909); rho=pi**2/30*g*(T*1e9*e)**4/hc**3
    print(" from %.1f GeV till now a cubic meter grew to %.1e; hot matter held %.1e J/m3; the level is 1 part in 10^%.1f of it"%(T,vol,rho,log10(rho/5.25e-10)))
print("== K3: the Higgs, formula of 0912.0208: mH = 126.3 + 4.1 (mt-171.2)/2.1 - 1.5 (as-0.1176)/0.002")
for t in (171.2,172.57,173.0):
    mh=126.3+4.1*(t-171.2)/2.1-1.5*(0.1180-0.1176)/0.002
    print(" top %.2f: %.1f GeV, over 125.2 by %.1f = %.1f x 2.2"%(t,mh,mh-125.2,(mh-125.2)/2.2))
print(" 129.6-125.2 = 4.4 = %.1f x 1.5"%(4.4/1.5))
print("== K5: noise per cube, free waves, unit hbar c/a = %.0f J"%unit)
n=160; q=(np.arange(n)+.5)*2*np.pi/n
def grid(f): 
    s=f(q); return s[:,None,None],s[None,:,None],s[None,None,:]
A=grid(lambda x:4*np.sin(x/2)**2); w=np.sqrt(A[0]+A[1]+A[2]).mean()
S=grid(lambda x:np.sin(x)**2); s2=S[0]+S[1]+S[2]; naive=np.sqrt(s2).mean()
C=grid(lambda x:1-np.cos(x)); W=C[0]+C[1]+C[2]
print(" light alone: %.4f units = %.0f J"%(w,w*unit))
bos=28*w/2
print(" all that counts plus, 28 waves: %.1f units = %.1f million J"%(bos,bos*unit/1e6))
for name,E in (("matter on the same curve as light",w),("copies made heavy, r=1 (Wilson)",np.sqrt(s2+W**2).mean()),("copies made heavy, r=0.5",np.sqrt(s2+(0.5*W)**2).mean()),("copies used as particles (8 share one)",naive/8)):
    tot=bos-90*E/2
    print(" %-42s <E>=%.3f, sum of all = %.1f units = %.1f million J"%(name,E,tot,tot*unit/1e6))
print("== K6: how many of 10^500 settings fit all 26 as measured, if spread evenly")
dig=79
print(" digits as measured %d -> 10^%d fit; with dark energy's level spread to the Planck scale (122 more) and the 174 GeV (34 more) -> 10^%d"%(dig,500-dig,500-dig-122-34))
print("== K9: electron alone in a trap")
print(" 6.4e-28 J = %.2e eV; 2.6e-9 eV is %.2f of it"%(6.4e-28/e,2.6e-9/(6.4e-28/e)))
print("== K8: 316,000 J in protons of 6.8 TeV: %.1e"%(unit/(6.8e12*e)))
print("== K4: 2007.01111, level goes as start heat to some power? 0.744 against 0.511 MeV: %.0f percent off"%(100*(0.744/0.511-1)))
