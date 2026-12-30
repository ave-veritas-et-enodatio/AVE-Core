# own voxel from the formula in the test note (Q2214), mu=0: how much a weightless forward half lets in at the port ahead
import numpy as np
s=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
P=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/3**.5
q=[-1j*np.tensordot(n,s,1) for n in P]
def Smat(mu,de):
    S=np.zeros((8,8),complex)
    for j in range(4):
        for l in range(4):
            A=np.eye(2)/4;B=q[l]/4
            S[2*j:2*j+2,2*l:2*l+2]=np.exp(-1j*mu)*A+np.exp(1j*mu)*q[j]@B+np.exp(1j*de)*((j==l)*np.eye(2)-A+q[j]@B)
    return S
for de in(np.pi/2,np.pi/4):
  S=Smat(0,de);print("unitary",abs(S.conj().T@S-np.eye(8)).max())
  for kd in(.1,.03,.01):
    n=P[0];ph=np.repeat(np.exp(1j*kd*P@n),2)
    # stationary wave exp(-i w t): in at A(at 0) from B(at +n_j d): in^A_j = e^{iw} out^B_j ; B carries exp(ik.n_j) relative envelope
    U=np.zeros((16,16),complex);U[:8,8:]=np.diag(ph)@S;U[8:,:8]=np.diag(ph.conj())@S   # in^A = D out^B, in^B = D* out^A
    w,v=np.linalg.eig(U);om=-np.angle(w);idx=[i for i in np.argsort(abs(om))[:4] if om[i]>0]
    V=np.linalg.qr(v[:,idx])[0];up=np.linalg.eigh(np.tensordot(n,s,1))[1][:,1]
    best=None
    sn=np.tensordot(n,s,1);h=V.conj().T@np.kron(np.eye(8),sn)@V;e,u=np.linalg.eigh(h);st=V@u[:,1]
    inn=st[:8];ou=S@inn
    r=abs(up.conj()@inn[:2])**2/abs(up.conj()@ou[:2])**2
    sp=om[idx[0]]/kd*3
    print("delta/pi",round(de/np.pi,2),"kd",kd,"in/out over kd^2 %.6f (1/36=%.6f)"%(r/kd**2,1/36),"speed lack/kd^2 %.5f (1/18=%.5f)"%((1-sp)/kd**2,1/18))
lam=1.054571817e-34/(9.1093837e-31*299792458);g=2.3e15/510998.95
print("Crab: dB at 3.5e-29 %.1f, 7e-32 %.1f ; needs d=%.2e"%(20*np.log10(6/(g/lam*3.5e-29)),20*np.log10(6/(g/lam*7e-32)),3*lam/g**2),"6+6 dB ->",(1.2/1.36))
