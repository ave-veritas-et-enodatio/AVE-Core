# Least reflection on a chain of walls (C) and seams (L): own quick numbers, written before the thread's results were read. Units: hbar*omega0, omega0 = 1/sqrt(LC) even.
import numpy as np
def rates(lnL,lnC):
    n=len(lnL); T=np.zeros((n,n))
    for i in range(n):
        T[i,i]+=np.exp(-(lnL[i]+lnC[i])/2); T[(i+1)%n,i]-=np.exp(-(lnL[i]+lnC[(i+1)%n])/2)
    return np.linalg.svd(T,compute_uv=False)
hum=lambda lnL,lnC: rates(lnL,lnC).sum()/2
N=240; z=np.zeros(N); E0=hum(z,z)
print('hum a cell, even:',E0/N,'  2/pi =',2/np.pi)
# ripple of the ohms at fixed delay
for k in (1,4,20,60,120):
    q=2*np.pi*k/N; s=1e-2*np.cos(q*np.arange(N)); E=hum(s,-s)-E0
    f=np.sin(q/4)**2/np.cos(q/4)*np.log(1/np.tan(q/8))/np.pi
    print('ripple q',round(q,3),'cost a cell / <s^2>',E/N/np.mean(s**2),' closed form',f)
# one sharp step: half the ring up, half down
for G in (.02,.05,.1):
    d=2*np.arctanh(G); s=np.where(np.arange(N)<N//2,d/2,-d/2); print('step, reflection',G,'cost of one step / G^2',(hum(s,-s)-E0)/2/G**2)
# load on the walls alone: delay up by a slow hump, ohms free or the seams free
def grad(lnL,lnC,h=1e-4):
    g=np.zeros(len(lnL)); 
    for i in range(len(lnL)):
        a=lnL.copy(); a[i]+=h; b=lnL.copy(); b[i]-=h; g[i]=(hum(a,lnC)-hum(b,lnC))/2/h
    return g
