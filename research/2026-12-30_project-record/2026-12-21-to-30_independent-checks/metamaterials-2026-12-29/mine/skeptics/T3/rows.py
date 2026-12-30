# Q4 (ii): pattern on ROWS (Yee net, s=c=1), pace n=1+a cos(Kx-Wt) (matched) or ohms Z=1+z cos. W=bK.
# Pairs at order m: w1+w2=mW with k1+k2=mK. On rows w=2 sqrt(sum sin^2(k/2)), so m b K >= 2|sin(mK/2)| can be met though b<1.
# Growth at leading order a^m: exact chain product of small matrices (the pencil is tridiagonal).
import numpy as np, sys
from math import pi, sin, sqrt, ceil, log10
sys.path.insert(0,'.')
exec(open('/home/user/audit61/sk/T3/pattern.py').read().split('if __name__')[0])
f=lambda q:2*np.sin(q/2)
wr=lambda k: sqrt(sum(f(q)**2 for q in k))
I3=np.eye(3)
MED=False
def kappa(k,K,W,m,mode):
    ks=[np.array([k[0]-j*K,k[1],k[2]]) for j in range(m+1)]; C=[curl([f(q) for q in kk]) for kk in ks]
    lam=wr(ks[0]); w=[lam-j*W for j in range(m+1)]
    if mode=='pace': # RS vector: (w_j)(F_j + a/2 (F_{j-1}+F_{j+1})) - i? C F = 0 ; curl hermitian = i k x
        H=[1j*c for c in C]; diag=[w[j]*I3-H[j] for j in range(m+1)]; V=lambda i,j:0.5*w[i]*I3
        def pol(j): # null vector of diag[j]
            e,v=np.linalg.eigh(H[j]); i=np.argmin(abs(e-w[j])); return v[:,[i]],v[:,[i]].conj().T,1.0
    else:
        diag=[w[j]*I3+C[j]@C[j]/w[j] for j in range(m+1)]; V=lambda i,j:0.5*(w[i]*I3+C[i]@C[j]/w[j])
        def pol(j):
            S=diag[j]; e,v=np.linalg.eigh((S+S.conj().T)/2); i=np.argsort(abs(e))[:2]; return v[:,i],v[:,i].conj().T,2.0 # d(diag)/dw = 2 on transverse
    def chain(order):
        M=np.eye(3,dtype=complex); 
        for a_,b_ in zip(order[:-1],order[1:]):
            M=(V(b_,a_)@M); 
            if b_!=order[-1]: M=np.linalg.solve(diag[b_],-M)
        return M
    r0,l0,d0=pol(0); rm,lm,dm=pol(m)
    X=-lm@chain(list(range(m+1)))@r0/dm; Y=-l0@chain(list(range(m,-1,-1)))@rm/d0
    ev=np.linalg.eigvals(Y@X); return sqrt(max(0,(-ev.real).max()))
def scan(K,b,m,mode,n=121):
    W=b*K; best=0;bk=None;vals=[]
    for kx in np.linspace(-pi,pi,n):
        g=lambda ky: wr([kx,ky,0])+wr([m*K-kx,-ky,0])-m*W
        if g(0)>=0 or g(pi)<=0: continue
        lo,hi=0,pi
        for _ in range(60):
            mid=(lo+hi)/2
            if g(mid)<0: lo=mid
            else: hi=mid
        try: kk=kappa([kx+1e-7,lo,0],K,W,m,mode)
        except np.linalg.LinAlgError: continue
        vals.append(kk)
        if kk>best: best=kk;bk=(kx,lo)
    return (float(np.median(vals)) if vals else 0.0) if MED else best,bk
if __name__=="__main__":
    # check against the full Floquet matrix
    K=2.0;b=.5
    for mode in('pace','ohms'):
        C2,kk=scan(K,b,2,mode)
        for a in (0.1,0.05):
            g=0
            for dy in np.linspace(-0.05,0.05,801): 
                g=max(g,omega([kk[0],kk[1]+dy,0],K,b*K,a if mode=='pace' else 0,a if mode=='ohms' else 0,4,rows=True).imag.max())
            print("check K=2 b=.5 order 2 %s: chain %.4f a^2, full matrix at a=%.2f gives %.4f a^2"%(mode,C2,a,g/a**2))
    a0={'lean 1.44e-15':sqrt(1.44e-15*.75/.5)}; a=a0['lean 1.44e-15']; print("swing for the turning Earth's lean, b=1/2: %.2e"%a)
    # what the Earth's own heat allows: P = hb w^5 d^2/(4 pi c^3) with rate w d/2 -> rate/w allowed
    hb=1.0546e-34;c=2.998e8;s=1e-31; cap=4.7e13/(4/3*pi*6.371e6**3)
    MED=True  # middle value over the resonance surface, not the peak (peaks can sit on accidental near-meetings)
    for b in (0.5,0.2,0.05):
      print("\nb=%.2f: first order m at which pairs are allowed, their rate, and digits over (+) or under (-) the Earth's own heat"%b)
      for p in (2.5,pi,4,5,6,8,10,12,14,16,18,20,24):
        K=2*pi/p; m=1
        while True:
            C,kk=scan(K,b,m,'pace',61); Cz,_=scan(K,b,m,'ohms',61)
            if max(C,Cz)>0 or m>40: break
            m+=1
        a=sqrt(1.44e-15*(1-b*b)/b)
        w=m*b*K/2*c/s; out=[]
        for CC in (C,Cz):
            d=2*CC*a**m/(m*b*K/2); P=hb*w**5*d*d/(4*pi*c**3); out.append(log10(P/cap) if P>0 else -999)
        print("  pattern %5.2f parts long, pump beat %.3f c/s: order %2d, rate pace %.1e a^m, ohms %.1e a^m, log10(light made/Earth's heat) %+.0f, %+.0f"%(p,b*K,m,C,Cz,out[0],out[1]))
