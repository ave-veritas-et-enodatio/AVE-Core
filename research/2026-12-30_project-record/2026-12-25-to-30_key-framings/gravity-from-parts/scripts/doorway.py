# Toy for the second way out: every process drags its lines along. A clock with d levels, a messenger that slips out when the hand passes 12,
# and a shell register E that is moved by exactly the energy that each step of the process moves. Law E = n (clock's energy) holds at all times.
import numpy as np
d=16; n=np.arange(d); Fm=np.exp(-2j*np.pi*np.outer(np.arange(d),n)/d)/np.sqrt(d)      # <p|n>
f=np.exp(4*(np.cos(2*np.pi*np.arange(d)/d)-1))                                        # the door is open when the hand is near 0
g=.6; Vc=g*(Fm.conj().T@np.diag(f)@Fm)                                                # door, in the energy basis
c=np.exp(-((n-(d-1)/2)/3.)**2/2).astype(complex); c*=np.exp(-2j*np.pi*n*(-6)/d); c/=np.linalg.norm(c)   # hand starts 6 marks before the door
# plain: clock x messenger(in,out)
H0=np.kron(np.diag(n),np.eye(2))+np.kron(Vc,np.array([[0,1],[1,0]]))
psi0=np.kron(c,[1,0])
# with shell: clock x messenger x E(d)
dim=d*2*d; H1=np.zeros((dim,dim),complex); idx=lambda a,s,E:(a*2+s)*d+E
for a in range(d):
    for s in range(2):
        for E in range(d):
            H1[idx(a,s,E),idx(a,s,E)]+=a
            for b in range(d):
                E2=E+b-a
                if 0<=E2<d: H1[idx(b,1-s,E2),idx(a,s,E)]+=Vc[b,a]
psi1=np.zeros(dim,complex)
for a in range(d): psi1[idx(a,0,a)]=c[a]
def ev(H):
    w,U=np.linalg.eigh(H); return lambda p,t:U@(np.exp(-1j*w*t)*(U.conj().T@p))
e0,e1=ev(H0),ev(H1)
print("time (full turns of the hand) | messenger out: plain, with shell | sharpness of the hand read by itself (1 sharp, 0 even): plain, with shell | miss of the law E = n")
Eop=np.array([[E-a for E in range(d)] for a in range(d) for s in range(2)]).reshape(-1)
for t in (0,.2,.3,.375,.45,.6,1.0):
    T=2*np.pi*t; p0=e0(psi0,T).reshape(d,2); p1=e1(psi1,T).reshape(d,2,d)
    out0=np.sum(abs(p0[:,1])**2); out1=np.sum(abs(p1[:,1,:])**2)
    r0=p0@p0.conj().T; r1=np.einsum('ase,bse->ab',p1,p1.conj())
    sh=lambda r:abs(np.sum(np.diag(Fm@r@Fm.conj().T).real*np.exp(2j*np.pi*np.arange(d)/d)))
    print(f"  {t:5.3f} | {out0:.4f}, {out1:.4f} | {sh(r0):.3f}, {sh(r1):.3f} | {np.sqrt(np.sum(abs(p1.reshape(-1))**2*Eop**2)):.1e}")
