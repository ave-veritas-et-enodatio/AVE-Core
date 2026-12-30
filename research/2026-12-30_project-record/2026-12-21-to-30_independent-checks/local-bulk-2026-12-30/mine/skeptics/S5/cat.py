import os
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np, itertools
rng=np.random.default_rng(5)
# cat (|0..0>+|1..1>)/sqrt2, each qubit measured along any direction (t,f).
# message = the state left over, a|0..0>+b|1..1>: two angles rounded to B bits each. settings exact or rounded too.
def basis(t,f): # rows: outcome s, <s|0>,<s|1>
    return np.array([[np.cos(t/2),np.exp(-1j*f)*np.sin(t/2)],[-np.exp(1j*f)*np.sin(t/2),np.cos(t/2)]])
def rnd(x,L,B): 
    q=L/2**B; return np.round(x/q)*q
def squash(a,b,B):
    r=np.hypot(abs(a),abs(b)); t=2*np.arctan2(abs(b),abs(a)); f=(np.angle(b)-np.angle(a))%(2*np.pi)
    if B: t=rnd(t,np.pi,B); f=rnd(f,2*np.pi,B)
    return np.cos(t/2),np.sin(t/2)*np.exp(1j*f)
def model(U,B):
    n=len(U); P={():(1.0,2**-.5,2**-.5+0j)}
    for k in range(n):
        Q={}
        for s,(p,a,b) in P.items():
            w=[]
            for o in (0,1):
                x=a*U[k][o,0]; y=b*U[k][o,1]
                pr=abs(x)**2+abs(y)**2 if k<n-1 else abs(x+y)**2
                w.append((pr,x,y))
            tot=w[0][0]+w[1][0]
            for o in (0,1):
                pr,x,y=w[o]
                if pr<1e-300: Q[s+(o,)]=(0,1,0j); continue
                Q[s+(o,)]=(p*pr/tot,)+(squash(x,y,B) if k<n-1 else (1,0j))
        P=Q
    return np.array([P[s][0] for s in itertools.product((0,1),repeat=n)])
def exact(U):
    A=np.array([1+0j]);C=np.array([1+0j])
    for u in U: A=np.kron(A,u[:,0]);C=np.kron(C,u[:,1])
    return abs(A+C)**2/2
for n in (3,6,10):
  for B in (None,4,6,8,10,12):
    d=[]
    for kind in ("any","equator","mixed"):
      for _ in range(6):
        t=np.arccos(rng.uniform(-1,1,n)) if kind=="any" else np.full(n,np.pi/2)
        if kind=="mixed": t=rng.choice([0.05,np.pi/2,3.0,1.0],n)
        f=rng.uniform(0,2*np.pi,n)
        U=[basis(a,b) for a,b in zip(t,f)]
        d.append(.5*abs(model(U,B)-exact(U)).sum())
    print(n,B,"worst miss (half the summed difference) %.2e"%max(d))
