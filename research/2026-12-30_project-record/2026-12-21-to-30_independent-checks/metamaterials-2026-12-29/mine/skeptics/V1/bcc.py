# Q2 way without skew: body-centred cubes (cell a=1), one direction of depth, hops to 2nd neighbours. x_i=k_i/2.
# H = sum v_i G_i + sin k4 G4 + (m+cos k4 + r(k)) G0 ; wall copies sit where v=0 and |m+r|<1, hand = sign det dv/dk.
import numpy as np, itertools as it
from scipy.optimize import fsolve
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1.,-1]).astype(complex); s0=np.eye(2)
G=[np.kron(sx,s) for s in (sx,sy,sz)]+[np.kron(sy,s0),np.kron(sz,s0)]
def v(k,a,b):
    x=np.asarray(k)/2; s,c=np.sin(x),np.cos(x)
    return np.array([s[i]*(a*c[(i+1)%3]*c[(i+2)%3]+2*b*c[i]) for i in range(3)])
T=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/2
def r(k,A,B,g):
    k=np.asarray(k); return A*np.prod(np.cos(k/2))+B*np.cos(k).sum()/3+g*np.sin(T@k).sum()/4
def jac(k,a,b,e=1e-5): return np.array([(v(k+e*u,a,b)-v(k-e*u,a,b))/(2*e) for u in np.eye(3)]).T
B1=2*np.pi*np.array([[1,1,0],[1,0,1],[0,1,1]])   # reciprocal net
def canon(k):
    f=np.linalg.solve(B1.T,k); f=f-np.floor(f+1e-7); return tuple(np.round(f,5)%1)
def zeros(a,b,n=9):
    out={}
    g=(np.arange(n)+.31)/n
    for f in it.product(g,g,g):
        k0=B1.T@np.array(f); k,inf,ok,_=fsolve(lambda q:v(q,a,b),k0,full_output=1,xtol=1e-13)
        if ok==1 and abs(v(k,a,b)).max()<1e-10 and abs(np.linalg.det(jac(k,a,b)))>1e-5: out[canon(k)]=k
    return out
P=np.pi*np.ones(3); names={canon(np.zeros(3)):'Gamma',canon(np.array([2*np.pi,0,0])):'H',canon(P):'P',canon(-P):"P'"}
for d in ((1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)): names[canon(np.pi*np.array(d))]='N'
if __name__=='__main__':
    for a,b in ((1,-.25),(1,-.4),(1,-.1),(1,.25),(.3,-.5)):
        Z=zeros(a,b); L={}
        for c,k in Z.items():
            h=int(np.sign(np.linalg.det(jac(k,a,b)))); L.setdefault((names.get(c,'other'),h),[]).append(k)
        print('a=%.2f b=%.2f zeros:'%(a,b),{q:len(w) for q,w in L.items()},'sum of hands',sum(h*len(w) for (n,h),w in L.items()))
        A,B,g=-6.,3.,0.
        if (a,b)==(1,-.25):
            print('  r at zeros, A=-6 B=3:',{q:sorted(set(np.round([r(k,A,B,0) for k in w],3))) for q,w in L.items()})
            for g in (0.,.3):
              for m in np.arange(-10,8.01,.25):
                cnt=[(q[0],q[1],round(m+r(k,A,B,g),3)) for q,w in L.items() for k in w if abs(m+r(k,A,B,g))<1-1e-9]
                if cnt:
                    s={}; 
                    for n,h,M in cnt: s[(n,h)]=s.get((n,h),0)+1
                    print('   g=%.1f m=%+.2f copies %d net %+d'%(g,m,len(cnt),sum(c[1] for c in cnt)),s, [c for c in cnt] if len(cnt)<=3 and abs(m-3)<.6 else '')
