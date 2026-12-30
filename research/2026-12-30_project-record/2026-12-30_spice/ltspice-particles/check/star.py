"""How much does it cost to join two or three ends when every VOXEL asks a price for the flux it carries? Solved as a cone problem, no circuit.
Voxel's flux moment P = sum over its walls of (flux out through the wall) x (place of the wall from the voxel's middle). A wall counts for both voxels it lies between, once
from each side, so all moments add up to the sum over the ends of (flux of the end) x (place of the end), whatever the net looks like.
TWO ENDS, one color. Price x length of P: the lengths can't add up to less than the length of the sum, so the cost is never under price x distance. On any net.
THREE ENDS, colors as phasors 1, w, w^2 (w = a third of a turn). Now P has two parts (Pa, Pb), each a vector in space. In a plane write them as a 2 x 2 table M.
  plain root:             price x sqrt(sum of all four squares)          a rebate where two colors cross
  crossing in full:       price x sqrt(sum of squares + 2 |det M|)       = the sum of the table's two stretches (its nuclear norm)
  For any turn R the second is never under the sum over all entries of R x M. Add up over all voxels and take the best R: the cost is never under
  price x |x1 + w^2 x2 + w x3| with the places of the ends as complex numbers. That is the length of the star (Fermat's point) as long as no corner is over 120 degrees,
  and in an electrician's words three times the positive-sequence part of the three places. On any net.
The plain root on a net comes out lower than in smooth space (0.86 to 0.89, against 0.927 to 0.943 by smooth.py and smooth2.py), because a voxel that only reads its moment
doesn't notice flux that runs in and out so that the moment stays nought. In the circuit the small ordinary part keeps such flux down."""
import numpy as np, scipy.sparse as sp, clarabel, sys, time
def net(kind,keep):
    """places of voxels, pairs that share a wall. step = 1"""
    P=[];I={}
    for i in range(-60,61):
        for j in range(-60,61):
            x=(i,j) if kind=='rows' else (i+j/2,j*np.sqrt(3)/2)
            if keep(*x): I[(i,j)]=len(P); P.append(x)
    d=[(1,0),(0,1)] if kind=='rows' else [(1,0),(0,1),(-1,1)]
    return np.array(P,float),[(I[k],I[(k[0]+a,k[1]+b)]) for k in I for a,b in d if (k[0]+a,k[1]+b) in I]
def cost(P,W,ends,law='voxel',nc=2,where=None,size=None):
    """ends: {place index: color vector}. where: place of every wall (default: halfway). law 'voxel' plain root, 'full' crossing colors in full, 'wall' every wall for itself. Returns cost in units of price x step, and the flux in every wall"""
    n,m=len(P),len(W); a,b=np.array(W).T; k=np.arange(m); B=sp.csr_matrix((np.r_[np.ones(m),-np.ones(m)],(np.r_[a,b],np.r_[k,k])),shape=(n,m))       # flux out of a voxel
    q=np.zeros((nc,n)); 
    for i,w in ends.items(): q[:,i]+=np.atleast_1d(w)
    if law in('voxel','full'):                                                       # P of voxel a: + flux x half the step
        w=(P[a]+P[b])/2 if where is None else where; M=[sp.csr_matrix((np.r_[(w-P[a])[:,d],-(w-P[b])[:,d]],(np.r_[a,b],np.r_[k,k])),shape=(n,m)) for d in(0,1)]; N=n
    else: M=[sp.diags(np.linalg.norm(P[b]-P[a],axis=1),format='csr')]; N=m
    nv=nc*m+N; c=np.r_[np.zeros(nc*m),np.ones(N)]; eq=sp.hstack([sp.block_diag([B]*nc),sp.csr_matrix((nc*n,N))]); r=1+nc*len(M)
    if law=='full':                                                        # t over both |(a+d, b-c)| and |(a-d, b+c)|: two cones a voxel
        O=sp.csr_matrix((n,m)); X,Y=M; T=[sp.csr_matrix((n,nc*m)),]; I=-sp.identity(n); z0=sp.csr_matrix((n,n)); R3=[[sp.hstack([sp.csr_matrix((n,2*m)),I])]+[sp.hstack([g,z0]) for g in ((sp.hstack([-X,-s_*Y]),sp.hstack([s_*Y,-X])))] for s_ in(1,-1)]
        A=[eq]; order=np.arange(3*n).reshape(3,n).T.ravel()
        for q3 in R3: A.append(sp.vstack(q3).tocsr()[order])
        A=sp.vstack(A).tocsc(); s=clarabel.DefaultSettings(); s.verbose=False
        x=clarabel.DefaultSolver(sp.csc_matrix((nv,nv)),c,A,np.r_[q.ravel(),np.zeros(6*n)],[clarabel.ZeroConeT(nc*n)]+[clarabel.SecondOrderConeT(3)]*(2*n),s).solve(); z=np.array(x.x); return x.obj_val,z[:nc*m].reshape(nc,m),z[nc*m:]
    rows=[sp.hstack([sp.csr_matrix((N,nc*m)),-sp.identity(N)])]
    for t in range(nc):
        for D in M: rows.append(sp.hstack([sp.csr_matrix((N,t*m)),-D,sp.csr_matrix((N,(nc-1-t)*m+N))]))
    G=sp.vstack(rows).tocsr(); order=np.arange(r*N).reshape(r,N).T.ravel(); A=sp.vstack([eq,G[order]]).tocsc()
    s=clarabel.DefaultSettings(); s.verbose=False; s.static_regularization_constant=1e-7; s.iterative_refinement_max_iter=50; s.max_iter=400
    x=clarabel.DefaultSolver(sp.csc_matrix((nv,nv)),c,A,np.r_[q.ravel(),np.zeros(r*N)],[clarabel.ZeroConeT(nc*n)]+[clarabel.SecondOrderConeT(r)]*N,s).solve()
    if str(x.status)!='Solved': print('     not solved:',x.status,law,x.obj_val,x.r_prim,x.r_dual)
    z=np.array(x.x); return x.obj_val,z[:nc*m].reshape(nc,m),z[nc*m:]
