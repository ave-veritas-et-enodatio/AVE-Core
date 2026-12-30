"""The smallest example of a place inside that sits in no single part: three parts of three levels each
(the three-qutrit code of 1999, the example of 1411.7041). One thing with three levels is stored.
Checked: (1) each part alone is pure noise, whatever is stored; (2) any two of the three give the thing back, whole;
(3) the third part is not needed and holds nothing of it; (4) the number of links between one part and the other two."""
import numpy as np, itertools
w=np.zeros((27,3))
idx=lambda a,b,c:9*a+3*b+c
for a,b,c in ((0,0,0),(1,1,1),(2,2,2)): w[idx(a,b,c),0]=1/np.sqrt(3)
for a,b,c in ((0,1,2),(1,2,0),(2,0,1)): w[idx(a,b,c),1]=1/np.sqrt(3)
for a,b,c in ((0,2,1),(1,0,2),(2,1,0)): w[idx(a,b,c),2]=1/np.sqrt(3)
rng=np.random.default_rng(1)
def red(psi,keep):
    t=psi.reshape(3,3,3); t=np.moveaxis(t,keep,range(len(keep))); d=3**len(keep); m=t.reshape(d,-1); return m@m.conj().T
S=lambda r:-sum(x*np.log(x) for x in np.linalg.eigvalsh(r) if x>1e-14)
worst1=0; ent=[]
for _ in range(200):
    a=rng.normal(size=3)+1j*rng.normal(size=3); a/=np.linalg.norm(a); psi=w@a
    for p in range(3):
        r=red(psi,[p]); worst1=max(worst1,np.abs(r-np.eye(3)/3).max()); ent.append(S(r))
print(f"(1) one part alone, 200 random things stored: furthest from pure noise {worst1:.1e}")
print(f"(4) links between one part and the other two: {np.mean(ent)/np.log(2):.6f} (log2 3 = {np.log2(3):.6f}), the same whatever is stored: spread {np.ptp(ent):.1e}")
# (2) recovery with parts 0 and 1: |a,b> -> |b-a mod 3> gives the stored label, the rest is fixed noise shared with part 2
def recover(p,q):
    r=[x for x in range(3) if x not in (p,q)][0]; best=1
    for _ in range(50):
        a=rng.normal(size=3)+1j*rng.normal(size=3); a/=np.linalg.norm(a); psi=(w@a).reshape(3,3,3)
        out=np.zeros((3,3,3),complex)           # out[label, rest, third]
        for x in itertools.product(range(3),repeat=3):
            u,v=x[p],x[q]; lab=((v-u)*(1 if (q-p)%3==1 else -1))%3; out[lab,u,x[r]]+=psi[x]
        # undo: make "rest" independent of the label by a label-controlled shift that acts on the two parts only
        for sh in itertools.product(range(3),repeat=3):
            o2=np.zeros_like(out)
            for lab in range(3):
                for u in range(3): o2[lab,(u+sh[lab])%3]=out[lab,u]
            m=o2.reshape(3,9); U,sv,_=np.linalg.svd(m); f=sv[0]; v=np.abs(np.vdot(a,U[:,0]))   # f=1: the label is linked to nothing; v=1: it is the thing stored
            if f>1-1e-12 and v>1-1e-12: break
        else: best=0
    return best
print("(2) whole thing back from parts",{(p+1,q+1):recover(p,q) for p,q in ((0,1),(1,2),(0,2))},"(1 = always, without the third)")
# (3) second way: what two parts share with a reference that is linked to the stored thing
ref=np.zeros((3,27),complex)
for i in range(3): ref[i]=w[:,i]/np.sqrt(3)
T=ref.reshape(3,3,3,3)
def H(keep):
    t=np.moveaxis(T,keep,range(len(keep))); m=t.reshape(3**len(keep),-1); return S(m@m.conj().T)/np.log(2)
for A in ([1],[2],[3],[1,2],[2,3],[1,3]):
    print(f"(3) shared with the stored thing by part(s) {A}: {H([0])+H(A)-H([0]+A):.6f} bits of {2*np.log2(3):.6f}")
print("Energy: none is defined here. The code is a list of links, not a rule for how they change.")
