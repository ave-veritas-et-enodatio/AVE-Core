"""Plain root price in smooth space, three ends at 120 degrees: a rigorous floor from below. Any map f of the plane (two parts) whose slopes satisfy |grad f| <= 1 (root of all four squares)
gives a floor sum over the ends of color x f(end) for the cost. Maps that are flat on each triangle of a fine mesh are such maps, so every number here is a true floor."""
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from star import *
def floor(n,pad,law='plain'):
    P,W=net('six',lambda x,y,R=n+pad:max(abs(2*y/np.sqrt(3)),abs(x+y/np.sqrt(3)),abs(x-y/np.sqrt(3)))<=R+1e-9); N=len(P); idx={(round(2*x),round(y*2/np.sqrt(3))):i for i,(x,y) in enumerate(P)}
    T=[]                                                    # triangles: up and down
    for (a,b),i in idx.items():
        r=idx.get((a+2,b)); u=idx.get((a+1,b+1)); d=idx.get((a+1,b-1))
        if r is not None and u is not None: T.append((i,r,u))
        if r is not None and d is not None: T.append((i,r,d))
    T=np.array(T); M=len(T); G=[]
    X=P[T]; J=np.stack([X[:,1]-X[:,0],X[:,2]-X[:,0]],1); inv=np.linalg.inv(J)                                            # grad f = inv @ (f1-f0, f2-f0)
    for d in(0,1): c1,c2=inv[:,d,0],inv[:,d,1]; G.append(sp.csr_matrix((np.r_[-(c1+c2),c1,c2],(np.r_[np.arange(M)]*0+0 if 0 else np.tile(np.arange(M),3),np.r_[T[:,0],T[:,1],T[:,2]])),shape=(M,N)))
    q=np.zeros((2,N))
    for k in range(3): q[:,at(P,n*np.cos(2*np.pi*k/3),n*np.sin(2*np.pi*k/3))[0]]+=RGB[k]
    Z=sp.csr_matrix((M,N)); rows=[sp.csr_matrix((M,2*N))]+[-sp.hstack([g,Z]) for g in G]+[-sp.hstack([Z,g]) for g in G]; order=np.arange(5*M).reshape(5,M).T.ravel(); A=sp.vstack(rows).tocsr()[order].tocsc(); b=np.zeros(5*M); b[::5]=1
    s=clarabel.DefaultSettings(); s.verbose=False; x=clarabel.DefaultSolver(sp.csc_matrix((2*N,2*N)),-q.ravel(),A,b,[clarabel.SecondOrderConeT(5)]*M,s).solve(); return -x.obj_val/3/n,str(x.status),N
for n,pad in((4,2),(8,4),(16,6),(28,8)): t=time.time(); r=floor(n,pad); print('n = %2d: floor %.4f of the star, %s, %d places (%.0f s)'%(n,r[0],r[1],r[2],time.time()-t),flush=True)
