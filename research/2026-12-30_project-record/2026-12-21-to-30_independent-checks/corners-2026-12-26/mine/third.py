# A third trial state: ring signs mostly plus, but kept over no distance. Weight exp(x*(K4*sum squares + K6*sum hexagons)) on the sign settings; x large = full vacuum, x below its own critical value = no free running.
from flux import *
r=.75; P=3.05
q=q0(N0,e,P,r); base=E(q,P); U,s1,V=np.linalg.svd(q); G=U@V
def cost(sg): return 24*(E(q0(N0,e,P,r,sg),P)-base)
def ov(sg): 
    U,_,V=np.linalg.svd(q0(N0,e,P,r,sg)); return abs(np.linalg.det((np.eye(2*N0)+G.conj().T@(U@V))/2))**24
one=np.ones(len(e))
x=one.copy(); x[0]=-1; print("one seam turned: cost %.2f, overlap of the two seas of 24 kinds %.3f"%(cost(x),ov(x)))
print("all hexagons minus per hexagon %.2f, all squares minus per square %.2f"%(cost(solve(pats['hexagons']))/len(hx),cost(solve(pats['squares']))/len(sq)))
# is the cost additive in the rings? fit on random dilute settings
rng=np.random.default_rng(1); A=[];y=[]
for f in (.01,.02,.04,.08,.15,.3,.5):
    for _ in range(3):
        sg=np.where(rng.random(len(e))<f,-1.,1.); nq=sum(np.prod(sg[list(R)])<0 for R in sq); nh=sum(np.prod(sg[list(R)])<0 for R in hx); A.append((nq,nh)); y.append(cost(sg)); print("turned %.2f: squares minus %d, hexagons minus %d, cost %.2f"%(f,nq,nh,y[-1]))
c,res,_,_=np.linalg.lstsq(np.array(A,float),np.array(y),rcond=None); print("fit per ring: square %.2f, hexagon %.2f"%tuple(c),"rest",np.round(np.array(y)-np.array(A)@c,1))
