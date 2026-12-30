# My own go at the deciding step: how plain is a pair of double ends, and what does it leave of an electron at rest?
import numpy as np, itertools
hbar=1.054571817e-34; c=2.99792458e8; me=8.1871057769e-14
# --- 1. two charges on five voxels round a seam, a pole at each end of the seam
# voxels A,B,C round the seam (0,1,2), D beyond pole p (3), E beyond pole q (4)
# flux: nought round A-B-C; 2pi/3 through each of the three other seams of each pole
w=np.exp(2j*np.pi/3)
def onebody(tw=1.0,tc=1.0):
    H=np.zeros((5,5),complex)
    for i,j in ((0,1),(1,2),(2,0)):
        H[i,j]=H[j,i]=-tw
    for i in range(3):
        H[3,i]=-tc*w**i;      H[i,3]=np.conj(H[3,i])
        H[4,i]=-tc*w**(-i);   H[i,4]=np.conj(H[4,i])
    return H
H=onebody()
# flux check: D-A-B loop and E-A-B loop
def loop(H,l): 
    z=1
    for a,b in zip(l,l[1:]+l[:1]): z*=H[b,a]/(-abs(H[b,a]))*(-1)*(-1)
    return np.angle(z)/(2*np.pi)
print("flux in turns  ABC",round(loop(H,[0,1,2]),3)," DAB",round(loop(H,[3,0,1]),3)," EAB",round(loop(H,[4,0,1]),3))
E,V=np.linalg.eigh(H); print("one charge, levels",np.round(E,3))
# --- the two spinors of a pole's own four voxels: amplitude <voxel|spin s>, regular corner
def spinor(n):  # points along n
    th=np.arccos(n[2]); ph=np.arctan2(n[1],n[0])
    return np.array([np.cos(th/2),np.exp(1j*ph)*np.sin(th/2)])
s0=np.array([0,0,1.])            # way from p to q
def dirs(sign):                  # directions from the pole to A,B,C and to its far voxel; sign=+1 for p, -1 for q
    ct=1/3.; st=np.sqrt(1-ct*ct); out=[]
    for i in range(3):
        a=2*np.pi*i/3; out.append(np.array([st*np.cos(a),st*np.sin(a),sign*ct]))
    out.append(np.array([0,0,-sign*1.])); return out
def twobody(H,U):
    n=len(H); I=np.eye(n)
    HH=np.kron(H,I)+np.kron(I,H)
    for i in range(n): HH[i*n+i,i*n+i]+=U
    # bosons: symmetric states only
    P=np.zeros((n*n,n*n))
    for i in range(n):
        for j in range(n): P[i*n+j,j*n+i]=1
    S=(np.eye(n*n)+P)/2
    e,v=np.linalg.eigh(S); Q=v[:,e>0.5]
    ee,vv=np.linalg.eigh(Q.conj().T@HH@Q)
    return ee,(Q@vv[:,0]).reshape(n,n)
# natural phases: the hop X->Y in the field of a pole follows the overlap of the two directions seen from that pole
np_=dirs(+1); nq_=dirs(-1)
# order: A,B,C, far voxel of p (D), far voxel of q (E)
P=[np_[0],np_[1],np_[2],np_[3],s0]        # E seen from p lies along +s0
Q=[nq_[0],nq_[1],nq_[2],-s0,nq_[3]]       # D seen from q lies along -s0
ph=lambda z: z/abs(z)
def ov(a,b): return np.vdot(spinor(a),spinor(b))
def H1(tw=1,tc=1):
    H=np.zeros((5,5),complex)
    for i in range(5):
        for j in range(5):
            if i==j or {i,j}=={3,4}: continue
            t=tw if (i<3 and j<3) else tc
            H[i,j]=-t*ph(ov(P[i],P[j])*ov(Q[i],Q[j]))
    return H
h=H1(); print("natural phases: flux ABC",round(loop(h,[0,1,2]),3),"DAB",round(loop(h,[3,0,1]),3),"EAB",round(loop(h,[4,0,1]),3))
print("one charge, levels",np.round(np.linalg.eigvalsh(h),3))
up=np.array([1,0]); dn=np.array([0,1])
def share(psi):
    # reference pairs: first charge about p with spinor s, second about q with s'; the crossed fields only give a phase
    chi=np.zeros((2,2),complex)
    for a,s in enumerate((up,dn)):
        for b,sp in enumerate((up,dn)):
            for X in (0,1,2,3):
                for Y in (0,1,2,4):
                    amp=np.vdot(spinor(P[X]),s)*np.vdot(spinor(Q[Y]),sp)
                    g=ph(ov(Q[X],-s0))*ph(ov(P[Y],s0))
                    chi[a,b]+=np.conj(amp*g)*psi[X,Y]
    sing=(chi[0,1]-chi[1,0])/np.sqrt(2); t0=(chi[0,1]+chi[1,0])/np.sqrt(2)
    tot=np.sum(abs(chi)**2)
    return abs(sing)**2/tot, abs(t0)**2/tot, 1-(abs(sing)**2+abs(t0)**2)/tot, ph(sing)/ph(t0) if abs(sing)*abs(t0)>1e-9 else None
for U in (0,-1,-5,-20,-1000,1,5,20):
    ee,psi=twobody(h,U); r=share(psi)
    print("like ends", "draw" if U<0 else "push", abs(U), " gap to next %.3f"%(ee[1]-ee[0]), " plain %.3f half-turned along the way %.3f rest %.1e"%r[:3], " phase between them", None if r[3] is None else np.round(r[3],3))
print("strongest draw by hand: cos^2/(1+cos^2) seam %.3f  large wall %.3f  small wall %.3f"%tuple(x/(1+x) for x in (1/9, 1.5/2.5, 2/2.5)))
