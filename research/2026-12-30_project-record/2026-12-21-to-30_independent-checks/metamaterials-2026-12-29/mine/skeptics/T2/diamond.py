# four-port net (diamond), plain spin rule. cubic edge a=1. Own work, T2.
import numpy as np, itertools
from scipy.optimize import minimize
d=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/4.
sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1,-1]).astype(complex)
S=[sx,sy,sz];I=np.eye(2)
pairs=list(itertools.combinations(range(4),2))
third=np.array([v for v in itertools.product((-3,-1,1,3),repeat=3) if sorted(map(abs,v))==[1,1,3] and sum(v)%4==3])/4.
assert len(third)==12
def f_so(k,t,t3,lam):
    f=(t*np.exp(1j*d@k)).sum()+(t3*np.exp(1j*third@k)).sum()
    g=np.zeros(3)
    for l,(a,b) in zip(lam,pairs): g+=l*8*np.cross(d[a],d[b])*2*np.sin(k@(d[a]-d[b]))
    return f,g
def H(k,t,t3,lam):
    f,g=f_so(k,t,t3,lam)
    A=sum(g[i]*S[i] for i in range(3))
    return np.block([[A,f*I],[np.conj(f)*I,-A]])
def E2(k,*p):
    f,g=f_so(k,*p); return abs(f)**2+g@g
X=2*np.pi*np.eye(3)
def metric(r,*p,h=2e-3):
    # E^2 = m^2 + q.G.q ; G from central second differences (even part), 4th order
    K=X[r];G=np.zeros((3,3));E0=E2(K,*p)
    def sd(v):
        F=lambda s:E2(K+s*v,*p)
        return (-F(2*h)+16*F(h)-30*E0+16*F(-h)-F(-2*h))/(12*h*h)/2
    e=np.eye(3)
    for i in range(3): G[i,i]=sd(e[i])
    for i in range(3):
        for j in range(i): G[i,j]=G[j,i]=(sd(e[i]+e[j])-sd(e[i]-e[j]))/4
    return np.sqrt(E0),G
if __name__=="__main__":
    t=np.ones(4);t3=np.zeros(12)
    lam=np.ones(6)
    m,G=metric(0,t,t3,lam); print("G at X_x, lam=1:",np.diag(G))
    l0=np.sqrt(G[0,0]/G[1,1]); lam=lam*l0
    m,G=metric(0,t,t3,lam); print("even pace needs lam/t =",l0,"G",np.diag(G))
    # check matrix spectrum = +-E doubly
    k=np.array([.3,1.1,-.7]);print(np.linalg.eigvalsh(H(k,t,t3,lam)),np.sqrt(E2(k,t,t3,lam)))
    # zeros: search
    rng=np.random.default_rng(1);z=set()
    B=2*np.pi*np.array([[-1,1,1],[1,-1,1],[1,1,-1]])
    for _ in range(400):
        r=minimize(E2,rng.random(3)@B,args=(t,t3,lam),tol=1e-14)
        if r.fun<1e-10:
            u=np.round(np.linalg.solve(B.T,r.x)%1,3)%1; z.add(tuple(u+0.))
        else: z.add(("other min",round(r.fun,3)))
    print("zeros in cell coordinates:",z)
    # uneven
    M=np.array([1e-4,3e-4,7e-4]) # m_x,m_y,m_z
    sg=np.array([[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])
    te=1+(M@sg)/4
    for r in range(3):
        m,G=metric(r,te,t3,lam); v2=np.trace(G)/3
        print("copy",r,"weight",m,"G/v2 off: yz %.3e zx %.3e xy %.3e"%(G[1,2]/v2,G[0,2]/v2,G[0,1]/v2)," diag-1",np.diag(G)/v2-1)
    print("m/sum t:",M/4)
