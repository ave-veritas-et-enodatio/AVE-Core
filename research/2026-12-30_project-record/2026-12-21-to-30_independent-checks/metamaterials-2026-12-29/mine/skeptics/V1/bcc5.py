# Does the hop that breaks time reversal (g) let light's force put a next-order skew (ky kz with spin x) on the copy at the CENTRE? Light's push-pull part only: an order of magnitude.
exec(open('/home/user/audit61/sk/V1/bcc3.py').read().split('Z=zeros(a,b);')[0])
e2=4*np.pi/137.036; N=6; m=3.7
def Hs(K,m,g):
    X=K/2; s,c=np.sin(X),np.cos(X); n=len(K)
    vv=np.stack([s[:,i]*(a*c[:,(i+1)%3]*c[:,(i+2)%3]+2*b*c[:,i]) for i in range(3)],1); M=m+A*np.prod(c,1)+B*np.cos(K).sum(1)/3+g*np.sin(K@T.T).sum(1)/4
    H=np.zeros((n,4*N,4*N),complex); on=sum(vv[:,i,None,None]*G[i] for i in range(3))+M[:,None,None]*G[4]; hop=.5*G[4]+G[3]/2j
    for i in range(N):
        H[:,4*i:4*i+4,4*i:4*i+4]=on
        if i+1<N: H[:,4*i:4*i+4,4*i+4:4*i+8]=hop; H[:,4*i+4:4*i+8,4*i:4*i+4]=hop.conj().T
    return H
def run(g,n):
    x=(np.arange(n)+.5)/n*4*np.pi-2*np.pi; K=np.array(list(it.product(x,x,x))); h=.02
    e,U=np.linalg.eigh(Hs(np.zeros((1,3)),m,g)); W=U[0][:,2*N-2:2*N+2]; xx,V=np.linalg.eigh(W.conj().T@np.kron(np.diag(np.arange(N)),np.eye(4))@W); L=(W@V)[:,:2]
    S={}
    ks={(p,q):h*np.array([0,p,q]) for p in (1,-1) for q in (1,-1)}; ks['x+']=h*np.array([1.,0,0]); ks['x-']=-ks['x+']; S={q:np.zeros((2,2),complex) for q in ks}
    for Kc in np.array_split(K,max(1,len(K)//2000)):
        e,U=np.linalg.eigh(Hs(Kc,m,g)); LU=np.einsum('ai,pab->pib',L.conj(),U)
        for q,k in ks.items():
            Q=np.sqrt(8-8*np.prod(np.cos((Kc-k)/2),1)); f=np.sign(e)/(2*Q[:,None]*(abs(e)+Q[:,None])); S[q]+=e2*np.einsum('pib,pb,pjb->ij',LU,f,LU.conj())/len(K)*1.0
    vx=L.conj().T@((Hs(h*np.eye(3)[:1],m,g)-Hs(-h*np.eye(3)[:1],m,g))[0]/(2*h))@L
    d2=(S[(1,1)]-S[(1,-1)]-S[(-1,1)]+S[(-1,-1)])/(4*h*h); return np.trace(d2@vx.conj().T).real/np.trace(vx@vx.conj().T).real
for n in (12,16,20): print('n=%d'%n,'skew per turn at the centre: g=0 %.2e, g=0.1 %.2e, g=-0.1 %.2e'%(run(0.,n),run(.1,n),run(-.1,n)),flush=True)
