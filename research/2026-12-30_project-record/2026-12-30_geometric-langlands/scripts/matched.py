"""What happens to light's two hands when the contact side and the ring side are not matched.
Every coupling between two rings (or two contacts) that the net's own turns allow is tried one at a time,
strength s times the main term, first on the rings only, then matched on the contacts too."""
import pickle, itertools, numpy as np
from srsnet import V8, VSET, reduce_pt
cm,cv,M,verts=pickle.load(open("M.pkl","rb"))
X=np.array(cm)/16.0; cv=[np.array(v) for v in cv]; d=1/(2*np.sqrt(2)); n=6
# --- all proper turns (with shifts) that carry the net onto itself, in sixteenths
R=[]
for p in itertools.permutations(range(3)):
    for s in itertools.product((1,-1),repeat=3):
        m=np.zeros((3,3),int)
        for i in range(3): m[i,p[i]]=s[i]
        if round(np.linalg.det(m))==1: R.append(m)
ops=[]
Vs=[np.array(v) for v in V8]
for m in R:
    v0=m@Vs[0]
    for w in Vs[:4]:
        t=w-v0
        if all(tuple((m@v+t)%8) in VSET for v in Vs): ops.append((m,2*t)); 
print("turns of the net that work (per primitive cell):",len(ops))
def act(op,mid,dirn):
    m,t=op; p=m@np.array(mid)+t; rep,T=reduce_pt(tuple(p)); j=cm.index(rep)
    return j,np.array(T),int(np.sign((m@dirn)@cv[j]))
# --- orbits of pairs (contact i at home, contact j shifted by T), nearest first
B=[np.array(v) for v in ((-8,8,8),(8,-8,8),(8,8,-8))]
pairs=[]
for c in itertools.product(range(-3,4),repeat=3):
    T=sum(ci*b for ci,b in zip(c,B))
    for i in range(6):
        for j in range(6):
            r=np.array(cm[j])+T-np.array(cm[i]); L=int(r@r)
            if 0<L<=int((2.05*d*16)**2): pairs.append((L,i,j,tuple(int(x) for x in T)))
pairs.sort(); seen=set(); orbits=[]
for L,i,j,T in pairs:
    if (i,j,T) in seen: continue
    orb={}; ok=True; stack=[(i,j,T,1)]
    for op in ops:
        a,Ta,sa=act(op,cm[i],cv[i]); b,Tb,sb=act(op,np.array(cm[j])+np.array(T),cv[j])
        for key,s in (((a,b,tuple(int(x) for x in Tb-Ta)),sa*sb),((b,a,tuple(int(x) for x in Ta-Tb)),sa*sb)):
            if key in orb and orb[key]!=s: ok=False
            orb[key]=s
    seen|=set(orb)
    orbits.append((np.sqrt(L)/16/d,orb,ok))
def mat(entries,k):
    A=np.zeros((6,6),complex)
    for (i,j,T),s in entries.items(): A[i,j]+=s*np.exp(1j*(k@(X[j]+np.array(T)/16.0-X[i])))
    return A
def Mk(k):
    A=np.zeros((6,6),complex)
    for (i,j,T),s in M.items(): A[i,j]+=s*np.exp(1j*(k@(X[j]+np.array(T)/16.0+X[i])))
    return A
def two(k,Bk,Ak):
    # contact energy matrix Ak, ring energy matrix Bk: rates squared of the two travelling waves
    m=Mk(k); La=np.linalg.cholesky(Ak); H=La.conj().T@m.conj().T@Bk@m@La
    w=np.sort(np.linalg.eigvalsh((H+H.conj().T)/2))[-2:]
    return np.sqrt(w)
rng=np.random.default_rng(3); dirs=rng.normal(size=(200,3)); dirs/=np.linalg.norm(dirs,axis=1)[:,None]
s=0.02; q=0.02/d     # weak coupling, long wave: k d = 0.02
print("\n distance  pairs  allowed   ring side only: |split|/(s k d) largest, mean    power of kd    matched on both sides: largest split")
for r,orb,ok in orbits:
    cnt=len(orb)/6
    if not ok: print(f"  {r:5.3f} d  {cnt:4.0f}   no (its own turns cancel it)"); continue
    I=np.eye(6)
    sp=[];sp2=[];mt=[]
    for u in dirs[:120]:
        k=u*q; Bk=I+s*mat(orb,k)
        w=two(k,Bk,I); sp.append((w[1]-w[0])/w.mean())
        w=two(2*k,I+s*mat(orb,2*k),I); sp2.append((w[1]-w[0])/w.mean())
    for _ in range(300):
        k=rng.uniform(-1,1,3)*4*np.pi; Bk=I+s*mat(orb,k)
        if np.linalg.eigvalsh(Bk)[0]<=0.05: continue
        w=two(k,Bk,Bk.T); mt.append((w[1]-w[0])/w.mean())
    sp=np.array(sp); sp2=np.array(sp2)
    pw=np.log2(sp2.max()/sp.max()) if sp.max()>1e-9 else float('nan')
    print(f"  {r:5.3f} d  {cnt:4.0f}   yes      {sp.max()/(s*q*d):8.4f} {sp.mean()/(s*q*d):8.4f}      {pw:5.2f}      {max(mt):.1e}")
