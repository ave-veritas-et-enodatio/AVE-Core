import sys; from alike_box import *
NCw=int(sys.argv[1]); Ms=[int(k) for k in sys.argv[2].split(',')]; xs=[float(k) for k in sys.argv[3].split(',')]; which=sys.argv[4]; NC,seams=netbox(BOX[NCw]); t=.75
if which=="all": sg=(1,)*len(seams)
else: sg=min((free(NC,seams,s,3.,0),s) for s in itertools.product((1,-1),repeat=len(seams)))[1]
P={}
for M in Ms:
    for cap in (1,9):
        for Q in (0,1): b=Box(NC,seams,Q,M,cap); n,two,S=b.parts(t); P[M,cap,Q]=(n,two,sum(c*s for c,s in zip(sg,S)).tocsr())
for x in xs:
    print("corners",NC,which,"price",x,"exclude, all states: vacuum %.4f, one electron costs %.4f"%(free(NC,seams,sg,x,0),free(NC,seams,sg,x,1)-free(NC,seams,sg,x,0)))
    for M in Ms:
        o=[]
        for cap,U in ((1,0.),(9,0.),(9,.1),(9,1.),(9,3.)):
            r=[]
            for Q in (0,1):
                n,two,V=P[M,cap,Q]; w,v=eigsh(sp.diags(x*n+U*two)+V,k=1,which='SA',tol=1e-5); r.append((w[0],(abs(v[:,0])**2*n).sum()))
            o.append("%s %.4f, %.2f ends, +1 costs %.3f"%("exclude" if cap==1 else "alike at %g:"%U,r[0][0],r[0][1],r[1][0]-r[0][0]))
        print("  at most",M,"pairs: ","  | ".join(o),flush=True)
