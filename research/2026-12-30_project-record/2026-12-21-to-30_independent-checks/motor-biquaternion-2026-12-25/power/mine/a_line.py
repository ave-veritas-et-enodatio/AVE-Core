# (a) real lossless line: S,P,Q at one place from true V, I ; and the naming of Q2219
import numpy as np
rng=np.random.default_rng(1)
Z=50.; f,b=np.sqrt(.8),np.sqrt(.2)  # shares at 0.6c
P0=f*f-b*b; S0=f*f+b*b; Q0=2*f*b
print("text S,P,Q",S0,P0,Q0)
print(" z/lam   P      Q(VI*)   |V||I|Z  PF    phase V-I deg  |V|  Z|I|")
for zl in np.arange(0,0.5001,1/16):
    F=f*np.exp(-2j*np.pi*zl); B=b*np.exp(2j*np.pi*zl)
    V=F+B; I=(F-B)/Z
    s=V*np.conj(I)*Z
    print("%6.4f %7.4f %8.4f %8.4f %6.3f %8.2f  %6.3f %6.3f"%(zl,s.real,s.imag,abs(V)*abs(I)*Z,s.real/abs(s),np.degrees(np.angle(s)),abs(V),abs(I)*Z))
# avg over places of Q, rms, max
z=np.linspace(0,.5,20001)[:-1]; F=f*np.exp(-2j*np.pi*z);B=b*np.exp(2j*np.pi*z); s=(F+B)*np.conj(F-B)
print("mean Q %.2e  max Q %.5f min Q %.5f  max |V||I| %.5f min %.5f"%(s.imag.mean(),s.imag.max(),s.imag.min(),abs(s).max(),abs(s).min()))
# electron: both halves share exp(i k x): V=f+b, I=f-b
for name,V,I in(("f+b,f-b",f+b,f-b),("f+jb,f-jb",(f+1j*b)/2**.5,(f-1j*b)/2**.5)):
    s=V*np.conj(I); print(name,"VI*=",s,"|V|/|I|",abs(V)/abs(I),"PF",s.real/abs(s))
# a real line fed at z with load at rest(=full reflection): P=0
# general phase between f and b (electron pushed): Q=Re f*b
E=0
for _ in range(1000):
    f1=rng.normal()+1j*rng.normal(); b1=rng.normal()+1j*rng.normal()
    s=(f1+1j*b1)*np.conj(f1-1j*b1)/2
    E=max(E,abs(s-0.5*(abs(f1)**2-abs(b1)**2+2j*(np.conj(f1)*b1).real)))
    S=abs(f1)**2+abs(b1)**2;P=abs(f1)**2-abs(b1)**2;Q=2*abs(f1*b1)
    E=max(E,abs(S*S-P*P-Q*Q)/S**2)
print("identity err",E)
eta=np.arctanh(.6);print("coth(eta/2)",1/np.tanh(eta/2),"SWR",(f+b)/(f-b),"RL dB",20*np.log10(f/b))
g=2.3e15/0.51099895e6;print("2.3PeV gamma",g,"1-b",1/(2*g*g),"dB",10*np.log10(4*g*g))
mc=510.99895;b_=.6;g=1.25
print("ledger S",g*mc,"P",g*mc*b_,"Q",mc,"tie",mc/g,"motion",g*mc*b_**2,"gain",(g-1)*mc)
c=299792458.;e=1.602176634e-19;h=1.054571817e-34;m=9.1093837e-31
print("Ec",m*m*c**3/(e*h),"w0",m*c*c/h)
