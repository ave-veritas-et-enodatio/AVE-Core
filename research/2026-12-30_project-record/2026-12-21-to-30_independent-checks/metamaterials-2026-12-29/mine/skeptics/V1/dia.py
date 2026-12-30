# Diamond net, three unlike weights: which skews does each kind of hop bring, first order in the weights, and can they be set to nought?
import numpy as np, itertools as it
from scipy.optimize import fsolve
s0=np.eye(2); S=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1]).astype(complex)]
D=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/4.; X=2*np.pi*np.eye(3)
third=[ (p,q,r) for p in range(4) for q in range(4) for r in range(4) if p!=q and q!=r and p!=r]  # d_p-d_q+d_r : third neighbours (two ways each)
def H(k,t,lam,eta=0.,t3=0.,zeta=0.):
    d=t-t.mean(); f=sum(tp*np.exp(1j*k@x) for tp,x in zip(t,D))
    f+=sum((t3+zeta*(d[p]+d[r]-d[q]))/2*np.exp(1j*k@(D[p]-D[q]+D[r])) for p,q,r in third)
    g=np.zeros((2,2),complex)
    for p,q in it.permutations(range(4),2):
        c=np.cross(D[p],-D[q]); g+=8j*lam*(1+eta*(d[p]+d[q]))*sum(c[i]*S[i] for i in range(3))*np.exp(1j*k@(D[p]-D[q]))
    return np.block([[g,f*s0],[np.conj(f)*s0,-g]])
def G(x,*a,q=1e-2,**kw):
    # E^2 to second order in q: H^2 is a number for these two-by-two pairs
    E2=lambda v:np.trace(H(x+v,*a,**kw)@H(x+v,*a,**kw)).real/4
    M=np.zeros((3,3)); e=np.eye(3)*q; E0=E2(np.zeros(3))
    def sec(i,j,h): return (E2(h*(e[i]+e[j]))-E2(h*(e[i]-e[j]))-E2(h*(e[j]-e[i]))+E2(-h*(e[i]+e[j])))/(8*q*q*h*h)
    for i in range(3):
        for j in range(3): M[i,j]=(4*sec(i,j,1)-sec(i,j,2))/3
    return M,np.sqrt(max(E0,0))
sg=np.array([[np.sign(D[p]@x) for p in range(4)] for x in X])
def ports(m): return 1+np.linalg.pinv(sg)@np.array(m)
def show(lab,m,**kw):
    out=[]
    for i,x in enumerate(X):
        M,w=G(x,ports(m),.25,**kw); M0,_=G(x,ports([0,0,0]),.25,t3=kw.get('t3',0.)); 
        out.append('%s: weight %.3e diag %s xy %.2e xz %.2e yz %.2e'%('xyz'[i],w,np.round(np.diag(M),7),M[0,1],M[0,2],M[1,2]))
    print(lab); [print('   ',o) for o in out]
if __name__=='__main__':
    eps=1e-4
    show('only the z weight, plain rule',[0,0,eps]); show('only the x weight, plain rule',[eps,0,0])
    # two numbers per weight: c1 = skew that a weight brings to the other two copies, c2 = to its own copy
    def c(eta,zeta): 
        M,_=G(X[0],ports([0,0,eps]),.25,eta=eta,zeta=zeta); Mo,w=G(X[2],ports([0,0,eps]),.25,eta=eta,zeta=zeta); return np.array([M[0,1]/w,Mo[0,1]/w])
    print('c1,c2 plain %s; with uneven second only %s; with uneven third only %s'%(c(0,0),c(1,0),c(0,1)))
    sol=fsolve(lambda z:c(*z),[0,0],xtol=1e-13); print('both nought at eta=%.6f zeta=%.6f, left %s'%(*sol,c(*sol)))
    for e2 in (1e-4,1e-5):
        m=np.array([1,206.77,3477.])/3477*e2; show('electron, muon, tau, biggest %.0e of the hop, cured'%e2,m,eta=sol[0],zeta=sol[1])
    hc=1.973269804e-7; s=1e-31; tt=hc/(4*s/3**.5)
    ms=[0.51099895e6,105.6583755e6,1776.86e6]; c0=c(0,0)
    print('hop %.3e eV; weights/hop'%tt,[m/tt for m in ms])
    for lim in (1e-21,1e-20):
        # pace differs between two diagonals by the off-diagonal entry over the even one
        print('limit %.0e: tau %.2e -> %.1f digits; muon %.2e -> %.1f; electron own %.2e -> %.1f; largest part light even %.1e m, light skewed along %.1e m'%(lim,abs(c0[0])*ms[2]/tt,np.log10(abs(c0[0])*ms[2]/tt/lim),abs(c0[0])*ms[1]/tt,np.log10(abs(c0[0])*ms[1]/tt/lim),abs(c0[1])*ms[0]/tt,np.log10(abs(c0[1])*ms[0]/tt/lim),s*lim/(abs(c0[0])*ms[2]/tt),s*lim/(abs(c0[0]-c0[1])*ms[0]/tt)))
    print('Planck length 1.616e-35')
