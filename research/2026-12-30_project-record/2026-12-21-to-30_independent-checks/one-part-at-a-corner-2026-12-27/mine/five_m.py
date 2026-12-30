"""Own code, after the seal. Five corners, spins carried straight, seams only lit or dark (no quarter by hand), positron's step with the other sign (eta -1, the one that keeps the positron light once
corners are right). Corner 0: the body; others right or plain. usage: five_m.py others(rightq|plain) most gears2 T k Jlist degrees seed"""
import time; from closed2 import *
if __name__=="__main__":
    oth,most,J2=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); T,k=map(float,sys.argv[4:6]); eta=-1; t0=time.time()
    q=Closed('five',oth,Rotor(0),most,eta=eta); tab=sorted((low((q.P+sum(a*x for a,x in zip(g,q.K))).tocsr(),1,tol=1e-6)[0],tuple(int(a) for a in g)) for g in patterns(q.S,q.N)); g=tab[0][1]
    print(oth,'all alike, best %.5f next %.5f'%(tab[0][0],[e for e,_ in tab if e>tab[0][0]+1e-4][0]),g,'%d s'%(time.time()-t0),flush=True)
    for chir in ((1,-1) if oth!='plain' else (1,)):
        m=Closed('five',oth,Rotor(1),most,g,chir,eta=eta); a=[m.low(x,0,0)[0][0] for x in (thirds,back,none)]; print('chir',chir,'thirds/back/none',np.round(a,5),flush=True)
        if oth!='plain' and abs(a[0]-tab[0][0])<1e-4: break
    if oth=='plain':        # the best signs once corner 0 is right
        tb=sorted((Closed('five',oth,Rotor(1),most,h,1,eta=eta).low(thirds,0,0,tol=1e-5)[0][0],h) for _,h in tab); print('one right among plain, own best signs %.5f'%tb[0][0],tb[0][1],'%d s'%(time.time()-t0),flush=True)
    n=Closed('five',oth,Rotor(J2),most,g,chir,eta=eta)
    for J in map(float,sys.argv[6].split(',')):
        rng=np.random.default_rng(int(sys.argv[8])); start=[turn(rng.normal(size=3),np.radians(float(sys.argv[7]))) for _ in range(4)]
        r=n.low(thirds,J,T)[0][0]+2*k; E,q_,v,z,gm=follow(n,start,J,T,k); O=np.array(q_)@np.array(q_).T
        print('J %.3f: ends at %.5f, right corner %.5f (%.4f from it), turns %s, overlaps %s, gears %s, %d rounds | %d s'%(J,E,r,E-r,np.round([np.degrees(2*np.arccos(np.clip(p[0],-1,1))) for p in q_]).astype(int),np.round(O[np.triu_indices(4,1)],2),np.round(n.gears(v),3),z,time.time()-t0),flush=True)
