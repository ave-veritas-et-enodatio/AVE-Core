import time; from rotor import *
def follow(n,q,J,T,k,rounds=400,cap=.12,say=0,tl=1e9,stop=2e-3):
    """downhill: every round the ports move along the pull, the largest by cap (radians), less when the level doesn't fall"""
    t0=time.time(); q=[np.array(p,float) for p in q]; w,V=n.low(q,J,T); v=V[:,0]; pc=lambda q:k*sum(1-p[0] for p in q); E=w[0]+pc(q); z=0
    while z<rounds and cap>stop and time.time()-t0<tl:
        g=n.grad(q,v)
        for p in range(len(q)): g[p]+=k*q[p][1:]/2
        gm=np.linalg.norm(g,axis=1).max()
        if say and z%say==0: print('    round',z,'E %.5f'%E,'pull %.6f'%gm,'turns',np.round([np.degrees(2*np.arccos(np.clip(p[0],-1,1))) for p in q]),'gears',np.round(n.gears(v),3),'cap %.3f'%cap,flush=True)
        if gm<1e-6: break
        while cap>stop:
            Q=[]
            for p in range(len(q)):
                s=-g[p]*cap/gm; a=np.linalg.norm(s); Q.append(qmul(turn(s,a),q[p]) if a>1e-14 else q[p])
            w,V=n.low(Q,J,T,v0=v); En=w[0]+pc(Q)
            if En<E-1e-9: q,v,E=Q,V[:,0],En; cap=min(cap*1.15,.15); break
            cap*=.5
        z+=1
    return E,q,v,z,gm
def overlaps(q): Q=np.array(q); O=Q@Q.T; return O[np.triu_indices(len(q),1)]
if __name__=="__main__":
    most,J2,eta=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); T,k=float(sys.argv[4]),float(sys.argv[5]); rot=Rotor(J2); n=star(rot,most,eta); rng=np.random.default_rng(int(sys.argv[7]) if len(sys.argv)>7 else 0)
    t0=time.time(); thirds=[turn(m,2*np.pi/3) for m in tetra]; none=[turn((0,0,1),0)]*4; print('states',n.D*n.R,'most',most,'gears up to',J2/2,'eta',eta,'T',T,'k',k,flush=True)
    for J in map(float,sys.argv[6].split(',')):
        a=n.low(none,J,T)[0][0]; b,V=n.low(thirds,J,T); start=[turn(rng.normal(size=3),np.radians(10*rng.random())) for _ in range(4)]
        E,q,v,z,gm=follow(n,start,J,T,k,say=0,tl=float(sys.argv[8]) if len(sys.argv)>8 else 1e9)
        print('J %.3f no turn %.5f thirds %.5f (gears %s) | from nearly none: %.5f, %d rounds, pull %.4f, turns %s, largest overlap %.3f, gears %s | %d s'%(J,a,b[0]+4*k/2,np.round(n.gears(V[:,0]),2),E,z,gm,np.round([np.degrees(2*np.arccos(np.clip(p[0],-1,1))) for p in q]).astype(int),abs(overlaps(q)).max(),np.round(n.gears(v),2),time.time()-t0),flush=True)
