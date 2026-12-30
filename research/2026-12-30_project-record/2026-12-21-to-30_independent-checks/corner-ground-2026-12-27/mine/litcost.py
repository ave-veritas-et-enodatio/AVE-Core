# another way in: while the crossings over the new corner's seams grow (g), a lit one of them costs something, h (1 - g), and nothing at the end. The two halves of 'all seams flipped' are then not kept on the way
from nj import *
mx=int(sys.argv[1]); N,Se,t,Ca=five(False); p=PJ(N,Se,t,carr=Ca,quarter=True,mx=mx); new=4
mine=[q for q,(i,j,_,_) in enumerate(p.seams) if new in (i,j)]
cnt=np.array([[sum(int(z)>>q&1 for q in mine) for z in p.lit[par]] if bin(par).count('1')%2==0 else [0]*(1<<p.nb) for par in range(1<<p.NC)])
B=4; par=np.array([sum((bin(int(o)>>(B*c)&15).count('1')&1)<<c for c in range(p.NC)) for o in p.occ]); L=cnt[par][:,:,None].astype(float)
for T0,h0 in ((.05,.3),(.01,.3),(.05,0.)):
    v=None
    for g in (0.,.1,.2,.3,.4,.5,.6,.7,.8,.9,.97,1.):
        A=p.opj(T0=T0,gs=[g if q in mine else 1. for q in range(p.NS)]); h=h0*(1-g)
        op=LinearOperator((p.dim,)*2,matvec=lambda z:A@z+h*(L*z.reshape(p.shape)).ravel(),dtype=complex)
        if v is None: r=np.random.default_rng(2); v=(r.normal(size=p.shape)+1j*r.normal(size=p.shape))*np.exp(-.7*p.nocc)[:,None,None]
        W,u=eigsh(op,k=3,which='SA',tol=1e-6,v0=v.ravel(),ncv=24); o=np.argsort(W); W=W[o]; v=u.sum(1); a=u[:,o[0]]; f=np.vdot(a,p.flipall(a)).real
        print("T0 %.2f cost of a lit new seam %.3f, strength %.2f: %.5f next +%.5f +%.5f, all-flipped in the lowest %+.3f, wrong at the new corner %.3f"%(T0,h,g,W[0],W[1]-W[0],W[2]-W[0],f,p.share(a)[new]),flush=True)
