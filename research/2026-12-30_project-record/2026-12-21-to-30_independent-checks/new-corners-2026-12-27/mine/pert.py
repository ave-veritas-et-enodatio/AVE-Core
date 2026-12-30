# share of the wrong sort for a small cost, from the state with no cost: p_c = |phi|^2, (H_c - E0) phi = -V_c |0>, V_c = the part of the cost that turns the sort of corner c over
from nk import *
from scipy.sparse.linalg import eigsh
def pert(p,x,tp,law='cos',c=0,dT=1e-3):
    n=p.NC; all1=2**n-1; w,v=p.sorts([all1]).low(0,x,tp=tp,tol=1e-6); E0,v0=w[0],v[:,0]
    a,b=cost(1.,law)(p.f)    # per unit T
    par=np.zeros(len(p.occ),int); B=4*p.K; M=(1<<B)-1
    for cc in range(n): par|=(np.array([bin(int(o)).count('1')&1 for o in (p.occ>>(B*cc))&M])<<cc)
    S=p.lit[par^p.bg]; L=sum((((S>>p.seamof[c,z])&1).astype(int))<<z for z in range(4)); q=(b[c][L]*v0.reshape(len(p.occ),1<<p.nb)).ravel(); up=np.vdot(v0,(sum(a[cc][sum((((S>>p.seamof[cc,z])&1).astype(int))<<z for z in range(4))] for cc in range(n))*v0.reshape(len(p.occ),1<<p.nb)).ravel()).real
    p.sorts([all1^(1<<c)]); A=p.op(0,x,tp=tp,shift=E0); D=p.low(0,x,tp=tp,tol=1e-4)[0][0]-E0
    phi,info=cg(A,-q,rtol=1e-6,maxiter=600); s2=np.vdot(q,phi).real
    print("   law %s x %g t' %+.2f: vacuum %.4f a corner, one wrong corner costs %.4f, mean cost %.4f T a corner, share of wrong %.4f T^2 a corner (1%% at T = %.2f), weight of V %.4f, mean step %.3f"%(law,x,tp,E0/n,D,up/n,np.vdot(phi,phi).real,(.01/np.vdot(phi,phi).real)**.5,np.vdot(q,q).real,np.vdot(q,q).real/-s2),flush=True)
if __name__=="__main__":
    w=sys.argv[1]; mx=int(sys.argv[2]); xs=[float(z) for z in sys.argv[3].split(',')]
    if w=='box': p=PK(*ports(2,(0,0,1,1)),mx=mx)
    if w=='eight': p=PK(*ports(4,(0,1,2,3)),mx=mx)
    if w in('own','frame'): N,S,t,C=five(w=='own'); p=PK(N,S,t,carr=C,quarter=True,mx=mx)
    print(w,"at most",mx,"ends, states a sort",len(p.occ)<<p.nb,flush=True)
    for x in xs:
        for tp in (.75,-.75):
            for law in ('cos','sq'): pert(p,x,tp,law)
