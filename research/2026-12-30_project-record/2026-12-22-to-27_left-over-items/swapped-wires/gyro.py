"""A gyrator in every crossing, with the sign that holds the two states together put in by hand. Ordered foam. Walls trade the wires (or every step does) and the whirl turns.
All strengths: seams against walls, cuts against steps. Is any end light at rest, at any price?"""
import sys, inspect
P='/home/user/ave-core/research/2026-12-23_spherical-voxel-working-scripts/lopsided'; sys.path.insert(0,P); sys.argv=['x']
import numpy as np, lp_common as lp, lp_cover as co
jo=lp.jo
net=lp.Net("kelvin",2); pl=net.places; n=24; D=np.r_[np.ones(48),-np.ones(48)]
def table(pl,price,sign,trade,wall=1.,seam=1.,cut=1.):
    n,i,nil=pl.n,np.arange(pl.n),np.zeros((pl.n,3)); R,C,V,DD=[],[],[],[]
    def put(r,c,v,d): R.append(r),C.append(c),V.append(v),DD.append(d)
    phase,over,other=jo.phase,jo.over,jo.other; lean=[pl.z,other(pl.z)]
    for s in (0,1):
        put(s*n+i,s*n+i,np.full(n,price,complex),nil); put((2+s)*n+i,(2+s)*n+i,np.full(n,-price,complex),nil)
        for t,f,to,d,g_ in ((trade[0],pl.wf,pl.wt,pl.wd,wall),(trade[1],pl.sf,pl.st,np.zeros((len(pl.sf),3)),seam)):
            q,extra=(1-s,sign) if t else (s,1)
            w=-g_*phase(over(lean[q][to],lean[s][f])); put(q*n+to,s*n+f,w,d); put((2+q)*n+to,(2+s)*n+f,-extra*w.conj(),d)
        q,(a,b,g,h)=(s+sum(trade))%2,pl.cut.T
        ua,ug,ub,uh=lean[q][a],lean[(s+trade[0])%2][g],lean[(s+trade[1])%2][b],lean[s][h]
        one=phase(over(ua,ub))*phase(over(ub,other(ug)))*phase(over(uh,ug)); two=-phase(over(ua,ug))*phase(over(ug,other(ub)))*phase(over(uh,ub))
        v=cut*(one+two)/2; put(q*n+a,(2+s)*n+h,v,pl.cd); put((2+s)*n+h,q*n+a,v.conj(),-pl.cd)
    return jo.Table(*map(np.concatenate,(R,C,V,DD)),4*n)
if __name__=="__main__":
    chk=max(np.abs(table(pl,1.3,s,t).at((.2,.1,.4))-co.table(pl,1.3,s,t).at((.2,.1,.4))).max() for s in (1,-1) for t in ((1,0),(0,1))); print("same table as before for walls or seams alone, miss",chk)
    k=np.array([.3,-.2,.5]); a=np.abs(pl.wd).max(); G=2*np.pi/a
    pts={"rest":(0,0,0),"H":(1,0,0),"N":(.5,.5,0),"P":(.5,.5,.5)}
    for trade,name in (((1,0),"walls trade"),((1,1),"every step trades")):
        for sign in (1,-1):
            tot=0; light=[]; least=[]
            for seam in (.2,.35,.5,.7,1.,1.4,2.,3.,5.):
                for cut in (.3,.6,1.,1.6,2.5):
                    f=net.fold(table(pl,0.,sign,trade,1.,seam,cut)); 
                    for q,kp in pts.items():
                        k0=G*np.array(kp,float); H=f.at(k0); w=np.linalg.eigvals(-(D[:,None]*H)); r=np.sort(w[np.abs(w.imag)<1e-6].real); r=r[r>-1e-6]
                        u=np.unique(np.round(r,5))
                        if not len(u): least.append(min(np.abs(np.linalg.eigvalsh(H+p*np.diag(D))).min() for p in np.arange(0,16,.1)))
                        for p in u:
                            e=np.linalg.eigvalsh(H+p*np.diag(D)); m=int((np.abs(e)<2e-3).sum()); tot+=1; pw=[]; sp=[]
                            for d in ((1,0,0),(1,1,0),(.3,.5,-.8)):
                                d=np.array(d)/np.linalg.norm(d); v=[np.sort(np.abs(np.linalg.eigvalsh(f.at(k0+x*d)+p*np.diag(D))))[:max(m,1)].max() for x in (.01,.02)]; pw.append(np.log2(v[1]/v[0])); sp.append(v[1]/.02)
                            if max(pw)<1.3 and min(sp)>.02: light.append((seam,cut,q,round(float(p),3),m,round(min(sp),3),round(max(sp),3)))
            print(name,"| like signs" if sign>0 else "| extra minus","| balances at rest and three other points",tot,"| with energy straight in the wave number",len(light),light[:12],"| least weight where none",round(min(least),4) if least else None,flush=True)
