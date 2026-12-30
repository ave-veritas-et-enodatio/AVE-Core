import os
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np
rng=np.random.default_rng(7)
# running message along n qubits, B bits per angle. miss = E_model[max(0,1-Pexact/Pmodel)]
def run(n,B,kind,shots=4000):
    if kind=="any": t=np.arccos(rng.uniform(-1,1,n))
    elif kind=="equator": t=np.full(n,np.pi/2)
    else: t=rng.choice([0.0,np.pi/2],n)   # Pauli Z / X,Y
    f=rng.uniform(0,2*np.pi,n) if kind!="pauli" else rng.choice([0,np.pi/2],n)
    T=np.full(shots,np.pi/2);F=np.zeros(shots)
    lm=np.zeros(shots); la=np.zeros(shots,complex); lb=np.zeros(shots,complex)
    for k in range(n):
        a=np.cos(T/2); b=np.sin(T/2)*np.exp(1j*F)
        c,s=np.cos(t[k]/2),np.sin(t[k]/2); e=np.exp(1j*f[k])
        U0=(c,np.conj(e)*s); U1=(-e*s,c)
        x0,y0,x1,y1=a*U0[0],b*U0[1],a*U1[0],b*U1[1]
        if k<n-1: p0=abs(x0)**2+abs(y0)**2; p1=abs(x1)**2+abs(y1)**2
        else: p0=abs(x0+y0)**2; p1=abs(x1+y1)**2
        q=p0/(p0+p1); o=rng.random(shots)>q
        lm+=np.log(np.where(o,1-q,q))
        x=np.where(o,x1,x0); y=np.where(o,y1,y0)
        eps=1e-300
        la+=np.log(np.where(o,U1[0],U0[0])+0j+eps); lb+=np.log(np.where(o,U1[1],U0[1])+0j+eps)
        T=2*np.arctan2(abs(y),abs(x)); F=(np.angle(y)-np.angle(x))%(2*np.pi)
        T=np.round(T/(np.pi/2**B))*np.pi/2**B; F=np.round(F/(2*np.pi/2**B))*2*np.pi/2**B
    m=np.maximum(la.real,lb.real)
    lp=2*m+np.log(abs(np.exp(la-m)+np.exp(lb-m))**2/2+1e-300)
    return np.mean(np.maximum(0,1-np.exp(lp-lm)))
for n in (120,480):
  for B in (6,8,10,12,14):
    print(n,B,{k:"%.1e"%max(run(n,B,k) for _ in range(2)) for k in ("pauli","equator","any")},flush=True)
