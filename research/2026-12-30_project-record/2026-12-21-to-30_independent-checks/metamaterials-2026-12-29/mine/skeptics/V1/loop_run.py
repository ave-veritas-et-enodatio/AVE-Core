import sys,time; exec(open('/home/user/audit61/sk/V1/loop.py').read())
def A2(n=60):
    g=(np.arange(n)+.5)/n*2*np.pi-np.pi; X=np.stack(np.meshgrid(g,g,g,indexing='ij'),-1); Q=np.sqrt((4*np.sin(X/2)**2).sum(-1)); return (1/(2*Q)).mean()
a2=A2(); print('mean square swing of light per link <A2>=%.4f, tadpole scale of each hop 1-%.5f'%(a2,e2*a2/2))
def wall(k0,m,N):   # the wall's own states (first end) at the meeting point
    e,U=np.linalg.eigh(slab(k0,m,N)); W=U[:,2*N-2:2*N+2]
    X=np.kron(np.diag(np.arange(N)),np.eye(4)); x,V=np.linalg.eigh(W.conj().T@X@W); return W@V[:,:2],W@V[:,2:]
def pace(k0,m,N,n):
    h=1e-3; ks=[]
    for i in range(3):
        for s in (1,-1): v=k0.copy(); v[i]+=s*h; ks.append(v)
    S=sigma(k0,m,N,n,ks); L,_=wall(k0,m,N); res=[]
    for i in range(3):
        dS=(S[2*i]-S[2*i+1])/(2*h); M0=L.conj().T@((slab(ks[2*i],m,N)-slab(ks[2*i+1],m,N))/(2*h))@L; D=L.conj().T@dS@L
        res.append(np.trace(M0.conj().T@D).real/np.trace(M0.conj().T@M0).real)
    return np.array(res)
for N,n in ((8,8),(8,12),(8,16),(12,12)):
    for m in (-1.5,-.5,-1.0):
        t=time.time(); r=pace(np.array([np.pi,0,0]),m,N,n); print('N=%d n=%d m=%.1f copy on x face: change of pace x %.5f y %.5f z %.5f (common part not meant), along minus across %.2e  [%.0fs]'%(N,n,m,*r,r[0]-r[1],time.time()-t),flush=True)
r=pace(np.zeros(3),-2.5,8,10); print('control, lone copy at the centre, m=-2.5:',r,flush=True)
