"""Hand rule for turning the positron's step over at ONE seam (costly end, 1/x^3, flip rule): with u_a = g_a t_a n_a at a corner (n outward) and v = sum of u_a:
E(eta) - E(all alike) = sum over corners of [ - sum_a (turned) u_a^2 - sum_{a<b} 2 (turned_a + turned_b) u_a.u_b ]  (guess); checked against full fourth order at one corner."""
from costly import *
rng=np.random.default_rng(5)
def f(etas,g,t,n,idx):
    m=len(idx)+1; w1=Way(m,-1,-1,-1,1); w2=Way(m,-1,-1,-1,-1)
    return e4(w1,sum(g[a]*(w1 if etas[a]>0 else w2).seam(0,k+1,n[a],t[a]/g[a]) for k,a in enumerate(idx)))[2]
def corner(etas,g,t,n):
    one=[f(etas,g,t,n,[a]) for a in range(4)]; return sum(one)/2+sum(f(etas,g,t,n,[a,b])-one[a]-one[b] for a,b in itertools.combinations(range(4),2))
g=rng.uniform(.4,1.6,4); t=.75*g*rng.uniform(.5,2,4); n=tet+.6*rng.normal(size=(4,3)); n/=np.linalg.norm(n,axis=1)[:,None]; u=(g*t)[:,None]*n; b0=corner([1]*4,g,t,n)
for et in ([-1,1,1,1],[1,1,-1,1],[-1,-1,1,1],[-1,1,-1,-1],[-1]*4):
    T=np.array(et)<0; hand=-sum(T[a]*u[a]@u[a] for a in range(4))-2*sum((int(T[a])+int(T[b]))*u[a]@u[b] for a,b in itertools.combinations(range(4),2))
    print(et,"sum %.5f hand %.5f"%(corner(et,g,t,n)-b0,hand),flush=True)
print("fit: sum_a T_a (p u_a^2) + sum_{a<b} (q (T_a+T_b) + r T_a T_b) u_a.u_b + s (T_a+T_b-2T_aT_b) (u_a^2+u_b^2)")
R=[];Y=[]
for k in range(6):
    g=rng.uniform(.4,1.6,4); t=.75*g*rng.uniform(.5,2,4); n=tet+.6*rng.normal(size=(4,3)); n/=np.linalg.norm(n,axis=1)[:,None]; u=(g*t)[:,None]*n; b0=corner([1]*4,g,t,n)
    for _ in range(4):
        T=rng.integers(0,2,4); P=list(itertools.combinations(range(4),2))
        R.append([sum(T[a]*u[a]@u[a] for a in range(4)),sum((T[a]+T[b])*u[a]@u[b] for a,b in P),sum(T[a]*T[b]*u[a]@u[b] for a,b in P),sum((T[a]+T[b]-2*T[a]*T[b])*(u[a]@u[a]+u[b]@u[b]) for a,b in P)]); Y.append(corner(list(1-2*T),g,t,n)-b0)
s,res,_,_=np.linalg.lstsq(np.array(R),np.array(Y),rcond=None); print("p,q,r,s",np.round(s,5),"left over",res)
