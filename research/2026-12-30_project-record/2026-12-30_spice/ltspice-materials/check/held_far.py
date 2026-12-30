"""material-held at a finite push, by sums, without a circuit. The bench is linear and can't show this.
Springs of material-held.txt, spacing 1: a near spring pulls 1 whatever its length (energy = length), a diagonal one pulls 1/length (energy = log of the length).
1. The pull between two layers against their gap.
2. A cube of N voxels, all its walls held: beads crowd towards the middle, u = -s grad (product of (1-x^2)^2). From which strain on does that have less energy than rest?
3. Can other springs mend it, if their pull changes smoothly? Any number of kinds of springs, each between two beads, one bead to a cell. For all waves of the third kind to cost nothing at second order,
   energy(small even stretch e) = B (tr e^2 - (tr e)^2); so that no finite push runs downhill, the third order must be C det e, the only cubic form that adds up to nought in a held body.
   Springs between two beads give fully symmetric tensors. Averaged over all directions: second order asks for c1111 = -T, c1122 = -T/3 (T = the pull). Third order asks for c1122 = -3 d and
   c1122 = -d at once (d = the third-order number), so c1122 = 0 and T = 0: no pull, no light. The search below, over four kinds of springs, finds the same: nothing with light.
   What it takes for granted: a pull that changes smoothly with the stretch, springs between two beads only, one bead to a cell (no beads that shift inside a cell), and a third wave with pace nought.
4. The counter-case. A solid whose energy goes as the sum of its three main stretches (a rubber law of Varga's) costs nothing for a push of any size, and less than nothing for no shape at all, if its walls are held.
   Checked on random shapes. Nobody has built it from springs here.
5. A half-way house, found by another Claude who checked this file, and run again here: an extra K |stretch|^2.5 joules on every spring, so an extra pull that grows as the 1.5 power of the
   stretch. It isn't smooth at rest, so point 3 doesn't cover it. Small waves keep their pace. Broad pushes of the held cube then fall back to rest. But two layers crowded along a face diagonal
   still run away, from a strain of about 0.3 on, whatever the size of the cube. And nature objects: without light's own noise the kink would pull light's two swings apart, far more than
   polarized gamma rays allow (beads as light as their noise lets them be). With the noise, which strains the springs far more than any field does, the kink is rounded off, and the third wave
   gets a pace again."""
import itertools, numpy as np
near=[(1,0,0),(0,1,0),(0,0,1)]; dia=[(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)]
gap=lambda x:(1+x)+2*np.log(1+(1+x)**2)                      # joules per bead between two layers: one near spring, four diagonal ones
pull=lambda x:1+4*(1+x)/(1+(1+x)**2)
def bump(N):
    g=np.arange(N+1)*2/N-1; f=(1-g**2)**2; d=-4*g*(1-g**2); X=np.stack(np.meshgrid(*[np.arange(N+1.)]*3,indexing='ij'),-1)
    U=-np.stack([d[:,None,None]*f[None,:,None]*f[None,None,:],f[:,None,None]*d[None,:,None]*f[None,None,:],f[:,None,None]*f[None,:,None]*d[None,None,:]],-1); return X,U   # nought on every wall
def energy(X,K=0.):
    n=len(X); E=0.
    for k,d in enumerate(near+dia):
        a=tuple(slice(max(0,-x),n-max(0,x)) for x in d); b=tuple(slice(max(0,x),n-max(0,-x)) for x in d); r=np.sqrt(((X[b]-X[a])**2).sum(-1)); E+=r.sum() if k<3 else np.log(r).sum()
        if K: E+=K*(abs(r-np.sqrt(sum(x*x for x in d)))**2.5).sum()
    return E
def strain(U): return max(abs(np.diff(U[...,k],axis=k)).max() for k in range(3))
def first(N,K=0.,top=.6):
    X,U=bump(N); U/=strain(U); E0=energy(X,K); best=None
    for sign in (1,-1):
        for s in np.geomspace(2/N**2,top,160):
            if energy(X+sign*s*U,K)<E0-1e-9: best=min(best or 9,s); break
    return best
