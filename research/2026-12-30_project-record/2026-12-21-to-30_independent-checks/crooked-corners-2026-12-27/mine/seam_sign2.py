"""The same for all four ways: E(way,T) - E(---, none turned) = c G + sum_a T_a p u_a^2 + sum_{a<b} (k + q (T_a+T_b) + r T_a T_b) u_a.u_b + w sum_a u_a^2"""
from costly import *
rng=np.random.default_rng(6)
def corner(w3,etas,g,t,n):
    def f(idx):
        m=len(idx)+1; w=[Way(m,*w3,1),Way(m,*w3,-1)]
        return e4(w[0],sum(g[a]*w[0 if etas[a]>0 else 1].seam(0,k+1,n[a],t[a]/g[a]) for k,a in enumerate(idx)))[2]
    one=[f([a]) for a in range(4)]; return sum(one)/2+sum(f([a,b])-one[a]-one[b] for a,b in itertools.combinations(range(4),2))
P=list(itertools.combinations(range(4),2)); data=[]
for k in range(5):
    g=rng.uniform(.4,1.6,4); t=.75*g*rng.uniform(.5,2,4); n=tet+.6*rng.normal(size=(4,3)); n/=np.linalg.norm(n,axis=1)[:,None]; data.append((g,t,n,corner((-1,-1,-1),[1]*4,g,t,n)))
for w3 in ((-1,-1,-1),(1,-1,1),(-1,-1,1),(1,-1,-1)):
    R=[];Y=[]
    for g,t,n,b0 in data:
        u=(g*t)[:,None]*n
        for q in range(5):
            T=rng.integers(0,2,4) if q else np.zeros(4,int)
            R.append([sum(g[a]**2*g[b]**2 for a,b in P),(u*u).sum(),sum(u[a]@u[b] for a,b in P),sum(T[a]*u[a]@u[a] for a in range(4)),sum((T[a]+T[b])*u[a]@u[b] for a,b in P),sum(T[a]*T[b]*u[a]@u[b] for a,b in P)]); Y.append(corner(w3,list(1-2*T),g,t,n)-b0)
    s,res,_,_=np.linalg.lstsq(np.array(R),np.array(Y),rcond=None); print("".join("+-"[z<0] for z in w3),"G, sum u^2, S, T u^2, (T+T)S, TT S:",np.round(s,5),"left over",res,flush=True)
