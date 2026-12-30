# how alike are the flickers before and after the signs of two seams at one corner are turned (one kind): decides how easily ties turn ring signs when many kinds flicker
import dia_own_lib as D, numpy as np
N,seams=D.net(3)
at0=[k for k,(i,j,a) in enumerate(seams) if i==0]
for x in (3.,6.):
    for eta in (-1,1):
        for name,s in (('uniform',np.ones(len(seams))),('random',np.random.default_rng(3).choice([-1,1],len(seams)).astype(float))):
            U=D.occ(N,seams,s,x,.75,eta); q=s.copy(); q[at0[0]]*=-1; q[at0[1]]*=-1; V=D.occ(N,seams,q,x,.75,eta)
            r=s.copy(); r[at0[0]]*=-1; W=D.occ(N,seams,r,x,.75,eta)
            z2=abs(np.linalg.det(V.conj().T@U)); z1=abs(np.linalg.det(W.conj().T@U))
            print("%d corners x %.0f eta %+d %s: overlap, one seam turned %.3f, two seams at one corner %.3f, the latter for 24 kinds %.1e"%(N,x,eta,name,z1,z2,z2**24),flush=True)
