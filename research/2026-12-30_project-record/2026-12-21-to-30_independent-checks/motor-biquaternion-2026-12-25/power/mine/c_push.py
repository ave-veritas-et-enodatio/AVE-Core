# (c),(g): pushes. hbar=c=m=1; E in units of E_c ; pdot=E
import numpy as np
from scipy.integrate import solve_ivp
def ramp(t,T): # smooth 0->1 over T
    x=np.clip(t/T,0,1); return x**4*(35-84*x+70*x*x-20*x**3)
def iramp(t,T):
    x=np.clip(t/T,0,1); v=T*(7*x**5-14*x**6+10*x**7-2.5*x**8); return v+(t-T if t>T else 0)
# 4x4 Dirac, chiral basis: psi=(R,L); H = sig.p on R, -sig.p on L, + 1 on swap
s0=np.eye(2);sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1,-1]).astype(complex)
tz=np.diag([1,-1]).astype(complex);tx=sx;ty=sy
al=[np.kron(tz,s) for s in(sx,sy,sz)];be=np.kron(tx,s0)
def eig(p):
    H=sum(a*q for a,q in zip(al,p))+be; w,v=np.linalg.eigh(H); return H,w,v
def run(p0,n,E,spin,Ton=60.,Thold=20.):
    p0=np.array(p0,float);n=np.array(n,float)
    H,w,v=eig(p0); 
    # choose positive energy state with spin label by projecting a trial
    P=v[:,2:]@v[:,2:].conj().T; tr=np.concatenate([spin,spin]).astype(complex); psi=P@tr; psi/=np.linalg.norm(psi)
    def rhs(t,y):
        p=p0+n*E*iramp(t,Ton); Hh=al[0]*p[0]+al[1]*p[1]+al[2]*p[2]+be; return -1j*(Hh@y)
    s=solve_ivp(rhs,(0,Ton+Thold),psi,rtol=1e-10,atol=1e-12,method='DOP853',dense_output=True)
    # average over hold of the two motors at the port along n
    sn=n[0]*sx+n[1]*sy+n[2]*sz; wv,ev=np.linalg.eigh(sn); dn,up=ev[:,0],ev[:,1]
    out=[]
    for t in np.linspace(Ton,Ton+Thold,201):
        y=s.sol(t);R=y[:2];L=y[2:]
        f1=up.conj()@R;b1=up.conj()@L;f2=dn.conj()@L;b2=dn.conj()@R
        p=p0+n*E*iramp(t,Ton);g=np.sqrt(1+p@p)
        z=np.conj(f1)*b1+np.conj(f2)*b2   # sum of both motors
        out.append([g,abs(f1)**2+abs(f2)**2-abs(b1)**2-abs(b2)**2,2*z.real,2*z.imag,2*(np.conj(f1)*b1).imag,2*(np.conj(f2)*b2).imag,2*abs(f1*b1),2*abs(f2*b2)])
    return np.array(out)
E=0.01
import sys
for name,p0,n in(("rest, along",(0,0,0),(0,0,1)),("0.6c along",(0,0,.75),(0,0,1)),("0.6c against",(0,0,.75),(0,0,-1)),("0.6c across",(.75,0,0),(0,0,1))):
    for sname,sp in(("up z",[1,0]),("dn z",[0,1]),("up x",[2**-.5,2**-.5]),("up y",[2**-.5,1j*2**-.5])):
        # shift p0 so that mid of hold is at nominal p along n
        off=E*(iramp(70.,60.)); q=np.array(p0,float)-np.array(n)*off
        o=run(q,n,E,np.array(sp)); m=o.mean(0); mid=o[100]
        g=mid[0]
        print("%-13s %-5s gam %.4f P %.4f tie %.4f (1/g %.4f) im %.6f sin d=im/tie %.6f in units E/Ec: %.4f | 1/2g^2 %.4f 1/2g %.4f 1/2 %.4f | motors im %.5f %.5f Q %.4f %.4f"%(name,sname,g,m[1],m[2],1/g,m[3],m[3]/m[2],m[3]/m[2]/E,1/2/g**2,1/2/g,.5,m[4],m[5],m[6],m[7]))
