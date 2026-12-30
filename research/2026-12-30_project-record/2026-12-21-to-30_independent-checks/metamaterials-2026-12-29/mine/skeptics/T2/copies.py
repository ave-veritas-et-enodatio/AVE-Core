# copies on one face of a stack: list ALL noughts of d(k), their hand, the share mu there (copy if |mu|<1)
import numpy as np
from scipy.optimize import fsolve
c,s=np.cos,np.sin
def two(k):
    x,y,z=k
    return np.array([s(x)*(c(y)+c(z))/2,s(y)*(c(x)+c(z))/2,s(z)*(c(x)+c(y))/2]), -3+c(x)*c(y)+c(y)*c(z)+c(z)*c(x)
def one331(k):  # plain cubes, m0=3
    return np.array([s(q) for q in k]), 1-c(k[0])-c(k[1])-c(k[2])
A,Bb,G_,X_,ETA=4.,-1.,2.,2.,.3
def three(k,eta=ETA):  # centred cubes (8 nearest corners, 6 second, 12 third), three light copies at (0,0,0),(p,p,p),-(p,p,p)
    x,y,z=k;h=[q/2 for q in k]
    d=np.array([A*s(h[0])*c(h[1])*c(h[2])+Bb*s(x),A*s(h[1])*c(h[0])*c(h[2])+Bb*s(y),A*s(h[2])*c(h[1])*c(h[0])+Bb*s(z)])
    F=G_*(c(x)*c(y)+c(y)*c(z)+c(z)*c(x))/3+X_*(2*c(h[0])*c(h[1])*c(h[2])-(c(x)+c(y)+c(z))/3)
    return d, 4-F+eta*s(h[0])*s(h[1])*s(h[2])+.2*(1-c(h[0])*c(h[1])*c(h[2]))
def jac(f,k,h=1e-5): return np.array([(f(k+h*e)[0]-f(k-h*e)[0])/(2*h) for e in np.eye(3)]).T
def zeros(f,rec,n=4000,seed=0):
    # rec: reciprocal vectors (rows)
    rng=np.random.default_rng(seed);out={}
    for _ in range(n):
        k0=rng.random(3)@rec
        r,info,ok,_m=fsolve(lambda k:f(k)[0],k0,full_output=1,xtol=1e-13)
        if ok==1 and np.abs(f(r)[0]).max()<1e-9:
            u=np.linalg.solve(rec.T,r)%1; u=np.round(u,4)%1
            out.setdefault(tuple(float(q) for q in u),r)
    return out
def mingap(f,rec,n=48):
    g=(np.arange(n)+.5)/n;bad=9
    # smallest |mu| -1 distance where d is small: gap of the inside of the stack = min over k of sqrt(d^2+(1-|mu|)^2)
    for a in np.arange(n)/n:
        for b in np.arange(n)/n:
            for e in np.arange(n)/n:
                d,m=f(np.array([a,b,e])@rec); bad=min(bad,np.sqrt(d@d+(1-abs(m))**2))
    return bad
def stack(f,k,L=24):
    d,m=f(k);sg=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
    D=sum(d[i]*sg[i] for i in range(3));W=m*np.eye(L)-np.diag(np.ones(L-1),-1);Z=np.eye(L)
    H=np.block([[np.kron(Z,D),np.kron(W,np.eye(2))],[np.kron(W.T,np.eye(2)),-np.kron(Z,D)]])
    return H
cub=2*np.pi*np.eye(3);bcc=2*np.pi*np.array([[0,1,1],[1,0,1],[1,1,0]])
if __name__=="__main__":
  for name,f,rec in (("plain cubes",one331,cub),("two copies",two,cub),("three on centred cubes",three,bcc)):
    print("==",name)
    z=zeros(f,rec);tot=0;rows={}
    for u,k in z.items():
        J=jac(f,k);dt=np.linalg.det(J);m=f(k)[1]
        key=(round(float(m),3),int(np.sign(round(dt,5))))
        rows.setdefault(key,[]).append((u,np.round(J,3)))
    for key,v in sorted(rows.items(),key=lambda q:abs(q[0][0])):
        print("share mu=%6.3f hand %+d  places %d  %s"%(key[0],key[1],len(v),"COPY" if abs(key[0])<1 else ""),v[0][0],v[1][0] if len(v)>1 else "")
        if abs(key[0])<1:
            for u,J in v: print("    slopes at",u,J.tolist())
    print("smallest gap inside the stack",round(mingap(f,rec),3))
  print("== stack of 24 layers, three copies: weights (lowest level at the point) and share^24*(1-share^2)")
  for nm,k in (("centre",np.zeros(3)),("+P",np.pi*np.ones(3)),("-P",-np.pi*np.ones(3))):
    e=np.linalg.eigvalsh(stack(three,k));e=np.sort(abs(e));m=three(k)[1]
    # pace in many directions: |E(q)|/q for a small q well above the weight
    q=.02;rng=np.random.default_rng(5);v=[]
    for _ in range(40):
        n=rng.normal(size=3);n/=np.linalg.norm(n);v.append(np.sort(abs(np.linalg.eigvalsh(stack(three,k+q*n))))[0]/q)
    print(nm,"share %.3f"%m,"levels",e[:3],"formula %.3e"%((1-m*m)*abs(m)**24),"pace over directions min %.6f max %.6f"%(min(v),max(v)))
