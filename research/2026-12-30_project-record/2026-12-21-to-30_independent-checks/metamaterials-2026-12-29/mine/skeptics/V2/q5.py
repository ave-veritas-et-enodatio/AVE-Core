# Q5: matched pace p=1+a cos(K.r-Wt) in three dimensions, F=D+iB obeys dF/dt=-i curl(pF). Levels of one matrix per wave.
import numpy as np
def curl(q): return 1j*np.array([[0,-q[2],q[1]],[q[2],0,-q[0]],[-q[1],q[0],0]])
def g(k,K,W,a,M=5):
    n=2*M+1; A=np.zeros((3*n,3*n),complex)
    for i in range(n):
        C=curl(k+(i-M)*K); A[3*i:3*i+3,3*i:3*i+3]=C-(i-M)*W*np.eye(3)
        for j in (i-1,i+1):
            if 0<=j<n: A[3*i:3*i+3,3*j:3*j+3]=a/2*C
    return np.linalg.eigvals(A).imag.max()
W=1.; a=.02
for x in (0.,.2,.5,.8,.95,1.05,1.3):
    K=np.array([x,0,0]); best=0
    if x<1:
        for k1 in np.linspace(max((1-x)/2,.02)+1e-9,.5,13):          # pairs k1+k2=W, turns adding to K
            k2=1-k1; c=(x*x+k1*k1-k2*k2)/(2*k1*x) if x else 0.
            if abs(c)>1: continue
            for d in np.linspace(-1.5e-3,1.5e-3,13):
                v=(k1+d)*np.array([c,np.sqrt(max(0,1-c*c)),0]); best=max(best,g(v,K,W,a))
    else:
        for r in np.linspace(.05,2,40):
            for th in np.linspace(0,np.pi,25): best=max(best,g(r*np.array([np.cos(th),np.sin(th),0]),K,W,a))
    print("cK/W=%.2f  largest growth %.3e   formula (aW/4)(cK/W)^2 %.3e"%(x,best,a*W/4*x*x if x<1 else 0))