def slope(X,K):                                                # the force on each bead, for letting a pushed cube go
    n=len(X); G=np.zeros_like(X)
    for k,d in enumerate(near+dia):
        a=tuple(slice(max(0,-x),n-max(0,x)) for x in d); b=tuple(slice(max(0,x),n-max(0,-x)) for x in d); v=X[b]-X[a]; r=np.sqrt((v**2).sum(-1)); s=r-np.sqrt(sum(x*x for x in d))
        g=(((1. if k<3 else 1/r)+2.5*K*np.sign(s)*abs(s)**1.5)/r)[...,None]*v; G[b]+=g; G[a]-=g
    return G
def relax(N,K,U):                                              # push the cube, let it go downhill, walls held: nought = back at rest, less = it has run away, more = it got stuck folded
    from scipy.optimize import minimize
    X=bump(N)[0]; I=np.zeros((N+1,)*3,bool); I[1:-1,1:-1,1:-1]=True; e0=energy(X,K)
    def f(q): Y=X.copy(); Y[I]=q.reshape(-1,3); return energy(Y,K)-e0,slope(Y,K)[I].ravel()
    return float(minimize(f,(X+U)[I].ravel(),jac=True,method='L-BFGS-B',options=dict(maxiter=1500,maxfun=3000)).fun)
def broad(N):                                                  # the bump both ways and four smooth random shapes, strain 1
    B=bump(N)[1]; o=[B/strain(B),-B/strain(B)]; t=np.pi*np.arange(N+1)/N; rng=np.random.default_rng(4)
    for _ in range(4):
        U=np.zeros_like(B)
        for m in itertools.product((1,2,3),repeat=3): U+=(np.sin(m[0]*t)[:,None,None]*np.sin(m[1]*t)[None,:,None]*np.sin(m[2]*t))[...,None]*rng.normal(size=3)/sum(m)
        o.append(U/strain(U))
    return o
def crowd(N,cut=5):                                            # one pair of layers pushed together along 1 0 1, fading out towards the walls; strain 1 = the largest change between two neighbors
    g=np.arange(N+1); q=(g[:,None,None]+g[None,None,:]-N)/2+0*g[None,:,None]; w=np.clip(np.minimum(g,N-g)/cut,0,1); U=(-np.clip(q,-1,1)*w[:,None,None]*w[None,:,None]*w)[...,None]*np.array([1,0,1.])
    return U/max(abs(np.diff(U,axis=k)).max() for k in range(3))
def search(names,kinds,third=True):
    A=[]; rng=np.random.default_rng(0)
    for _ in range(60):
        e=rng.normal(size=(3,3)); e=(e+e.T)/2; r2,r3=[],[]
        for k in names:
            v=np.zeros(5)
            for d in kinds[k]:
                n=np.array(d,float); n/=np.linalg.norm(n); a=n@e@n; q=(e@n)@(e@n); v+=[(q-a*a)/2,a*a/2,-a*(q-a*a)/2,a*(q-a*a)/2,a**3/6]        # pull, stiffness at 2nd order; pull, stiffness, bend at 3rd
            r2+=[v[0],v[1],0.]; r3+=list(v[2:])
        A+=[r2+[np.trace(e)**2-np.trace(e@e),0.]]+([r3+[0.,-np.linalg.det(e)]] if third else [])
    u,s,v=np.linalg.svd(np.array(A)); N=v[(s>1e-10*s[0]).sum():]                                                                    # all springs that meet both rules
    # light's pace squared along three directions is linear in the settings: is there any with all of them above nought?
    from scipy.optimize import linprog
    I=np.eye(3); rows=[]
    for k in ((1,0,0),(1,1,0),(1,1,1)):
        k=np.array(k)/np.linalg.norm(k); b=np.linalg.svd(k[None])[2][1:]
        for y in b:
            r=[]
            for m in names:
                p=st=0.
                for d in kinds[m]: v=np.array(d,float); n=v/np.linalg.norm(v); w=(n@k)**2; st+=w*(n@y)**2; p+=w*(1-(n@y)**2)
                r+=[p,st,0.]
            rows.append(r+[0.,0.])
    M=np.array(rows)@N.T; R=linprog(np.r_[np.zeros(len(N)),-1],A_ub=np.c_[-M,np.ones(len(M))],b_ub=np.zeros(len(M)),bounds=[(-1,1)]*len(N)+[(None,1)]); return len(N),-R.fun
