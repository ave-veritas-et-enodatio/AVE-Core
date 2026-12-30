# strings from body to body only: lowest level with an even and with an odd number of corners of the wrong sort, each half of 'all seams flipped'; share of wrong corners; how alike neighbors sit
from nj import *
which,mx,law=sys.argv[1],int(sys.argv[2]),sys.argv[3]; Tl=[float(z) for z in sys.argv[4].split(',')]
if which=='box': p=PJ(*ports(2,(0,0,1,1)),mx=mx); tp=-.75
else: N,Se,t,Ca=five(False); p=PJ(N,Se,t,carr=Ca,quarter=True,mx=mx); tp=.75
n=p.NC; allr=(1<<n)-1; print(which,"at most",mx,"ends",law,flush=True); V={}
for T in Tl:
    r=[]
    for odd in (0,1):
        p.sorts([h for h in range(1<<n) if (n-bin(h).count('1'))%2==odd]); best=None
        for fa in (1,-1):
            W,u=p.lowj(k=1,v0=V.get((odd,fa)),T=T,law=law,tp=tp,fa=fa,tol=1e-5,ncv=16); V[odd,fa]=u[:,0]; sh=p.share(u[:,0]); r.append((W[0],sh.sum(),fa))
        p.__dict__.pop('_fa',None)
    e=min(r[:2]); o=min(r[2:]); print("T %.2f | none over %.5f (halves %.4f apart), wrong corners in all %.3f | one over %+.5f (halves %.4f apart), wrong corners in all %.3f, a quick trade then counts %.3f on the mean"%(T,e[0],abs(r[0][0]-r[1][0]),e[1],o[0]-e[0],abs(r[2][0]-r[3][0]),o[1],-(1-2*o[1]/n)),flush=True)
