"""After the note was opened. 1: what A,B,A and B,A,B do when run at a corner (forward and back in turn). 2: rounds of the two dials along a real passage, click after click, with the state followed.
3: which way the half unit of a corner points in a vacuum with definite ring signs."""
from clicks import *
print("\n---- after")
f=n@np.eye(3); ports=n
F=[T(v,120) for v in ports]; run=lambda w: np.linalg.multi_dot([ (F[p] if k%2==0 else D(F[p])) for k,p in reversed(list(enumerate(w)))])
for w1,w2 in (((0,1,0),(1,0,1)),): 
    X,Y=run(w1),run(w2); print("run A,B,A forward/back/forward against B,A,B: same",eq(X,Y),"; A,B,A = - click B:",eq(X,-F[1]),"; B,A,B = - click A:",eq(Y,-F[0]))
print("one port crossed three times as run: = one click",eq(run((0,0,0)),F[0]),"; three thirds never come together")
def forms(u,v): return u*v*(u**4-v**4), u**8+14*u**4*v**4+v**8, u**12-33*u**8*v**4-33*u**4*v**8+v**12
def rounds(z): return np.angle(z[1:]/z[:-1]).sum()/(2*np.pi)
s0=s; res={}; low={}
for a,b in itertools.permutations(range(4),2):
    H=D(F[b])@F[a]; ax=np.array([np.trace(1j*H@s0[k]).real/2 for k in range(3)]); ax/=np.linalg.norm(ax); w,V=np.linalg.eigh(np.tensordot(ax,s0,1))
    for e in (0,1):
        for deg in (0,20):
            psi=V[:,e]*np.cos(np.radians(deg/2))+V[:,1-e]*np.sin(np.radians(deg/2)); path=[T(ports[a],120*t)@psi for t in np.linspace(0,1,1500)]; p2=F[a]@psi; path+=[T(ports[b],-120*t)@p2 for t in np.linspace(0,1,1500)][1:]
            P=np.array(path); _,W,X=forms(P[:,0],P[:,1]); first=(rounds(W[:1500]),rounds(X[:1500])); al=(rounds(W),rounds(X)); K=res.setdefault(deg,{}); k=tuple(np.round(first,2)+0)+tuple(np.round(al,2)+0); K[k]=K.get(k,0)+1
            one=[ (np.cos(t)*np.eye(2)-1j*np.sin(t)*np.tensordot(ax*np.sign(1),s0,1))@psi for t in np.linspace(0,np.pi/2,1500)]
print("real passage, click by click: (W first click, chi first click, W in and out, chi in and out): how many of 24",res)
# the corner: even/odd (first factor) times half unit. A crossing by port a: even to odd with click a, odd to even with its inverse
up=np.array([[0,0],[1,0]]); g=[np.kron(up,F[a])+np.kron(up.T,D(F[a])) for a in range(4)]
print("four crossings: all count a minus against each other",all(np.abs(g[a]@g[b]+g[b]@g[a]).max()<1e-12 for a,b in itertools.combinations(range(4),2)),"; product of the four = even/odd up to a factor",[np.round((g[0]@g[1]@g[2]@g[3])[k,k],6) for k in range(4)])
axes=[]
for a,b in ((0,1),(0,2),(0,3)):
    H=D(F[b])@F[a]; ax=np.array([np.trace(1j*H@s0[k]).real/2 for k in range(3)]); axes.append(ax/np.linalg.norm(ax))
for z,ax in enumerate(axes):
    S=np.kron(np.eye(2),np.tensordot(ax,s0,1)); S2=np.kron(np.diag([1,-1]),np.eye(2))
    # direction read in the even state; walls at this corner = pairs of seams
    E=np.kron(np.diag([1,0]),np.eye(2)); SE=E@S@E; print("direction along axis",z,": count against each of the six walls at the corner (even state):",[("minus" if np.abs(E@(SE@(g[a]@g[b])+(g[a]@g[b])@SE)@E).max()<1e-12 else "plus") for a,b in itertools.combinations(range(4),2)])
