# T1, own sums 2c: the same with fine points near the corners of the zone, for rows whose time runs evenly ("even") and with time as a row ("row").
# Splits what light's force adds into the end waves' own shift and the straight jump (Sigma far off the diagonal), which has a rate of its own.
import numpy as np
from math import pi,log,factorial,sqrt
from itertools import combinations_with_replacement
e2=4*pi/137.036
def pts(n,dim):
    x,w=np.polynomial.legendre.leggauss(n); q=(x+1)*pi/2; w=w*pi/2/pi     # average over [0,pi]
    P=[];ww=[]
    for c in combinations_with_replacement(range(n),dim):
        m=factorial(dim)
        for t in set(c): m//=factorial(c.count(t))
        P.append(q[list(c)]); ww.append(m*np.prod(w[list(c)]))
    return np.array(P),np.array(ww)
def sig(W0,N,kind,n=16,nt=20):
    I=np.eye(N); up=np.eye(N,k=1); S=np.zeros((N,N))
    if kind=="row":
        P,w=pts(n,4); s2=(np.sin(P)**2).sum(1); W=W0+(1-np.cos(P)).sum(1); d=w/(4*np.sin(P/2)**2).sum(1); S2=(np.sin(P/2)**2).sum(1); C2=(np.cos(P/2)**2).sum(1); K=s2; T=0.5*4*d.sum()
    else:
        P3,w3=pts(n,3); x,wt=np.polynomial.legendre.leggauss(nt); th=(x+1)*pi/4; k4=np.tan(th); wk=2*wt*pi/4/np.cos(th)**2/(2*pi)
        i3=np.repeat(np.arange(len(w3)),nt); i4=np.tile(np.arange(nt),len(w3)); P=P3[i3]; w=w3[i3]*wk[i4]; kk=k4[i4]
        s2=(np.sin(P)**2).sum(1)+kk**2; W=W0+(1-np.cos(P)).sum(1); d=w/(kk**2+(4*np.sin(P/2)**2).sum(1)); S2=(np.sin(P/2)**2).sum(1); C2=(np.cos(P/2)**2).sum(1)+1; K=(np.sin(P)**2).sum(1); T=0.5*3*d.sum()
    for a in range(0,len(w),1000):
        sl=slice(a,a+1000); A=W[sl,None,None]*I-up; At=A.transpose(0,2,1); sI=s2[sl,None,None]*I
        Q1=np.linalg.inv(sI+A@At); Q2=np.linalg.inv(sI+At@A); f=lambda c,X: np.einsum('i,iab->ab',d[sl]*c[sl],X)
        S+=f(S2,At@Q1)-f(C2,A@Q2)+f(K/2,Q1+Q2)
    return e2*(T*I-S)
def ends(W0,N):
    r=W0**np.arange(N); v=r/np.linalg.norm(r); return v[::-1],v
if __name__=="__main__":
    for kind in ("even","row"):
        print("\n=== time",kind)
        for M in (0.5,1.5,0.438,1.562,0.369,1.631):
            W0=1-M; out=[]
            for N in (30,61):
                for n in ((12,16) if kind=="row" else (14,20)):
                    S=sig(W0,N,kind,n); u,v=ends(W0,N); m0=(1-W0*W0)*W0**N
                    band=np.abs(np.subtract.outer(np.arange(N),np.arange(N)))
                    near=np.where(band<=N//2,S,0); far=S-near
                    out.append("N=%d n=%d: near part %.4f a stage, straight jump/bare weight %+.3g"%(N,n,(u@near@v)/m0/N,(u@far@v)/m0))
            print(" M=%.3f share %.3f ridge %.3f middle shift %.4f | "%(M,abs(W0),1/(3-M),S[N//2,N//2])+" | ".join(out),flush=True)
