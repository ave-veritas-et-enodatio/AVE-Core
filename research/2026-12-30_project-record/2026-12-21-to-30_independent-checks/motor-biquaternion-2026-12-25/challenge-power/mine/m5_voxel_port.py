import numpy as np
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1,-1]).astype(complex)]
N=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/3**.5
nq=[-1j*sum(a*b for a,b in zip(v,s)) for v in N]
# voxel S from projectors: PA on "all alike", PB on "each follows its port", rest gets e^{i delta}
a=np.vstack([np.eye(2)]*4)/2; b=np.vstack(nq)/2   # columns orthonormal
def S(mu,de):
    PA=a@a.conj().T;PB=b@b.conj().T
    # note: B=mean(n in), out has +n_j B e^{i mu}; n_j n_l = with n^-1=-n -> PB=-(n_j n_l)/4 
    return np.exp(-1j*mu)*PA-np.exp(1j*mu)*PB+np.exp(1j*de)*(np.eye(8)-PA-PB)
def floor(de,kd,mu=0.):
    n=N[0];sn=sum(x*y for x,y in zip(n,s));Sm=S(mu,de)
    D=np.diag(np.repeat(np.exp(-1j*kd*(N@n)),2))
    U=np.block([[np.zeros((8,8)),D.conj()@Sm],[D@Sm,np.zeros((8,8))]])
    w,v=np.linalg.eig(U);om=-np.angle(w);o=np.argsort(abs(om))[:4]
    pos=[i for i in o if om[i]>0];neg=[i for i in o if om[i]<0]
    V=np.linalg.qr(v[:,pos])[0];e,u=np.linalg.eigh(V.conj().T@np.kron(np.eye(8),sn)@V);st=V@u[:,1]
    up=np.linalg.eigh(sn)[1][:,1];i_=st[:8];o_=Sm@i_
    return abs(up.conj()@i_[:2])**2/abs(up.conj()@o_[:2])**2,om[pos].mean(),(om[pos].mean()-om[neg].mean())/2
print("unitary",abs(S(.3,1.).conj().T@S(.3,1.)-np.eye(8)).max())
kd=.01
for deg in(90,60,45,30,18):
    r,p,h=floor(np.radians(deg),kd);d=np.radians(deg)
    print("third phase %2d deg: lets in %.5f kd^2 ; /[(1/36)/sin^2]=%.4f ; dB lost %.2f ; one level lacks %.4f kd^2.. half distance lacks %.5f kd^2 (1/18=%.5f)"%(deg,r/kd**2,r*36/kd**2*np.sin(d)**2,-20*np.log10(np.sin(d)),(1-3*p/kd)/kd**2,(1-3*h/kd)/kd**2,1/18))
# one port of the bulk wave: is the pair of lines at a port closed? sideways slopes
print("sideways part at a port at an angle: |feed of F by sideways slope| / |feed by the tie| at 0.6c")
al=[np.kron(np.diag([1,-1]),x) for x in s];be=np.kron(s[0],np.eye(2))
p=np.array([0,0,.75]);H=sum(a_*q for a_,q in zip(al,p))+be;w,v=np.linalg.eigh(H)
for ang in(0,54.7356,70.5288,90):
    n=np.array([np.sin(np.radians(ang)),0,np.cos(np.radians(ang))]);an=sum(a_*q for a_,q in zip(al,n));Pf=(np.eye(4)+an)/2
    pt=p-(p@n)*n;side=sum(a_*q for a_,q in zip(al,pt));y=v[:,3]
    print("  angle %.1f: side/tie %.3f ; the note's two lines alone miss by %.3f of E psi ; with sideways %.1e"%(ang,np.linalg.norm(Pf@side@y)/np.linalg.norm(Pf@be@y),np.linalg.norm(((p@n)*an+be)@y-w[3]*y)/w[3],np.linalg.norm(((p@n)*an+be+side)@y-w[3]*y)))
# port across travel, spin square to both: 2 Im f*b per steady wave
n=np.array([1.,0,0]);P=v[:,2:]@v[:,2:].conj().T
for nm,sp in(("spin along travel",[1,0]),("spin along port",[2**-.5,2**-.5]),("spin square to both",[2**-.5,1j*2**-.5])):
    y=P@np.concatenate([sp,sp]).astype(complex);y/=np.linalg.norm(y);wv,ev=np.linalg.eigh(s[0]);d,u=ev[:,0],ev[:,1]
    print("  port across, %s: 2 Im f*b, two motors %.4f %.4f"%(nm,2*(np.conj(u.conj()@y[:2])*(u.conj()@y[2:])).imag,2*(np.conj(d.conj()@y[2:])*(d.conj()@y[:2])).imag))
