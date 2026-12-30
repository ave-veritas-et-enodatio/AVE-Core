"""Own check of the gear net, written before the page and without its code (numpy only).
Units: T = pull-out torque of one seam = 1, J = inertia of one wall rotor = 1, time in sqrt(J/T), length in d = one voxel.
"""
import numpy as np, itertools
np.set_printoptions(precision=5, suppress=True)

# ---------- 1. flat foam (honeycomb of voxels): Bloch waves. rotors on walls, seams hold the sum of three
a1=np.array([1,0.]); a2=np.array([.5,np.sqrt(3)/2])
def flat(k):
    # edges of the triangular net of voxels: e0 along a1, e1 along a2, e2 along a2-a1 ; two triangles a cell
    p=lambda v: np.exp(1j*np.dot(k,v))
    # up: r->r+a1->r+a2->r : e0(r)+e2(r+a1)-e1(r);  down: r+a1->r+a1+a2->r+a2 : e1(r+a1) - e0(r+a2) - e2(r+a1)
    return np.array([[1,-1,p(a1)],[-p(a2),p(a1),-p(a1)]])
for name,u in (('along x',(1,0)),('along y',(0,1)),('at 20 deg',(np.cos(.349),np.sin(.349)))):
    kk=0.02; D=flat(kk*np.array(u)); w=np.sqrt(np.clip(np.linalg.eigvalsh(D.conj().T@D),0,None))
    print('flat foam',name,'| rates/k:',(w/kk).round(4),'  -> one still pattern, ONE slow wave at c = d/2, one fast')
print('top rate of the flat net', np.sqrt(max(np.linalg.eigvalsh(flat(np.array([x,y])).conj().T@flat(np.array([x,y]))).max() for x in np.linspace(0,6.3,60) for y in np.linspace(0,7.3,60))).round(4),'(sqrt 6 = 2.4495)')

# ---------- 2. solid foam, Kelvin's cell with 14 walls: voxels on a body-centred net
P=2*np.array([[-.5,.5,.5],[.5,-.5,.5],[.5,.5,-.5]])/1.0   # primitive vectors, cube edge 2
Pi=np.linalg.inv(P)
nb=[np.array(v,float) for v in itertools.product((-1,1),repeat=3)]+[np.array(v,float)*2 for v in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]
isn=lambda v:any(np.allclose(v,n) for n in nb)
E=[]
for n in nb:
    if not any(np.allclose(n,-m) for m in E): E.append(n)
tri=set()
for i,j in itertools.permutations(range(14),2):
    if isn(nb[j]-nb[i]):
        vs=sorted([(0.,0.,0.),tuple(nb[i]),tuple(nb[j])]); s=np.array(vs[0]); tri.add(tuple(tuple((np.array(v)-s).round(6)) for v in vs))
# a triangle of three neighbours is a seam only if nothing lies nearer: Kelvin's foam has 36 seams a cell /3 = 12 per voxel
print('walls a voxel',len(E),' triangles of neighbours',len(tri),'(12 expected: 7 walls, 12 seams, 6 corners, 1-7+12-6 = 0)')
def solid(k):
    M=np.zeros((len(tri),len(E)),complex)
    for t,(A,B,C) in enumerate(tri):
        A,B,C=map(np.array,(A,B,C))
        for s,e in ((A,B),(B,C),(C,A)):
            d=e-s
            for i,n in enumerate(E):
                if np.allclose(d,n): M[t,i]+=np.exp(1j*k@s)
                elif np.allclose(d,-n): M[t,i]-=np.exp(1j*k@e)
    return M
for u in ((1,0,0),(1,1,0),(1,1,1),(1,2,3)):
    kk=0.01; k=kk*np.array(u)/np.linalg.norm(u); M=solid(k); w=np.sqrt(np.clip(np.linalg.eigvalsh(M.conj().T@M),0,None))/kk
    G=np.array([[np.exp(1j*k@n)-1 for n in E]]);  pushw=np.sqrt(np.linalg.eigvalsh(G@G.conj().T))/kk
    print('solid foam',u,'| still:',int((w<1e-3).sum()),' slow waves:',int(((w>1e-3)&(w<20)).sum()),w[(w>1e-3)&(w<20)].round(4),'| rotors IN the voxels: slow waves 1, speed',pushw.round(4))
# own magnet on every wall (a favourite angle), strength W: floor under light
W=0.3; k=np.array([1e-4,0,0]); M=solid(k); w=np.sqrt(np.linalg.eigvalsh(M.conj().T@M+W*np.eye(len(E))))
print('with a favourite angle on every wall, W = 0.3: slowest rate',w.min().round(5),'= sqrt W',np.sqrt(W).round(5),'-> nothing slower gets in')

# ---------- 3. rings where each wall wants a half turn: E = sum W(1+cos(difference)), W = 1
def ring(n,seed,steps=20000,h=.05):
    r=np.random.default_rng(seed); f=r.uniform(0,2*np.pi,n)
    for _ in range(steps):
        d=f-np.roll(f,-1); g=-np.sin(d)+np.sin(np.roll(d,1)); f=f-h*g
    d=(f-np.roll(f,-1))%(2*np.pi); return (1+np.cos(d)).sum(), np.degrees(d)
for n in (3,4,5,6):
    e=[ring(n,s) for s in range(8)]; m=min(e,key=lambda q:q[0]); print('ring of',n,'least energy %.4f W'%m[0],' each wall gets',m[1].round(2),'  share of the worst strain per wall %.4f'%(m[0]/n/2), ' found:',sorted(set(round(q[0],3) for q in e)))
x=np.linspace(0,2*np.pi,721); print('ring of 3, two needles opposite, third anywhere: energy',(1+np.cos(np.pi)+1+np.cos(x)+1+np.cos(np.pi-x)).round(6).min(),'to',(1+np.cos(np.pi)+1+np.cos(x)+1+np.cos(np.pi-x)).round(6).max(),'-> to swap one hand for the other costs 0.5 W')
# meshed gears for comparison: E = sum (1-cos(a_i+a_j)): three at rest carry no strain, and cannot turn
def turnfree(n):
    Q=2*np.eye(n)+np.roll(np.eye(n),1,0)+np.roll(np.eye(n),-1,0) if n>2 else None
    return np.linalg.eigvalsh(Q).round(4)
print('meshed gears, stiffness of the ring: three',turnfree(3),'(none free: cannot turn)  four',turnfree(4),'(one free: turns)')
# ---------- 4. one seam by hand, the other two shafts held
S=np.linspace(0,2*np.pi,100001); tq=np.sin(S); up=np.trapezoid(np.clip(tq,0,None),S); dn=np.trapezoid(np.clip(tq,None,0),S)
print('one seam, slow hand: put in to 180 deg %.5f T, given back to 360 deg %.5f T, strongest at %.1f deg'%(up,dn,np.degrees(S[tq.argmax()])))
