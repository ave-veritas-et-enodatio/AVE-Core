# own check: a lossless line whose impedance rises as exp(2 a x), read with plain volts and amps, one running wave
import numpy as np
from scipy.integrate import solve_ivp
c=1.;w0=1.;a=w0/c
for b in (0.3,0.6,0.99):
    g=1/np.sqrt(1-b*b); w=g*w0; k=w/c; beta=np.sqrt(k*k-a*a)
    Z=lambda x:np.exp(2*a*x)
    # true telegraph equations V'=-jkZ I, I'=-jk V/Z ; start on the running wave
    v0=1.; i0=(beta+1j*a)/k
    f=lambda x,y:[-1j*k*Z(x)*y[1],-1j*k*y[0]/Z(x)]
    s=solve_ivp(f,(0,6),[v0+0j,i0+0j],rtol=1e-11,atol=1e-14,t_eval=np.linspace(0,6,13))
    V,I=s.y; S=abs(V)*abs(I); P=(V*np.conj(I)).real; Q=(V*np.conj(I)).imag
    print(b,'PF',(P/S).min(),(P/S).max(),'Q/S',(Q/S).min(),(Q/S).max(),'1/gamma',1/g,'P kept',np.ptp(P)/P[0])
    # falling impedance: sign of Q
    f2=lambda x,y:[-1j*k/Z(x)*y[1],-1j*k*y[0]*Z(x)]
    i0=(beta-1j*a)/k
    s=solve_ivp(f2,(0,6),[1+0j,i0+0j],rtol=1e-11,atol=1e-14,t_eval=np.linspace(0,6,13)); V,I=s.y
    S=abs(V)*abs(I);Q=(V*np.conj(I)).imag;P=(V*np.conj(I)).real
    print('   falling: PF',(P/S).min(),(P/S).max(),'Q/S',(Q/S).min(),(Q/S).max())
# zigzag: impedance goes up for length L then down for length L; cut-off?
def bands(a,L,wmax=1.5,n=3000):
    ws=np.linspace(1e-4,wmax,n);ok=[]
    for w in ws:
        k=w
        # v'=-a v -jk i ; i'= a i - jk v
        from scipy.linalg import expm
        M1=expm(L*np.array([[-a,-1j*k],[-1j*k,a]]));M2=expm(L*np.array([[a,-1j*k],[-1j*k,-a]]))
        ok.append(abs(np.trace(M2@M1).real)<=2)
    return ws,np.array(ok)
for L in (0.5,1,2):
    ws,ok=bands(1.,L); print('zigzag half-length',L,'lowest passing rate',ws[ok][0],'passes from there on up to',ws[np.argmin(ok[np.argmax(ok):])+np.argmax(ok)-1])
ws,ok=bands(1.,1.); 
