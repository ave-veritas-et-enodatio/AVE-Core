from q2a import *
r=float(sys.argv[1]) if len(sys.argv)>1 else .79
F=lambda x,m:4/3*(np.sqrt(m*m+4*np.asarray(x,float))-m)
def meanF(h,m): # h random halves, F over total
    mult=lambda J2:comb(h,(h-J2)//2)-(comb(h,(h-J2)//2-1) if (h-J2)//2-1>=0 else 0)
    return sum((J2+1)*mult(J2)*F(J2/2*(J2/2+1),m) for J2 in range(h%2,h+1,2))/2**h
X,e=box(2); n=len(X); ne=len(e); rng=np.random.default_rng(3)
print("corners",n,"seams",ne)
def full(P,m,extra=0.):  # strict: sea of price P', half-lit seams at random; ends of N kinds independent of each other: each corner has 4N levels
    pass
for P in (2.6,2.8,3.0,3.2,3.4,3.6,4.0):
    q=q0(n,e,P,r); U,sv,V=np.linalg.svd(q); e1=(P*2*n-sv.sum())/n
    occ=1-np.real(np.einsum('ij,ji->i',U,V)).mean()              # per level occupation*2 -> n = (1 - P-direction cosine)/2
    rnd=np.mean([E(q0(n,e,P,r,rng.choice((-1.,1.),ne)),P) for _ in range(4)])/n
    x=np.ones(ne); x[0]=-1; cm=E(q0(n,e,P,r,x),P)-e1*n; x[0]=0; co=E(q0(n,e,P,r,x),P)-e1*n
    q2=np.block([[P*np.eye(2),-r*I2-np.diag([1,-1])],[-r*I2+np.diag([1,-1]),P*np.eye(2)]]); iso=4*P-np.linalg.svd(q2,compute_uv=False).sum()
    print("P %.2f per kind: sea %.4f, random signs %.4f, seams by themselves(2 a corner) %.4f | x24: sea %.2f random %.2f single %.2f | difference random-sea x24 %.2f | one seam turned x24 %.2f, shut x24 %.2f | ends a corner %.2f"%(P,e1,rnd,2*iso,24*e1,24*rnd,48*iso,24*(rnd-e1),24*cm,24*co,24*2*occ),flush=True)
