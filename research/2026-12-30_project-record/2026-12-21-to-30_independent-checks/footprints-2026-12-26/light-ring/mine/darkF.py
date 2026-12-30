# Dark vacuum with F(L) as it is, bare price P0.
import sys,numpy as np,functools; from math import comb
sys.path[:0]=['/home/user/audit25/chk','/home/user/audit25/chk/rerun/footprints']
from own_balance import Sea,foam
from fp_dark import two_voxels,seam_hold,many_walls
import scipy.sparse as sp, scipy.sparse.linalg as spl
from scipy.sparse.csgraph import connected_components
f=foam("kelvin",3); N=24
def meanF(h,F):          # h halves at random (h even): mean of F over their total
    mult=lambda J:comb(h,h//2-J)-(comb(h,h//2-J-1) if h//2-J-1>=0 else 0)
    return sum((2*J+1)*mult(J)*F(J*(J+1.)) for J in range(h//2+1))/2**h
def one_wall(P0,F,t=1.):
    modes=4*N; f1=F(2.); H=np.zeros((9,9))
    H[1,1]=2*P0; H[2,2]=2*P0+2*f1; H[0,1]=H[1,0]=t*np.sqrt(modes)*.5; H[0,2]=H[2,0]=t*np.sqrt(modes*.75)
    more=lambda m:t*np.sqrt((m+1)*(modes-m))
    for m in range(2,8): H[m+1,m+1]=2*m*P0+2*meanF(m+m%2,F)
    H[1,3]=H[3,1]=more(1)*.5; H[2,3]=H[3,2]=more(1)*np.sqrt(.75)
    for m in range(2,7): H[m+1,m+2]=H[m+2,m+1]=more(m)
    return np.linalg.eigvalsh(H)[0]
@functools.lru_cache(None)
def turn_blocks(n,most):
    pairs,units,twice,one,two,turning=many_walls(n,most); T=turning.tocsr(); k,lab=connected_components(T,directed=False); bl=[]
    o=np.argsort(lab,kind='stable'); cut=np.flatnonzero(np.diff(lab[o]))+1
    for ii in np.split(o,cut): w,v=np.linalg.eigh(T[ii][:,ii].toarray()); bl.append((ii,w,v))
    return pairs,units,twice,one,two,bl
def voxel(P0,F,t,n=14,most=5):
    pairs,units,twice,one,two,bl=turn_blocks(n,most); f1=F(2.); R=[];C=[];V=[]
    for ii,w,v in bl:
        M=(v*F(np.maximum(np.round(w,9),0)))@v.T; r,c=np.nonzero(np.abs(M)>1e-12); R.append(ii[r]);C.append(ii[c]);V.append(M[r,c])
    FT=sp.csr_matrix((np.concatenate(V),(np.concatenate(R),np.concatenate(C))),shape=(len(pairs),)*2)
    H=sp.diags(pairs*2*P0+units*f1+twice*(4*P0+2*meanF(2,F)))+t*np.sqrt(4*N)*one+t*np.sqrt(2*(4*N-1))*two; st=np.r_[1.,np.full(len(pairs)-1,1e-4)]
    lo=lambda h:float(spl.eigsh(h.tocsr(),k=1,which='SA',v0=st,tol=1e-10,return_eigenvectors=False)[0])
    return lo(H+FT)-lo(H+sp.diags(units*f1))
_s={}
def dark(area,r,P0,F,draws=6,most=5):
    k=(area,r)
    if k not in _s: _s[k]=Sea(f,area,r)
    sea=_s[k]; mu=.375*F(2.); E=P0+mu; e=2*mu       # half a voxel's cost with two halves on it, for each half
    out={}; one={x:one_wall(P0,F,x) for x in np.unique(np.round(sea.t,6))}
    out['one']=sum(one[x] for x in np.round(sea.t,6))/f.n
    rng=np.random.default_rng(5); ch=np.mean([sea.level(E,rng.choice((-1.,1.),f.nw))/f.n for _ in range(draws)]); apart=sum(two_voxels(E,x,sea.ratio) for x in sea.t)/f.n
    dr=2*E/(2*E+e); out['more']=N*(ch-apart)*dr
    w=f.d1.tocsr(); hold=np.array([N*seam_hold(E,sea.t[w.indices[w.indptr[s]:w.indptr[s+1]]],sea.ratio) for s in range(f.ns)])*dr*2*E/(2*E+2*e)
    out['rings']=-float((hold**2).sum())/(3*e)/f.n; out['voxel']=voxel(P0,F,float(np.sqrt(np.mean(sea.t**2))),most=most); out['all']=sum(out.values()); return out
if __name__=="__main__":
    from fp_dark import dark as old
    for area,r,I,E in ((False,.85,1.035,12.30),(True,.849,1.065,12.27)):
        sea=Sea(f,area,r); A=sea.hop/I; o=old(sea,E,N,A)
        print("old code",{k:round(float(o[k]),3) for k in ('one_wall','more_walls','rings','voxel','best')})
        for most in (4,5,6): print("mine, old law, most",most,{k:round(v,3) for k,v in dark(area,r,E-.75*A,lambda x:A*np.asarray(x),most=most).items()},flush=True)
