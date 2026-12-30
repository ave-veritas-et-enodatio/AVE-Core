import numpy as np, itertools, time, sys
from box import *
S=netbox(2,(0,0,1,1)); x=3.; t=.75
def free(sg,Q=0):
    H=np.zeros((16,16),complex); N=2
    H=np.zeros((8*N,8*N),complex)
    for (i,j,a),c in zip(S,sg):
        B=j-N; ea=slice(4*i,4*i+2); pa=slice(4*i+2,4*i+4); eb=slice(4*N+4*B,4*N+4*B+2); pb=slice(4*N+4*B+2,4*N+4*B+4); m=np.tensordot(tet[a],sig,1)@isy
        H[ea,eb]+=-t*c*np.eye(2); H[pa,pb]+=t*c*np.eye(2); H[ea,pb]+=c*m; H[pa,eb]+=(-c*m).conj().T
    H+=H.conj().T; H[np.diag_indices(8*N)]=np.tile([x,x,-x,-x],2*N); w=np.linalg.eigvalsh(H); k=8*N//2+Q
    return w[:k].sum()+4*x*N
al=[(free(sg),free(sg,1),free(sg,2),np.prod(sg)) for sg in itertools.product((1,-1),repeat=8)]
for pr in (1,-1): print("free ends, product of seam signs",pr,"lowest: none, one, two electrons more",*[round(min(z[q] for z in al if z[3]==pr),5) for q in (0,1,2)])
if len(sys.argv)>1:
  for h in ((1,1,1,1),(1,1,1,-1)):
    for Q in (0,2):
        t0=time.time(); b=Box(4,S,Q); print("half units at 120, hands",h,"Q",Q,"dim",b.dim,b.low(2*np.pi/3,h,x,k=1),"%.0fs"%(time.time()-t0),flush=True)
