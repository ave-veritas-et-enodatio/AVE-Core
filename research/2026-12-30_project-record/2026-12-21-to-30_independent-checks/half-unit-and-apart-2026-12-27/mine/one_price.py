"""List H: does a foam's own shape break left and right for an electron if ALL corners have ONE price? (the refuter's find, on larger foams)
Ends exclude, half a unit, pull along the seam. levels of [[A,D],[D+,-A]] at the longest wave, i.e. least singular value of A+iD.
Own matrices; the foams (seams, directions, triangles, rooms) are the author's (ho_net.foam). usage: one_price.py voxels seed kind tie"""
import sys, os, numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import splu, eigsh, LinearOperator
from scipy.optimize import minimize_scalar
T="/home/user/audit41/tree/research/2026-12-23_spherical-voxel-working-scripts/"
sys.path+= [T+"handoff",T+"corners"]
import ho_net
kind,vox,seed,tie=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
f=ho_net.foam(kind,vox,seed); a,b=np.array(f["a"],int),np.array(f["b"],int); n=np.array(f["n"],float); n/=np.linalg.norm(n,axis=1)[:,None]
w,L,room,N=np.array(f["w"]),np.array(f["length"]),np.array(f["room"]),f["N"]
LONG,AREA=2**(1/3)*2**.5/4,2**(2/3)*2**.5/4
g=.5*w/np.sqrt(room[a]*room[b])/(.5*AREA*6); t=.75*g*(1 if tie=="area" else LONG/L)
give=np.zeros(N); np.add.at(give,a,t*np.sqrt(room[b]/room[a])); np.add.at(give,b,t*np.sqrt(room[a]/room[b]))
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def build(price,k=np.zeros(3)):
    ph=np.exp(1j*L*(n@k)); one=np.eye(2)
    M=sp.csr_matrix((-t*ph,(a,b)),shape=(N,N)); M=sp.kron(M+M.conj().T,one)+sp.kron(sp.diags(price),one)
    K=0
    for x in range(3):
        U=sp.csr_matrix((g*n[:,x]*ph,(a,b)),shape=(N,N)); K=K+sp.kron(U-U.conj().T,sig[x])
    return sp.csc_matrix(M),sp.csc_matrix(K)          # M hermitean, K antihermitean
def low(price,k=np.zeros(3),many=2,vec=False):
    M,K=build(price,k); X=sp.csc_matrix(M+K)          # K = i * hermitean: least singular values of M+K
    lu=splu(X); op=LinearOperator(X.shape,matvec=lambda v:lu.solve(lu.solve(v,trans='H')),dtype=complex)
    e,v=eigsh(op,many,which='LA',v0=np.ones(X.shape[0])+.1*np.sin(np.arange(X.shape[0])),tol=1e-9)
    s=np.sort(1/np.sqrt(e)); return (s,v[:,np.argmax(e)]) if vec else s
even=(give*room).sum()/room.sum()
print(kind,vox,seed,tie,"corners",N,"own-corner price, two lowest at the longest wave",low(give*(1+1e-12)+1e-9))
ps=np.linspace(even-1.2,even+1.2,61); val=[low(np.full(N,p))[0] for p in ps]
mins=[i for i in range(1,60) if val[i]<val[i-1] and val[i]<val[i+1]]
for i in mins:
    r=minimize_scalar(lambda p:low(np.full(N,p))[0],bounds=(ps[i-1],ps[i+1]),method='bounded',options=dict(xatol=1e-8))
    s,v=low(np.full(N,r.x),vec=True); q=(abs(v)**2).reshape(-1,2).sum(1)
    print("  one price %.5f (even wave's %.4f)  least level %.6f next %.6f  sits on %d corners"%(r.x,even,r.fun,s[1],1/(q**2).sum()),flush=True)
