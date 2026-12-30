# Same tie, by solving stage after stage at each imaginary beat (keeps relative digits at any depth). Whole zone or only near the faces.
exec(open('/home/user/audit61/sk/V1/loop.py').read())
from numpy.polynomial.legendre import leggauss
import sys,time
tgt=2.590e-19
hop=.5*G[4]+G[3]/2j; hd=hop.conj().T
# wall spinors: first end is killed by the matrix that would come from stage 0
def spin():
    H=slab(np.zeros(3),-2.5,14); e,U=np.linalg.eigh(H); W=U[:,26:30]; X=np.kron(np.diag(np.arange(14)),np.eye(4)); x,V=np.linalg.eigh(W.conj().T@X@W); W=W@V
    a=np.linalg.svd(W[:4,:2])[0][:,:2]; b=np.linalg.svd(W[-4:,2:])[0][:,:2]; return a,b
cL,cR=spin(); U0=cL.conj().T@G[4]@cR   # the shape of a plain weight term
def ties(m,Ns,box,ng=12,nv=16,center=(np.pi,0,0),mult=3,mwall=None):
    w=-( (mwall if mwall is not None else m)+3)        # share with sign
    x,wx=leggauss(ng); lo,hi=box; xs=(x+1)/2*(hi-lo)+lo; wx=wx*(hi-lo)/2
    P=np.array(np.meshgrid(xs,xs,xs,indexing='ij')).reshape(3,-1).T; W=np.array(np.meshgrid(wx,wx,wx,indexing='ij')).reshape(3,-1).T.prod(1)
    P=np.concatenate([P,P*[-1,1,1]]); W=np.concatenate([W,W])*4/(2*np.pi)**3
    P=P+np.array(center); y,wy=leggauss(nv); nu=(1+y)/(1-y); wn=wy*2/(1-y)**2
    out=np.zeros((len(Ns),),complex)
    for v_,wv in zip(nu,wn):
      for sgn in (1,-1):
        z=1j*v_*sgn; Q2=(4*np.sin(P/2)**2).sum(1); Dph=1/(v_**2+Q2)
        on=sum(np.sin(P[:,i])[:,None,None]*G[i] for i in range(3))+(m+np.cos(P).sum(1))[:,None,None]*G[4]
        Dg=z*np.eye(4)-on; Vs=[np.broadcast_to(np.eye(4)*1j,(len(P),4,4))]+[np.cos(P[:,i]/2)[:,None,None]*G[i]-np.sin(P[:,i]/2)[:,None,None]*G[4] for i in range(3)]
        for iN,N in enumerate(Ns):
            for V in Vs:
                rhs=lambda i:(V@cR)*w**(N-1-i)
                Dp=[None]*N; r_=[None]*N; Dp[N-1]=Dg; r_[N-1]=rhs(N-1)
                for i in range(N-2,-1,-1):
                    s=np.linalg.solve(Dp[i+1],np.concatenate([np.broadcast_to(-hd,Dg.shape),r_[i+1]],2))
                    Dp[i]=Dg-(-hop)@s[:,:,:4]; r_[i]=rhs(i)-(-hop)@s[:,:,4:]
                xi=np.linalg.solve(Dp[0],r_[0]); acc=(cL.conj().T@V@xi)
                for i in range(1,min(N,40)):
                    xi=np.linalg.solve(Dp[i],r_[i]-(-hd)@xi); acc=acc+w**i*(cL.conj().T@V@xi)
                t=np.einsum('pab,ba->p',acc,U0.conj().T)/2
                out[iN]+=e2*mult*wv/(2*np.pi)*(W*Dph*t).sum()*(1-w*w)   # wall states normalised: each sqrt(1-w^2)
    return out
if __name__=='__main__':
    t0=time.time(); 
    # test against the matrix program: whole zone at N=10 (light even in all directions)
    a=ties(-2.5,[8],(0,np.pi),ng=12,nv=16,center=(0,0,0),mult=1); 
    L=np.zeros((32,2),complex); R=L.copy()
    for i in range(8): L[4*i:4*i+4]=cL*(-.5)**i*.75**.5; R[4*(7-i):4*(8-i)]=cR*(-.5)**i*.75**.5
    S=sigma(np.zeros(3),-2.5,8,14,[np.zeros(3)])[0]; print('test N=8 whole zone: %.4e, by the matrix program %.4e'%(a[0].real,(np.trace(L.conj().T@S@R@U0.conj().T)/2).real),'%.0fs'%(time.time()-t0),flush=True)
    for m,mw in ((-2.5,-2.533),(-2.54,-2.533)):
        Ns=[30,45,60,66]; r1=ties(m,Ns,(0,1.4),ng=9,nv=14,mwall=mw); 
        print('light\'s own tie near the faces, M there %.2f:'%(m+1),['N=%d %.2e'%(N,x.real) for N,x in zip(Ns,r1)],'plain tie with share %.3f:'%(-(mw+3)*-1),['%.2e'%((1-(mw+3)**2)*(mw+3)**N) for N in Ns],'wanted 2.59e-19','%.0fs'%(time.time()-t0),flush=True)
        l=np.log(abs(r1.real)); s=(l[3]-l[2])/6; print('   light\'s tie reaches the electron\'s weight at N=%.1f, share per stage there %.3f'%(60+(np.log(tgt)-l[2])/s,np.exp(s)),flush=True)
