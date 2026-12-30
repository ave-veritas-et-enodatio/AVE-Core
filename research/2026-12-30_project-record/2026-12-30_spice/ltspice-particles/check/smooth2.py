"""Plain root price in smooth space, three ends: a floor and a ceiling on graded meshes (fine near the ends).
Floor: maps flat on every triangle with |grad f| <= 1. Ceiling: a real flux (through the edges, balanced in every triangle), its cost counted a little too high (mean of the three corners),
plus what it costs to bring each point end into its smallest triangle. The true value lies between."""
import sys,time; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import numpy as np, scipy.sparse as sp, clarabel; from scipy.spatial import Delaunay
s3=np.sqrt(3)/2; RGB=np.array([(1,0),(-.5,s3),(-.5,-s3)]); E=RGB.copy()                                                      # ends at distance 1 from the middle
def mesh(h,q,nt,rmin,R=1.35):
    pts=[]; r_out=h/(2*np.pi/nt)*.9
    k=int(np.ceil(np.log(r_out/rmin)/np.log(q))); radii=rmin*q**np.arange(k+1)
    for e in E:
        for j,r in enumerate(radii): a=2*np.pi*(np.arange(nt)+.5*(j%2))/nt; pts+=list(e+r*np.c_[np.cos(a),np.sin(a)])
    n=int(R/h)+2; G=np.array([((i+j/2)*h,j*h*s3) for i in range(-2*n,2*n+1) for j in range(-n-2,n+3)]); G=G[np.linalg.norm(G,axis=1)<R]; keep=np.min(np.linalg.norm(G[:,None]-E[None],axis=2),1)>radii[-1]+.55*h; P=np.r_[E,np.array(pts),G[keep]]; D=Delaunay(P); T=D.simplices
    X=P[T]; ar=.5*((X[:,1,0]-X[:,0,0])*(X[:,2,1]-X[:,0,1])-(X[:,2,0]-X[:,0,0])*(X[:,1,1]-X[:,0,1])); T=np.where(ar[:,None]<0,T[:,[0,2,1]],T); ar=abs(ar); ok=ar>1e-14; return P,T[ok],ar[ok]
def solve(c,A,b,cones):
    s=clarabel.DefaultSettings(); s.verbose=False; s.iterative_refinement_max_iter=50; s.max_iter=300; n=A.shape[1]; x=clarabel.DefaultSolver(sp.csc_matrix((n,n)),c,A.tocsc(),b,cones,s).solve(); return x
def floor(P,T):
    N,M=len(P),len(T); X=P[T]; J=np.stack([X[:,1]-X[:,0],X[:,2]-X[:,0]],1); inv=np.linalg.inv(J); r=np.tile(np.arange(M),3); G=[sp.csr_matrix((np.r_[-(inv[:,d,0]+inv[:,d,1]),inv[:,d,0],inv[:,d,1]],(r,np.r_[T[:,0],T[:,1],T[:,2]])),shape=(M,N)) for d in(0,1)]
    q=np.zeros((2,N)); q[:,:3]=RGB.T; Z=sp.csr_matrix((M,N)); rows=[sp.csr_matrix((M,2*N))]+[-sp.hstack([g,Z]) for g in G]+[-sp.hstack([Z,g]) for g in G]; o=np.arange(5*M).reshape(5,M).T.ravel(); b=np.zeros(5*M); b[::5]=1
    x=solve(-q.ravel(),sp.vstack(rows).tocsr()[o],b,[clarabel.SecondOrderConeT(5)]*M); return -x.obj_val/3,str(x.status)
def ceiling(P,T,ar):
    M=len(T); ed={}; F=[]
    for t in range(M):
        for k in range(3): i,j=T[t,(k+1)%3],T[t,(k+2)%3]; key=(min(i,j),max(i,j)); sg=1 if i<j else -1; e=ed.setdefault(key,len(ed)); F.append((t,k,e,sg))
    m=len(ed); F=np.array(F); cnt=np.bincount(F[:,2],minlength=m); inner=cnt==2; new=np.cumsum(inner)-1; F=F[inner[F[:,2]]]; F[:,2]=new[F[:,2]]; m=inner.sum()
    bal=sp.csr_matrix((F[:,3].astype(float),(F[:,0],F[:,2])),shape=(M,m)); src=np.zeros((2,M)); extra=0
    for k in range(3):                                                    # each point end goes to the triangles that touch it, by their share of the angle
        tt=np.where((T==k).any(1))[0]; w=ar[tt]/ar[tt].sum(); src[:,tt]+=np.outer(RGB[k],w); X=P[T[tt]]; extra+=(w*np.linalg.norm(X-E[k],axis=2).max(1)*2/3).sum()     # mean distance in a triangle from its corner: at most 2/3 of the longest side there
    # D at corner c of triangle t = sum over edges k != c of flux x (P_c - P_k)/(2 area)
    rows=[]; X=P[T]
    N3=3*M; Dm=[]
    for d in(0,1):
        r=[];c=[];v=[]
        for cn in range(3): s_=F[:,1]!=cn; f=F[s_]; r.append(f[:,0]*3+cn); c.append(f[:,2]); v.append(f[:,3]*(X[f[:,0],cn,d]-X[f[:,0],f[:,1],d])/(2*ar[f[:,0]]))
        Dm.append(sp.csr_matrix((np.concatenate(v),(np.concatenate(r),np.concatenate(c))),shape=(N3,m)))
    Z=sp.csr_matrix((N3,m)); I=-sp.identity(N3); O=sp.csr_matrix((N3,N3)); sc=sp.diags(np.repeat(ar,3)); Dm=[sc@x for x in Dm]                     # scaled by area so that numbers stay near one
    cone=[sp.hstack([sp.csr_matrix((N3,2*m)),I])]+[-sp.hstack([g,Z,O]) for g in Dm]+[-sp.hstack([Z,g,O]) for g in Dm]; o=np.arange(5*N3).reshape(5,N3).T.ravel()
    zb=sp.csr_matrix((M,m)); zt=sp.csr_matrix((M,N3)); A=sp.vstack([sp.hstack([bal,zb,zt]),sp.hstack([zb,bal,zt]),sp.vstack(cone).tocsr()[o]]); b=np.r_[src.ravel(),np.zeros(5*N3)]
    c=np.r_[np.zeros(2*m),np.ones(N3)/3]; x=solve(c,A,b,[clarabel.ZeroConeT(2*M)]+[clarabel.SecondOrderConeT(5)]*N3); return (x.obj_val+extra)/3,str(x.status)
if __name__=='__main__':
    for h,q,nt,rmin in((.2,1.5,12,1e-3),(.1,1.3,18,1e-4),(.06,1.2,28,1e-5),(.04,1.15,36,1e-5)):
        t=time.time(); P,T,ar=mesh(h,q,nt,rmin); f=floor(P,T); t1=time.time()-t; c=ceiling(P,T,ar) if len(T)<9000 else (np.nan,'-'); print('mesh %.2f, %5d triangles: floor %.4f (%s), ceiling %.4f (%s)  %.0f + %.0f s'%(h,len(T),*f,*c,t1,time.time()-t-t1),flush=True)
