from math import *
hc=1.97327e-7; s=1e-31; Q=hc/s; me=510999.; lp=1.616e-35
print("quantum eV",Q)
def N(m,w): return log(Q*(1-w*w)/m)/-log(w)
for dB in (6,5,4):
    w=0.5 if dB==6 else 10**(-dB/20); n=N(me,w)
    el=n*-log(w)-2*w*w/(1-w*w)*-log(w)
    print(dB,"dB w",round(w,3),"N",round(n,2),"loss elasticity",round(el,1),"3e-3 in dB: +%.1f%%"%(100*(exp(.003*el)-1)),"share 3e-3: up %.1f%% down %.1f%%"%(100*(exp(.003*(n-2*w*w/(1-w*w)))-1),100*(1-exp(-.003*(n-2*w*w/(1-w*w))))), "pure w^N up %.1f"%(100*(1.003**n-1)))
print("neutrino at 70, share .5:",Q*.75*.5**70,"eV; stages under .45 eV:",N(.45,.5),N(.45,.54), "at 5,4 dB",N(.45,10**-.25),N(.45,10**-.2))
print("electron at .54:",N(me,.54)," neutrino at 82/.5:",Q*.75*.5**82," 92/.54:",Q*(1-.54**2)*.54**92," 81:",Q*.75*.5**81, "91/.54", Q*(1-.54**2)*.54**91)
print("Higgs stages",log(174e9/me)/log(2),log(246e9/me)/log(2)," proton",log(Q/938.27e6))
print("end-to-end tie",me/Q)
ks=1e9/Q; print("full hand ks at 1 GeV",ks,"share limits",2e-34/ks,9e-34/ks,"gain over 4e-7:",log10(4e-7/(2e-34/ks)),log10(4e-7/(9e-34/ks)), log10(4e11))
for L in (1e-21,1e-20): print("limit",L,"light skewed",s*L/3.0e-19,"light even",s*L/5.2e-16,"digits",log10(5.2e-16/L),log10(3e-19/L))
k=2e15/Q; print("ks at 2e15",k,"(ks)^2",k*k,"shed-light threshold",(me/2e15)**2/2)
print("quarter lean",2*7.2e-16/4,"over 95pc edge",3.6e-16/((9.2+10.7)*1e-19),"over error",3.6e-16/10.7e-19)
G=6.674e-11;J=5.86e33;print("Earth 2GJ/c^3R^2",2*G*J/2.998e8**3/6.371e6**2)
print("sizes",s/1090.,s*2.9e-9,lp/(s*2.9e-9), "J/kg/yr",2.998e8**2*67.4e3/3.0857e22*3.156e7)
mu=105.658e6
print("muon ratio off per 1%:",.01*(1-N(mu,.5)/N(me,.5)))
print("137/4pi",137.036/4/pi,"charged kinds",3*(1+3*(4/9+1/9)),"higgs digits",2*log10(Q/125e9))
print("alpha spin ice",.06*137,.2*137)
for b,L in ((1e-6,11),(.5,15),(.7,21),(.9,32),(.9,36),(.99,100)):
    lo,hi=1e-9,pi
    for _ in range(200):
        m=(lo+hi)/2
        if sin(m)/m>b: lo=m
        else: hi=m
    print("b",b,"L",L,"beats needed for a pair (1D)",lo*L/pi,"W s/c",2*pi*b/L)