s3=np.sqrt(3)/2; RGB=np.array([(1,0),(-.5,s3),(-.5,-s3)])
def at(P,x,y): d=((P-[x,y])**2).sum(1); i=d.argmin(); return i,d[i]**.5
if __name__=='__main__':
    print('two ends (one color and its opposite), cost over price x distance')
    for kind in('rows','six'):
        P,W=net(kind,lambda x,y:abs(x)<=9 and abs(y)<=9)
        for (x,y) in((6,0),(4,4),(6,3),(6,2),(3,5.2)):
            i,j=at(P,0,0)[0],at(P,x,y)[0]; L=np.hypot(*(P[j]-P[i])); r=[cost(P,W,{i:1.,j:-1.},law,1)[0]/L for law in('voxel','wall')]; print('  %-5s to (%.1f, %.1f), %.3f steps: price on the voxel %.4f, on each wall alone %.4f'%(kind,*P[j],L,*r))
    print('three ends on a net with six neighbors, n steps from the middle, over the length of the star (3 n)')
    for n,pad in((3,0),(3,3),(6,2),(12,3),(20,4)):
        t=time.time(); P,W=net('six',lambda x,y,R=n+pad:max(abs(2*y/np.sqrt(3)),abs(x+y/np.sqrt(3)),abs(x-y/np.sqrt(3)))<=R+1e-9)
        e={at(P,n*np.cos(2*np.pi*k/3),n*np.sin(2*np.pi*k/3))[0]:RGB[k] for k in range(3)}; v=cost(P,W,e)[0]; u=cost(P,W,e,'full')[0]; w=cost(P,W,e,'wall')[0] if n<=6 else np.nan
        print('  n = %2d, net %2d wide, %4d voxels: plain root %.4f, crossing in full %.4f, each wall alone %.4f   (%.0f s)'%(n,n+pad,len(P),v/3/n,u/3/n,w/3/n,time.time()-t),flush=True)
    print('an uneven net (random places, walls halfway between neighbors that touch)'); from scipy.spatial import Voronoi; rng=np.random.default_rng(3)
    for L in(16,28):
        A=rng.uniform(-L/2-3,L/2+3,(int((L+6)**2*1.0),2))
        for _ in range(3): V=Voronoi(A); A=np.array([V.vertices[r].mean(0) if (r:=V.regions[V.point_region[i]]) and -1 not in r and np.abs(V.vertices[r]).max()<L else A[i] for i in range(len(A))])
        V=Voronoi(A); W=[];w=[]
        for (i,j),r in zip(V.ridge_points,V.ridge_vertices):
            if -1 in r: continue
            W.append((i,j)); w.append(V.vertices[r].mean(0))
        P=A; w=np.array(w); ok=np.abs(w).max(1)<L/2+2.5; W=[x for x,o in zip(W,ok) if o]; w=w[ok]; use=sorted({i for x in W for i in x}); re_={i:k for k,i in enumerate(use)}; P=P[use]; W=[(re_[i],re_[j]) for i,j in W]; R=L/2-1
        for name,ang in(('two ends',(0,30,60,90)),('three ends',(0,40,80))):
            o={}
            for law in(('voxel','wall') if name=='two ends' else('voxel','full')):
                o[law]=[]
                for g in ang:
                    if name=='two ends': i,j=[at(P,s_*R*np.cos(np.radians(g)),s_*R*np.sin(np.radians(g)))[0] for s_ in(1,-1)]; o[law].append(cost(P,W,{i:1.,j:-1.},law,1,w)[0]/np.hypot(*(P[i]-P[j])))
                    else: ii=[at(P,R*np.cos(np.radians(g)+2*np.pi*k/3),R*np.sin(np.radians(g)+2*np.pi*k/3))[0] for k in range(3)]; z=P[ii]@[1,1j]; o[law].append(cost(P,W,{i:RGB[k] for k,i in enumerate(ii)},law,2,w)[0]/abs(z@np.exp(-2j*np.pi*np.arange(3)/3)))
            print('  %d voxels, %s %s'%(len(P),name,{k:[round(float(x),4) for x in v] for k,v in o.items()}),flush=True)