if __name__=='__main__':
    print('1. pull between two layers at gap 0.8, 0.9, 1, 1.1, 1.2:',np.round([pull(x) for x in(-.2,-.1,0,.1,.2)],4),' it peaks at rest')
    print('2. N, first strain with less energy than rest, times N^2:',[(N,round(float(first(N)),4),round(float(first(N)*N*N),1)) for N in(9,15,21,31,45)])
    kinds=dict(near=near,face=dia,body=[(1,1,1),(1,1,-1),(1,-1,1),(-1,1,1)],two=[(2,0,0),(0,2,0),(0,0,2)],knight=[p for p in itertools.product((-2,-1,0,1,2),repeat=3) if sorted(map(abs,p))==[0,1,2] and next(x for x in p if x)>0])
    for names in (['near','face'],['near','face','body'],['near','face','two'],['near','face','body','two'],list(kinds)): n,b=search(names,kinds); a=search(names,kinds,False)[1]; print('3. springs',' '.join(names),': best light pace squared %.3f if no finite push may run away, %.3f if only small waves count'%(abs(b),a))
    rng=np.random.default_rng(1); worst=9
    for _ in range(300):                                                                                                             # 4: held cube, smooth random shapes, energy = sum of stretches
        n=12; g=(np.arange(n)+.5)/n*np.pi; F=np.zeros((n,n,n,3,3)); 
        for m in itertools.product((1,2,3),repeat=3):
            a=rng.normal(size=3)/sum(m)**2; S=[np.sin(x*g) for x in m]; C=[x*np.cos(x*g) for x in m]
            G=[C[0][:,None,None]*S[1][None,:,None]*S[2],S[0][:,None,None]*C[1][None,:,None]*S[2],S[0][:,None,None]*S[1][None,:,None]*C[2]]
            for i in range(3):
                for j in range(3): F[...,i,j]+=a[i]*G[j]
        F*=rng.uniform(.05,1.)/abs(F).max()*3; F+=np.eye(3); ok=np.linalg.det(F).min()>0; sv=np.linalg.svd(F,compute_uv=False).sum(-1).mean()-3
        if ok: worst=min(worst,sv)
    print('4. sum of stretches, least energy over rest among random shapes in a held cube: %.2e (never below nought)'%worst)
    for K in(.03,.1,.3): print('5. extra pull of strength',K,': N, first strain up to 0.8 with less energy than rest, broad push:',[(N,(lambda x:round(float(x),2) if x else 'none')(first(N,K,.8))) for N in(9,21,45)])
    for K in(0.,.1,.3): print('5. strength',K,': broad pushes of strain 0.3 left to themselves, energy over rest at the end:',[round(relax(15,K,q*.3),2) for q in broad(15)])
    for K in(.1,.3,1.): print('5. strength',K,': two layers crowded along a face diagonal, first strain that does not fall back:',[(N,next((x for x in(.2,.25,.3,.35,.4,.45,.5) if abs(relax(N,K,crowd(N)*x))>.01),'none')) for N in(14,26)])
    k,u,mu0=.3,1e6,4e-7*np.pi; twist=lambda B:np.sqrt(B*B/mu0*1e-93/(2*u)); dn=lambda B:.5*3.75*2*k*2**-1.25/2*np.sqrt(twist(B))       # two diagonal springs of four feel a twist e as a stretch e/sqrt2; light's stiffness is 2 near pulls; u = joules of one near pull times one voxel
    print('5. if every near spring stores a million joules (light\'s noise is 755,000 a cube), 2.5 T shifts light\'s pace by %.0e at the most. Labs see 2e-22 (arXiv 2005.12913).'%dn(2.5))
    print('   But in the galaxy\'s 0.5 nT the two swings of 250 keV light would slip by %.0f turns on the way from the Crab, 1.9 kpc, whose gamma rays arrive polarized (arXiv 0809.0220).'%(dn(5e-10)*1.9*3.086e19/4.96e-12))
    noise=np.sqrt(.5*754847/u); add=3.75*k*.822*np.sqrt(noise); print('   Light\'s own noise strains the springs by some %.1f, %.0e times more than 2.5 T does. Rounded off by it, the kink is a plain stiffness of %.1f near pulls, and the third wave runs at %.1f of light\'s pace (rough sum).'%(noise,noise/twist(2.5),add,np.sqrt(3*add/(2+add))))
