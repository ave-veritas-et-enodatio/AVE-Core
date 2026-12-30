# Our look at doorway.py: does the mean energy of the clock change while the law E=n holds exactly? (result.md: "If a shell read exactly at every instant, no energy could flow through it on average")
import numpy as np
d=16; n=np.arange(d); Fm=np.exp(-2j*np.pi*np.outer(np.arange(d),n)/d)/np.sqrt(d)
f=np.exp(4*(np.cos(2*np.pi*np.arange(d)/d)-1)); g=.6; Vc=g*(Fm.conj().T@np.diag(f)@Fm)
c=np.exp(-((n-(d-1)/2)/3.)**2/2).astype(complex); c*=np.exp(-2j*np.pi*n*(-6)/d); c/=np.linalg.norm(c)
dim=d*2*d; H1=np.zeros((dim,dim),complex); idx=lambda a,s,E:(a*2+s)*d+E
for a in range(d):
    for s in range(2):
        for E in range(d):
            H1[idx(a,s,E),idx(a,s,E)]+=a
            for b in range(d):
                E2=E+b-a
                if 0<=E2<d: H1[idx(b,1-s,E2),idx(a,s,E)]+=Vc[b,a]
psi=np.zeros(dim,complex)
for a in range(d): psi[idx(a,0,a)]=c[a]
w,U=np.linalg.eigh(H1); k=U.conj().T@psi
nn=np.array([a for a in range(d) for s in range(2) for E in range(d)]); EE=np.array([E for a in range(d) for s in range(2) for E in range(d)])
print("turns | mean n | mean E | rms(E-n) | mean door energy")
for t in (0,.2,.3,.375,.45,.6,1.0):
    p=U@(np.exp(-1j*w*2*np.pi*t)*k); P=abs(p)**2
    tot=np.vdot(p,H1@p).real
    print(f"{t:5.3f} | {P@nn:.4f} | {P@EE:.4f} | {np.sqrt(P@(EE-nn)**2):.1e} | {tot-P@nn:+.4f}")
print("same toy, but the messenger starts half in and half out (so that the door can push one way)")
H0=np.kron(np.diag(n),np.eye(2))+np.kron(Vc,np.array([[0,1],[1,0]])); w0,U0=np.linalg.eigh(H0); k0=U0.conj().T@np.kron(c,[2**-.5,2**-.5])
psi=np.zeros(dim,complex)
for a in range(d):
    for s in (0,1): psi[idx(a,s,a)]=c[a]*2**-.5
k=U.conj().T@psi; n0=np.repeat(np.arange(d),2)
print("turns | mean n with shell | mean n plain | rms(E-n)")
for t in (0,.2,.3,.375,.45,.6,1.0):
    p=U@(np.exp(-1j*w*2*np.pi*t)*k); P=abs(p)**2; q=U0@(np.exp(-1j*w0*2*np.pi*t)*k0)
    print(f"{t:5.3f} | {P@nn:.4f} | {abs(q)**2@n0:.4f} | {np.sqrt(P@(EE-nn)**2):.1e}")
