"""A wall with L sides for a costly electron: lowest order that goes round it, exact. Part odd in the wall's sign = <V R V R ... V>, L crossings, R=-1/(x n). Coefficient of 1/x^(L-1) as a polynomial in the step t."""
from lce import *
def odd(N,seams,way,eta,t,quarter):
    st,at=states(N); D=len(st); n=np.array([bin(k).count("1") for k in range(65536)])[st&65535]+np.array([bin(k).count("1") for k in range(65536)])[st>>16]; R=np.where(n>0,-1/np.maximum(n,1),0)
    I=np.array([s[0] for s in seams],np.int32); J=np.array([s[1] for s in seams],np.int32); M=np.array([np.tensordot(np.array(s[2],float),sig,1)@isy for s in seams],complex).ravel().copy(); P=ctypes.c_void_p; p=lambda z: z.ctypes.data_as(P); d=ctypes.c_double; r=[]
    for u in ((1.,)*N,(-1.,)+(1.,)*(N-1)):
        U=np.array(u)
        def V(v): y=np.empty(D,complex); v=np.ascontiguousarray(v,complex); lib.mvq(ctypes.c_long(D),p(st),p(at),N,len(seams),p(I),p(J),p(U),p(M),d(t),d(eta),d(0.),*way,quarter,p(v),p(y)); return y
        v=np.zeros(D,complex); v[0]=1; a=V(v)
        for k in range(N-2): a=V(R*a)*1. if k<N-2 else a
        r.append(np.vdot(V(v),R*a) if False else np.vdot(v,V(R*a)))
    return (r[0]-r[1])/2
if __name__=="__main__":
    for L in (3,4,5):
        s=[(k,(k+1)%L,np.array([np.cos(2*np.pi*k/L),np.sin(2*np.pi*k/L),0])) for k in range(L)]
        for q in (0,1):
            for eta in (1,-1):
                for w in FAIR:
                    ts=np.array([0,.4,.8,1.2,1.6,2.0])[:L+1]; v=np.array([odd(L,s,w,eta,t,q) for t in ts]); c=np.linalg.solve(np.vander(ts,increasing=True),v)
                    print("wall of %d, %s, %s eta %+d: "%(L,"quarter" if q else "plain  ",nm(w),eta)+" ".join("%+.4f%s t^%d"%(z.real,"" if abs(z.imag)<1e-9 else "%+.4fi"%z.imag,k) for k,z in enumerate(c) if abs(z)>1e-7),flush=True)
