import numpy as np, sys
exec(open('/mnt/project-files/key-framings/double-end/scan.py').read().split("k=rng.normal")[0])
adj=np.zeros((6,6))
for i,j,d in bonds: adj[i,j]+=1
print("levels of the corner net at rest", np.round(np.linalg.eigvalsh(adj),4))
def lev(k,mu,s,t): 
    w=np.linalg.eigvalsh(H(k,mu,1,s,t)); return np.sort(abs(w))
for p in (.5,.1):
    s,t=np.sqrt(p),np.sqrt(1-p)
    print("plain share",p)
    for mu in (4.0,0.0,-2.0):
        l=lev(np.zeros(3),mu,s,t)
        print("  price %5.2f: levels at rest"%mu, np.round(l,4), " at nought:",int((l<1e-9).sum()))
    # speed of the light one at price 0
    for n in ([1,0,0],[1,1,0],[1,1,1],[.3,.5,.81]):
        n=np.array(n,float)/np.linalg.norm(n)
        print("  price 0, small wave along",np.round(n,2)," levels/k", np.round(lev(1e-3*n,0,s,t)[:6]/1e-3,4))
