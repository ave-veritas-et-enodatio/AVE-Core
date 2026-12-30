import sys; from alike_box import *
NCw=int(sys.argv[1]); Ms=[int(k) for k in sys.argv[2].split(',')]; NC,seams=netbox(BOX[NCw]); t=.75
import itertools
# ring signs: lowest for ends that exclude, and all +
best={}
for x in (3.,6.):
    L=[(free(NC,seams,sg,x,0),sg) for sg in (itertools.product((1,-1),repeat=len(seams)) if NC==4 else [np.random.default_rng(k).choice((1,-1),len(seams)) for k in range(400)]+[np.ones(len(seams))])]; best[x]=min(L,key=lambda z:z[0])[1]
for x in (6.,3.):
    for name,sg in (("best",best[x]),("all +",(1,)*len(seams))):
        print("corners",NC,"price",x,name,"ends that exclude: vacuum %.4f, one more %.4f, two more %.4f"%tuple(free(NC,seams,sg,x,Q) for Q in (0,1,2)),flush=True)
        for M in Ms:
            r={}
            for cap in (1,9):
                for Q in (0,1,2):
                    b=Box(NC,seams,Q,M if Q==0 else M-(Q>1),cap); n,two,S=b.parts(t); V=sum(c*s for c,s in zip(sg,S)).tocsr()
                    for U in ((0.,) if cap==1 else (0.,.1,1.)):
                        w,v=eigsh(sp.diags(x*n+U*two)+V,k=1,which='SA',tol=1e-6); r[cap,U,Q]=(w[0],(abs(v[:,0])**2*n).sum())
            print("   at most",M,"pairs:"," | ".join("%s: %.4f (%.2f ends) +1 %.4f +2 %.4f"%(nm,r[k+(0,)][0],r[k+(0,)][1],r[k+(1,)][0],r[k+(2,)][0]) for nm,k in (("exclude",(1,0.)),("alike free",(9,0.)),("alike cost .1",(9,.1)),("alike cost 1",(9,1.)))),flush=True)
