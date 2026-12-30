# salient rotor on capacitors, no loss, rotor driven at Omega: does rotor speed act as the electron's momentum?
import numpy as np
from scipy.integrate import solve_ivp
sal=.01;LS=1.;C=1.;LD=sal
wd,wq=1/np.sqrt(LS+LD),1/np.sqrt(LS-LD);h=abs(wq-wd)/2;wm=(wd+wq)/2
for r in(0,.75,-.75,2.):
    Om=r*h
    def rhs(t,y):
        lam=y[0]+1j*y[1];v=y[2]+1j*y[3];th=Om*t
        i=(LS*lam-LD*np.exp(2j*th)*np.conj(lam))/(LS**2-LD**2)
        return [v.real,v.imag,-i.real/C,-i.imag/C]
    T=3*np.pi/h;n=int(T/(2*np.pi/wm))*32;t=np.linspace(0,T,n)
    s=solve_ivp(rhs,(0,T),[0,-1.,1.,0],t_eval=t,rtol=1e-8,atol=1e-10,method='DOP853')
    v=s.y[2]+1j*s.y[3];m=32*(n//32);dt=t[1]-t[0]
    F=(v*np.exp(-1j*wm*t))[:m].reshape(-1,32).mean(1);B=(v*np.exp(1j*wm*t))[:m].reshape(-1,32).mean(1)
    sh=abs(B)**2/(abs(F)**2+abs(B)**2);print("rotor speed/half split",r,"max share handed over %.4f"%sh.max(),"1/(1+r^2) %.4f"%(1/(1+r*r)))
