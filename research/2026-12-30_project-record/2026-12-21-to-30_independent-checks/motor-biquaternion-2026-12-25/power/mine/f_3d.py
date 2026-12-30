# (f) three directions: H = alpha.k + beta (M s(x) + d); checkered pattern: cubes of side 1 with s=+-1 (sharp), or smooth s=sin sin sin
import numpy as np, itertools, time
from scipy.sparse import csr_matrix, kron, identity, diags, bmat
from scipy.sparse.linalg import eigsh, LinearOperator, minres
from scipy.linalg import eigh
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1,-1]).astype(complex)]
tz=np.diag([1,-1]);tx=np.array([[0,1],[1,0]])
al=[np.kron(tz,x) for x in s];be=np.kron(tx,np.eye(2)).astype(complex)
def build(M,d,k,n,shape):
    # G=pi*(l,m,p): all even or all odd, |.|<=n
    ev=[i for i in range(-n,n+1) if i%2==0];od=[i for i in range(-n,n+1) if i%2]
    G=np.array(list(itertools.product(ev,ev,ev))+list(itertools.product(od,od,od)))
    N=len(G);
    H=np.zeros((4*N,4*N),complex)
    D=G[:,None,:]-G[None,:,:]
    if shape=='sharp':
        with np.errstate(divide='ignore'): c=np.where(D%2!=0,2/(1j*np.pi*np.where(D==0,1,D)),0)
        S=c.prod(2)
    else:
        c=np.where(D==1,1/(2j),0)+np.where(D==-1,-1/(2j),0);S=c.prod(2)
    H+=np.kron(M*S+d*np.eye(N),be)
    K=np.pi*G+np.array(k)
    for a in range(3): H+=np.kron(np.diag(K[:,a]),al[a])
    return H,G
def low(M,d,k,n,shape):
    H,G=build(M,d,k,n,shape); N=len(H)
    from scipy.linalg import eigh
    # lowest positive level: number of neg levels = N/2 -> index N/2
    w=eigh(H,eigvals_only=True,subset_by_index=[N//2-2,N//2+1],driver='evr'); return w
def A(M,n,shape):
    H,G=build(1.,0,(0,0,0),n,shape); i0=np.where((G==0).all(1))[0][0]
    a=0
    for j,g in enumerate(G):
        if j!=i0: a+=abs((H[4*j:4*j+4,4*i0:4*i0+4]@be)[0,0])**2/(np.pi**2*(g@g)) if (g%2!=0).all() else 0
    return a*M*M
for shape in('smooth','sharp'):
  for M in(1.,3.):
    for n in(3,4,5):
        t=time.time();e=1e-3
        v=[low(M,0,np.array(kk)*e,n,shape)[2:]/e for kk in((0,0,1),(1/3**.5,)*3)]
        r=low(M,e,(0,0,0),n,shape)[2:]/e
        a=A(M,n,shape)
        print(shape,"M",M,"n",n,"speed(001)",np.round(v[0],6),"speed(111)",np.round(v[1],6),"offset",np.round(r,6),"| A",round(a,6),"1-2A/3 form",round((1+a/3)/(1+a),6),"(1-A)/(1+A)",round((1-a)/(1+a),6),"1D M/sinhM",round(M/np.sinh(M),4),"%.0fs"%(time.time()-t),flush=True)
