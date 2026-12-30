"""Coils and capacitors both tied to their neighbors: own share 22/24, side neighbors +1/24, those ahead and behind -1/24. Is the delay gone in every direction?"""
import numpy as np
def waves(k,a=22/24,side=1/24,along=-1/24,coils=True,caps=True):
    s=2*np.sin(k/2); K=np.array([[0,-s[2],s[1]],[s[2],0,-s[0]],[-s[1],s[0],0]]); c=np.cos(k)
    star=np.array([a+2*along*c[i]+2*side*(c.sum()-c[i]) for i in range(3)])
    Ci=np.diag(1/(star if caps else np.ones(3))); Li=np.diag(1/(star if coils else np.ones(3)))
    w=np.linalg.eigvals(Ci@K.T@Li@K).real; return np.sort(np.sqrt(np.maximum(w,0)))[1:]/np.linalg.norm(k)
for n in (20,10):
    for d in ((1,0,0),(1,1,0),(1,1,1),(1,2,3),(3,1,0)):
        u=np.array(d)/np.linalg.norm(d); k=2*np.pi/n*u
        print(n,d,'plain',np.round(1-waves(k,1,0,0),6),'both tied',np.round(1-waves(k),6),'only coils, best for 100 (+0.1 ahead, over 1.2)',np.round(1-waves(k,1/1.2,0,.1/1.2,True,False),6))
