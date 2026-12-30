"""Which part is the rotor? Count the slow waves of three gear nets on the Kelvin foam (14 walls a cell, 3 walls a seam).
 A: a rotor in every voxel, a gear in every wall           -K cos(t_i - t_j)
 B: a rotor in every wall, a three-shaft differential at every seam   -K cos(a_1 + a_2 + a_3)
 C: B, with voxel rotors in mesh through the walls as well  -K' cos(t_i - t_j - a_ij)
"""
import numpy as np, itertools
a=1.0; ell=a/(2*np.sqrt(2)); Ahex=1.5*np.sqrt(3)*ell**2; Asq=ell**2
hexn=[np.array(s)*a/2 for s in itertools.product([1,-1],repeat=3)]
sq=[np.array(v)*a for v in ([1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1])]
half=[v for v in hexn+sq if tuple(v)>tuple(-v)]           # 7 walls a voxel
nb=hexn+sq; n1=len(half)
C1=np.array([ (Ahex/(np.sqrt(3)/2) if abs(np.linalg.norm(v)-np.sqrt(3)/2)<1e-9 else Asq/1.0) for v in half])
vol=a**3/2
def key(v): return tuple(np.round(v,6))
idx={key(v):i for i,v in enumerate(half)}
tri=set()
for u in nb:
    for v in nb:
        w=v-u
        if any(np.allclose(w,x) for x in nb):
            pts=[np.zeros(3),u,v]
            # one representative per translation class
            best=min(tuple(sorted(key(p-q) for p in pts)) for q in pts)
            tri.add(best)
tri=sorted(tri); print('walls a voxel',n1,'seams a voxel',len(tri))
def link(p,q,k):
    d=np.array(q)-np.array(p)
    if key(d) in idx: return idx[key(d)], np.exp(1j*k@np.array(p))
    return idx[key(-d)], -np.exp(1j*k@np.array(q))
def D0(k):
    m=np.zeros((n1,1),complex)
    for i,v in enumerate(half): m[i,0]=np.exp(1j*k@v)-1
    return m
def D1(k):
    m=np.zeros((len(tri),n1),complex)
    for t,(p,q,r) in enumerate(tri):
        for x,y in ((p,q),(q,r),(r,p)):
            i,ph=link(x,y,k); m[t,i]+=ph
    return m
area=[]
for p,q,r in tri: area.append(.5*np.linalg.norm(np.cross(np.array(q)-np.array(p),np.array(r)-np.array(p))))
K2=ell/np.array(area)
k=0.02*np.array([0.36,0.48,0.8]); kk=np.linalg.norm(k)
d0,d1=D0(k),D1(k); print('gauge check',np.abs(d1@d0).max())
A=(d0.conj().T@(C1[:,None]*d0)).real/vol
print('A: slow waves 1, speed %.4f'%(np.sqrt(A[0,0])/kk))
S=np.diag(1/np.sqrt(C1))
def ev(M): return np.sort(np.linalg.eigvalsh(M))
MB=S@(d1.conj().T@(K2[:,None]*d1))@S; w=np.sqrt(np.abs(ev(MB)))
print('B: rates over k:',np.round(w/kk,4))
for g in (0.0,0.01,1.0):
    # full net with voxel rotors of inertia vol*g and gears of stiffness g*C1 in the walls
    if g==0: continue
    n=n1+1; K=np.zeros((n,n),complex); K[:n1,:n1]=d1.conj().T@(K2[:,None]*d1)
    J=np.concatenate([-np.eye(n1),d0],1); K+=g*J.conj().T@(C1[:,None]*J)
    M=np.diag(np.concatenate([C1,[g*vol]])); s=np.diag(1/np.sqrt(np.diag(M)))
    w=np.sqrt(np.abs(ev(s@K@s)))
    print('C with g=%.2f: lowest rates'%g,np.round(w[:6],4),' (light at this k would be %.4f)'%kk)
d=3.5e-29; c=299792458.0; hbar=1.054571817e-34; al=1/137.036
print('stiffness of a seam gear 1/(4 pi alpha) = %.1f beats = %.0f J'%(1/(4*np.pi*al),hbar*c/d/(4*np.pi*al)))
print('walls in a row from 13.5 billion light-years: %.1e'%(13.5e9*9.4607e15/d))
