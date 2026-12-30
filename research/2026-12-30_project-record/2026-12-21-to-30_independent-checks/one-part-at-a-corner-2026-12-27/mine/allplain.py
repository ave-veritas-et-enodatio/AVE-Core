"""whole nets, no cut in the number of ends: all corners right (free ends) against all corners plain (+ - -), best ring signs"""
import time; from closed2 import *
t0=time.time()
for kind,most in (('box',99),('five',6),('five',99)):
    for oth in ('right','plain')+(('plainq','rightq') if kind=='five' else ()):
        for eta in (1,-1):
            n=Closed(kind,oth,Rotor(0),most,eta=eta); o=[]; pat=list(patterns(n.S,n.N))
            if most==99 and kind=='five':      # screen with a small cut first
                q=Closed(kind,oth,Rotor(0),4,eta=eta); sc=sorted((low((q.P+sum(a*k for a,k in zip(g,q.K))).tocsr(),1,tol=1e-5)[0],tuple(g)) for g in pat); seen=[]; pat=[]
                for e_,g in sc:
                    if not any(abs(e_-z)<1e-4 for z in seen): seen.append(e_); pat.append(g)
                pat=pat[:3]
            for g in pat: o.append(low((n.P+sum(a*k for a,k in zip(g,n.K))).tocsr(),1,tol=1e-6)[0])
            print(kind,'most',most,oth,'eta',eta,'best %.5f, a corner %.5f'%(min(o),min(o)/n.N),'%d s'%(time.time()-t0),flush=True)
