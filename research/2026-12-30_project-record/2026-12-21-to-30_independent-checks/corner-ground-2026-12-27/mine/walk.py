# second road for the strings: the bodies themselves (2x2 matrices) walked from rest, no sorts, no sign tables
from nj import *
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh
def walk(NC,seams,tips,p,mx,x,t,tp,T,T0,law='cos'):
    U=[[turn(n) for n in tp_] for tp_ in tips]; key=lambda b:tuple(np.round(np.concatenate([[m[0,0].real,m[0,0].imag,m[0,1].real,m[0,1].imag] for m in b])*8).astype(int))
    st0=(0,0,key([np.eye(2,dtype=complex)]*NC)); idx={st0:0}; bodies=[[np.eye(2,dtype=complex)]*NC]; todo=[st0]; R=[];C=[];V=[]
    cst=lambda c:(1-c)/2 if law=='cos' else (np.arccos(np.clip(c,-1,1))/np.pi)**2
    while todo:
        s=todo.pop(); k=idx[s]; o,lit,_=s; b=bodies[k]; d=x*bin(o).count('1')+sum(T0*cst(np.trace(m).real/2) for m in b)+sum(T*cst(np.trace(b[i].conj().T@b[j]).real/2) for i,j,_,_ in seams); R.append(k);C.append(k);V.append(d)
        for e,(i,j,ai,aj) in enumerate(seams):
            oi=o>>(4*i)&15; oj=o>>(4*j)&15; nb=list(b)
            for c,a,oc in ((i,ai,oi),(j,aj,oj)): nb[c]=(U[c][a] if bin(oc).count('1')%2==0 else U[c][a].conj().T)@b[c]
            kb=key(nb)
            for A in range(4):
                for B in range(4):
                    ni=oi^(1<<A); nj=oj^(1<<B); addi=ni>>A&1; addj=nj>>B&1; ca=A<2; cb=B<2
                    if ca==cb:
                        if addi==addj: continue
                        u=p.st[e][B&1,A&1]; amp=(-t if ca else -tp)*(u if addi else np.conj(u)); amp=np.conj(amp)   # element of row (new) from column (old)
                    else:
                        if addi!=addj: continue
                        se,sq=(A&1,B&1) if ca else (B&1,A&1); m=p.pm[e][0 if ca else 1][se,sq]; amp=(m if addi else np.conj(m))
                    if amp==0: continue
                    sg=bin(oi&((1<<A)-1)).count('1')+bin(oj&((1<<B)-1)).count('1')
                    if sg&1: amp=-amp
                    o2=(o&~(15<<4*i)&~(15<<4*j))|ni<<4*i|nj<<4*j
                    if bin(o2).count('1')>mx: continue
                    s2=(o2,lit^(1<<e),kb)
                    if s2 not in idx: idx[s2]=len(bodies); bodies.append(nb); todo.append(s2)
                    R.append(idx[s2]);C.append(k);V.append(amp)
    n=len(bodies); H=sp.csr_matrix((V,(R,C)),shape=(n,n)); print("states",n,"hermitian",abs(H-H.getH()).max()); return eigsh(H,k=4,which='SA')[0]
if __name__=="__main__":
    for nm,a,kw,tp in (('box',ports(2,(0,0,1,1)),{},-.75),):
        p=PJ(*a,mx=2,**kw)
        for law in ('cos','sq'):
            for T,T0 in ((.7,0.),(.7,.3)):
                print(nm,law,T,T0,np.sort(walk(*a,p,2,3.,.75,tp,T,T0,law))[:4]," tables:",p.lowj(k=6,T=T,T0=T0,tp=tp,law=law,tol=1e-9,ncv=40)[0],flush=True)
