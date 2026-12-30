"""free ends in a background of seam strengths kappa (signs = ring signs): the vacuum when ends exclude and every seam pulls with kappa. Matrices from the exact program."""
from nk import *
class FF:
    def __init__(s,NC,seams,tips,carr=None,quarter=False,tp=.75,rel=1,x=3.,t=.75):
        s.NC,s.seams,s.x=NC,seams,x; NS=len(seams); C=[I2]*NS if carr is None else carr; ph=1j if quarter else 1.; n=2*NC; s.T=np.zeros((NS,4*NC,4*NC),complex) if NS*NC*NC<4e5 else None; s.loc=[]
        for e,(i,j,a,b) in enumerate(seams):
            ns=np.tensordot(tips[i][a],sig,1); D=ns@C[e].conj().T@isy; D2=C[e]@ns@isy; m0,m1=(-1j*D,-1j*D2) if quarter else (D,-D2); u=ph*C[e]
            # Nambu (c, d^+): c_i, d^+_i. electron j<-i: -t u ; positron: d+_j d_i -tp u -> d^+ basis: entries  (d_i ... ) = -( -tp u)^T
            idx=[2*i,2*i+1,2*j,2*j+1,n+2*i,n+2*i+1,n+2*j,n+2*j+1]; L=np.zeros((8,8),complex)
            L[2:4,0:2]+=-t*u; L[0:2,2:4]+=(-t*u).conj().T
            P1=-tp*u; L[4:6,6:8]+=-(P1.T); L[6:8,4:6]+=-(P1.conj())    # term d+_j P1 d_i = - d_i P1^T d+_j
            L[0:2,6:8]+=m0; L[6:8,0:2]+=m0.conj().T                     # c+_i m0 d+_j
            L[2:4,4:6]+=rel*m1; L[4:6,2:4]+=rel*m1.conj().T              # c+_j m1 d+_i
            s.loc.append((np.array(idx),L))
        s.n=n
    def H(s,k):
        h=np.zeros((2*s.n,2*s.n),complex); h[np.arange(s.n),np.arange(s.n)]=s.x; h[np.arange(s.n,2*s.n),np.arange(s.n,2*s.n)]=-s.x
        for (ix,L),q in zip(s.loc,k): h[np.ix_(ix,ix)]+=q*L
        return h
    def E(s,k,grad=False):
        w,v=np.linalg.eigh(s.H(k)); e=w[:s.n].sum()+s.n*s.x
        if not grad: return e
        r=v[:,:s.n]@v[:,:s.n].conj().T; g=np.array([np.real((L*r[np.ix_(ix,ix)].T).sum()) for ix,L in s.loc]); return e,g
if __name__=="__main__":
    for nm,a,kw,want in (('box',ports(2,(0,0,1,1)),dict(tp=-.75),-6.28751118),('five',None,dict(quarter=False,tp=-.75),-6.704)):
        if a is None: N,S,t,C=five(False); a=(N,S,t); kw['carr']=C
        for rel in (1,-1):
            f=FF(*a,rel=rel,**kw); b=min(f.E([1-2*(m>>q&1) for q in range(len(a[1]))]) for m in range(1<<len(a[1]))); print(nm,rel,"lowest over all ring signs %.6f"%b,"want",want)
