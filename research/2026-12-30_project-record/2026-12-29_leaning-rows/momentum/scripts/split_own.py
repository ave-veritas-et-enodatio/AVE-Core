# Can a wave that fell in split in two with nothing missing? Paper only: beats and turns, nothing stepped in time.
# Units c = s = 1. A wave with turn k has the beat W(k) at rest. A lean v against it adds -v S(k).
import numpy as np
rng=np.random.default_rng(7)
def W_nn(k): return 2*np.sqrt((np.sin(k/2)**2).sum(-1))
def S_nn(k): return np.sin(k)
wrap=lambda k:(k+np.pi)%(2*np.pi)-np.pi
print("1. All three waves on one row, against the lean. Beats add up where 4 v cos(a/4) cos(b/4) cos((a+b)/4) = 1:")
worst=0
for _ in range(20000):
    a,b=rng.uniform(0,np.pi,2)
    if a+b>np.pi: continue
    v=1/(4*np.cos(a/4)*np.cos(b/4)*np.cos((a+b)/4))
    f=lambda x:2*np.sin(x/2)-v*np.sin(x)
    worst=max(worst,abs(f(a)+f(b)-f(a+b)))
print("   largest miss of the formula over 20,000 tries: %.1e. Smallest lean, for long waves: 1/4"%worst)
def share(v,near=None,n=400,m=6000):
    got=tot=0
    e=np.array([1.,0,0])
    while tot<n:
        k=rng.uniform(-np.pi,np.pi,3)
        w=W_nn(k)-v*S_nn(k)@e
        if near is not None and abs(w)>near: continue
        q=rng.uniform(-np.pi,np.pi,(m,3))
        q[:m//3]=k/2+rng.normal(0,0.25,(m//3,3))          # some tries near half and half
        q[m//3:m//2]=k*rng.uniform(0,1,(m//2-m//3,1))+rng.normal(0,0.03,(m//2-m//3,3))
        r=k-q
        f=W_nn(q)-v*S_nn(q)@e+W_nn(r)-v*S_nn(r)@e-w
        got+=(f<-1e-9).any(); tot+=1
    return got/tot
print("2. Dice in all directions, links to nearest neighbors: share of all short waves that can split, and of those near beat nought")
for v in (0.0,0.2,0.5,1.0,1.05,1.2,1.5):
    a=share(v); b=share(v,0.02,100) if v>=1.05 else float('nan')
    print("   lean %.2f: %.2f   near beat nought: %.2f"%(v,a,b))
print("3. Rule 3 (short waves outrun light, W = root of the sum of g(k_i)^2, g = k sqrt(1+(k/2.2)^6), links hold the whole turn):")
g=lambda k:k*np.sqrt(1+(k/2.2)**6); W3=lambda k:np.sqrt((g(k)**2).sum(-1))
k=rng.uniform(-np.pi,np.pi,(100000,3)); d=W3(k)-2*W3(k/2)
print("   beat of a wave minus the beats of its two halves: least %.1e, never below nought (so each can split, whatever the lean: with S(k)=k the lean drops out)"%d.min())
n=6.1e42
print("4. From one wave to the %.1e it takes to pull on the lean by order one: %.0f steps of 2.7 times"%(n,np.log(n)))
