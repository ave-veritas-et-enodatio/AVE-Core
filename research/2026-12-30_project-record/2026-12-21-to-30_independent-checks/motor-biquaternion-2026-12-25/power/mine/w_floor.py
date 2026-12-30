import numpy as np
src=open('/home/user/audit13/run/power/mine/v_floor.py').read().split('for de in')[0];exec(src)
def both(de,kd):
    n=P[0];S=Smat(0,de);ph=np.repeat(np.exp(1j*kd*P@n),2)
    U=np.zeros((16,16),complex);U[:8,8:]=np.diag(ph)@S;U[8:,:8]=np.diag(ph.conj())@S
    w,v=np.linalg.eig(U);om=-np.angle(w);o=np.argsort(abs(om))[:4];sn=np.tensordot(n,s,1);up=np.linalg.eigh(sn)[1][:,1];res=[]
    for sg in(1,-1):
        idx=[i for i in o if om[i]*sg>0];V=np.linalg.qr(v[:,idx])[0]
        e,u=np.linalg.eigh(V.conj().T@np.kron(np.eye(8),sn)@V);st=V@u[:,1 if sg>0 else 0]
        up_=np.linalg.eigh(sn)[1][:,1 if sg>0 else 0]
        inn=st[:8];ou=S@inn;res.append((om[idx].mean(),abs(up_.conj()@inn[:2])**2/abs(up_.conj()@ou[:2])**2))
    return res
for d in(.1,.25,.4,.5,.6,.75,.9):
    a,b=both(d*np.pi,.01);print("delta/pi",d,"floor/kd^2: %.5f %.5f  36*floor/kd^2*sin^2(delta) %.4f | speed (each level)*3/kd %.5f %.5f half distance %.6f"%(a[1]/1e-4,b[1]/1e-4,36*a[1]/1e-4*np.sin(d*np.pi)**2,a[0]*3/.01,b[0]*3/.01,(a[0]-b[0])*1.5/.01))
