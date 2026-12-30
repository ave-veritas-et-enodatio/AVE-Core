"""With the other thread's own tables: what an electron and a positron of each sort cost at rest in the kind that is odd under light's trade."""
import sys, json, itertools, os
S="/home/user/ave-core/research/2026-12-23_spherical-voxel-working-scripts/pair-making"
sys.path.insert(0,S)
import numpy as np
import pm_common as pm, pm_rest as R
d=json.loads(open(S+"/out/pairs.json").read())
for name in ("seam, walls alike, may not","seam, walls by area, may not","seam, walls by area, draw 1000"):
    r=d[name]; net=R.Net("seam")
    a=np.array([complex(*x) for x in r["half-turned"]]); way,tr=np.array(r["way"]),int(round(r["when light's plus and minus trade places"]))
    size=(r["plain"]**2+(abs(a)**2).sum())**.5; n=way/np.linalg.norm(way)
    odd=np.array(r["odd voxel lies"]); odd=odd-(odd@n)*n; u=odd/np.linalg.norm(odd); swap=2*np.outer(u,u)-np.eye(3)
    after=np.array([r["plain"],*(swap@a)]); before=np.array([r["plain"],*-a])*tr; sign=int(np.sign(np.vdot(before,after).real))
    table=net.filling(r["plain"]/size,a/size,way,odd,sign)
    ops=R.rules(net,net.levels(table,1.,.5)); terms=R.allowed(ops); second=next(o for o in ops if o[0]=="all charges of the second line trade")[2]
    rng=np.random.default_rng(3)
    P=dict(zip("1xyz",(R.ONE,R.X,R.Y,R.Z)))
    for w,g in ((0,0),(0.3,0),(0,0.3),(0.3,0.2)):
        H=net.levels(table,.3,.5); h,cells=R.at_rest(net,H)
        more=0
        if "x11" in terms: more=more+w*np.kron(np.eye(cells),R.kron(P["x"],P["1"],P["1"]))
        if "1x1" in terms: more=more+g*np.kron(np.eye(cells),R.kron(P["1"],P["x"],P["1"]))
        both=R.sorts(h+more,cells,second)
        # price from above: least half distance and least cost of one electron or one positron, for each sort
        out=[]
        for m in both:
            best=(9,);cost=(9,)
            for p in np.arange(6,3,-.002):
                lv=np.linalg.eigvalsh(m[0]+p*m[1]); k=len(lv)//2
                half=(lv[k]-lv[k-1])/2
                if half<best[0]: best=(half,p,lv[k],-lv[k-1])
            out.append([round(float(x),4) for x in best])
        # with both sorts: the least level over all prices
        z=min((min(np.abs(np.linalg.eigvalsh(h+more+p*np.kron(np.eye(cells),R.PRICE)))),p) for p in np.arange(6,3,-.002))
        print(name,(tr,sign),"own pair",w if "x11" in terms else "-","tie",g if "1x1" in terms else "-","| each sort: least half distance, price, electron, positron",out,"| least level of all %.4f at %.3f"%z)
