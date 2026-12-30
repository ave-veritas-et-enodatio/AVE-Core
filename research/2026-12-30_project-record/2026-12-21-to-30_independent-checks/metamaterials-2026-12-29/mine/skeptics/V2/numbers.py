from math import *
h=6.62607015e-34;hb=h/2/pi;c=299792458.;e=1.602176634e-19;H=67.7e3/3.0857e22;yr=3.15576e7
print("electron %.3e J; matter on rows %.2e J a kg a year"%(0.51099895e6*e,c*c*H*yr))
w=2*pi*c/.608e-6; n=2.99e-9+2*2.03e-9; n=n/(c/.608e-6)*c**2/(2*h*(c/.608e-6)**3); print("visible n %.2e swing %.2e"%(n,sqrt(4*H*n/pi/w)))
u=4*pi/c*60e-9; print("sky as a whole %.2e J/m3 = %.4f eV/cm3"%(u,u/e/1e6))
I=7.2e-6*1.32*.1/.32*(1-(.1/279)**.32)*1.602e-10*1e4; J=I/7.2e-6*1.13e-5
for l,v in (("Fermi leftover >0.1 GeV",4*pi/c*I),("Fermi all >0.1 GeV",4*pi/c*J),("cascade cap 5.8e-7 eV/cm3",5.8e-7*e*1e6),("cascade cap 8.3e-8 eV/cm3",8.3e-8*e*1e6)):
    print("  %-28s power ratio %.1e, swing ratio %.0f"%(l,u/v,sqrt(u/v)))
g=hb*c/1e-31
for dB in (20*log10(2),5.,4.):
    k=dB/20*log(10); N=lambda m:(log(g/e/m)+log(1-exp(-2*k)))/k
    a,b,t=N(.51099895e6),N(105.658e6),N(1776.9e6); ww=exp(-2*k); dn=lambda n:n-2*ww/(1-ww)
    print("%.2f dB: stages %.1f %.1f %.1f; share off 3/1000 -> weight %.1f%%; loss off 3/1000 -> %.1f%%; quarter needs loss off %.2f%%; parts 1%% wider, common share: muon/electron off %.3f%%"%(dB,a,b,t,100*(exp(a*.003)-1),100*(exp(a*k*.003)-1),100*log(1.25)/(a*k),100*.01*(a-b)/dn(a)))
print("twist: 0.34 deg over the oldest light's way = %.1e of its turns"%(2*radians(.34)/(2*pi*160e9*13.8e9*yr)))
