"""After the skeptics: is 'direction of the half unit TIMES are the two seams of that axis lit alike' kept by every move and every ring move? One corner, own program."""
import numpy as np, itertools
s=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]); I=np.eye(2)
n=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/3**.5
U=lambda v,d: .5*I-1j*d*3**.5/2*np.tensordot(v,s,1)
X=np.array([[0,1],[1,0]]);Z=np.diag([1,-1.])
def seam(o,e):
    m=np.eye(1)
    for k in range(4): m=np.kron(m,o if k in e else np.eye(2))
    return m
P=[np.diag([1,0.]),np.diag([0,1.])]            # even, odd count of ends
kr=lambda a,b,c: np.kron(np.kron(a,b),c)       # count, seams, half unit
hop=lambda e: sum(kr(X@P[p],seam(X,[e]),U(n[e],1-2*p)) for p in (0,1))
pas=lambda e,f: sum(kr(P[p],seam(X,[e,f]),U(n[f],2*p-1)@U(n[e],1-2*p)) for p in (0,1))
def d(e,f): return sum(kr(P[p],np.eye(16),1j*U(n[f],2*p-1)@U(n[e],1-2*p)) for p in (0,1))
def K(e,f): return d(e,f)@kr(np.eye(2),seam(Z,[e,f]),I)
c=lambda A,B:abs(A@B-B@A).max(); a=lambda A,B:abs(A@B+B@A).max()
Ks=[K(0,k) for k in (1,2,3)]
print('kept by the four crossings',max(c(k,hop(e)) for k in Ks for e in range(4)),'by the six ring parts',max(c(k,pas(e,f)) for k in Ks for e,f in itertools.combinations(range(4),2)))
print('by a cost for lit seams',max(c(k,kr(np.eye(2),seam(Z,[e]),I)) for k in Ks for e in range(4)),' among each other they count a minus',max(a(x,y) for x,y in itertools.combinations(Ks,2)))
print('direction alone against the ring parts',[['-' if a(d(0,k),pas(e,f))<1e-9 else '+' for e,f in itertools.combinations(range(4),2)] for k in (1,2,3)])
# clean ports with unequal turns
rng=np.random.default_rng(4); q,_=np.linalg.qr(rng.normal(size=(4,4)))
A=[v[0]*I-1j*np.tensordot(v[1:],s,1) for v in q]
print('any four quaternions at right angles: worst trade off a clean minus',max(abs(A[k]@A[j].conj().T@A[i]+A[i]@A[j].conj().T@A[k]).max() for i,j,k in itertools.permutations(range(4),3)),
 ' braid rule off by at least',min(min(abs(A[i]@A[j]@A[i]-g*A[j]@A[i]@A[j]).max() for g in (1,-1)) for i,j in itertools.combinations(range(4),2)),'turns',np.round(2*np.degrees(np.arccos(abs(q[:,0]))),1))
