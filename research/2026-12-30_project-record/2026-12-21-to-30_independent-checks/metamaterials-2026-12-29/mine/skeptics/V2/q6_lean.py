# Q6, smooth space. One wave in a running pattern: Z=1+z cos(Kx-Wt), pace p=1+a cos(Kx-Wt), b=W/(cK). Levels of one matrix, nothing stepped in time.
import numpy as np
def four(f,M,n=512):
    t=np.arange(n)*2*np.pi/n; c=np.fft.fft(f(t))/n; return lambda d:c[d%n].real
def mat(k,K,W,a,z,M=14,rows=False,ph=0.0):
    p=lambda t:1+a*np.cos(t); Z=lambda t:1+z*np.cos(t+ph)
    ie=four(lambda t:p(t)*Z(t),M); im=four(lambda t:p(t)/Z(t),M)   # 1/eps = pace*Z, 1/mu = pace/Z
    m=np.arange(-M,M+1); d=m[:,None]-m[None,:]
    IE=np.vectorize(ie)(d); IM=np.vectorize(im)(d); q=k+m*K
    if rows: q=2*np.sin(q/2)
    n=len(m); A=np.zeros((2*n,2*n)); A[:n,n:]=q[:,None]*IM; A[n:,:n]=q[:,None]*IE
    A-=np.diag(np.r_[m,m]*W); return A
if __name__=="__main__":
    K=1.0
    print("pace there minus pace back, against (z^2-a^2) b/(1-b^2); biggest growth found")
    for a,z,b in ((0,.05,.5),(.05,0,.5),(.05,.05,.5),(.03,.06,.8),(0,.05,.1),(0,.05,3.),(.05,0,3.)):
        k=1e-3; w=np.linalg.eigvals(mat(k,K,b*K,a,z)); r=w.real
        # the two long waves are the ones with w/k closest to +1 and -1
        f=r[np.argmin(abs(r/k-1))]/k; g=r[np.argmin(abs(r/k+1))]/k
        gr=max(np.abs(np.linalg.eigvals(mat(q,K,b*K,a,z)).imag).max() for q in np.linspace(0,4,1601))
        print(" a=%.2f z=%.2f b=%.1f  there-back %+.6e  formula %+.6e  growth %.2e"%(a,z,b,f+g,(z*z-a*a)*b/(1-b*b),gr))
    # sideways: closed second-order result, checked against the exact averages
    print("skew of the there-and-back pace, along minus sideways, two polarizations, over the lean")
    n=4096; t=np.arange(n)*2*np.pi/n
    for a,z,b in ((0,.01,.5),(.01,0,.5),(.01,.03,.5),(.01,.02,.9),(0,.01,.99),(.01,.0101,.9)):
        nn=1/(1+a*np.cos(t)); Z=1+z*np.cos(t); e=nn/Z; u=nn*Z; q=1-b*b*nn*nn
        P,Q,R=(e/q).mean(),(u/q).mean(),b*(nn*nn/q).mean()
        cp=1/(R+np.sqrt(P*Q))+b; cm=-(1/(R-np.sqrt(P*Q))+b); tb=2/(1/cp+1/cm)
        # tangential constants in the lab frame from D(1+Rb)+P b B = P E + R H , B(1+Rb)+Q b D = Q H + R E
        S=np.linalg.solve([[1+R*b,P*b],[Q*b,1+R*b]],[[P,R],[R,Q]]); et,xi,ut=S[0,0],S[0,1],S[1,1]
        ex=1/(1/e).mean(); ux=1/(1/u).mean()
        s1=1/np.sqrt((et-xi*xi/ut)*ux); s2=1/np.sqrt((ut-xi*xi/et)*ex)
        L=abs(cp-cm); print(" a=%.4f z=%.4f b=%.2f lean(there-back) %.3e  skews/lean %.3f %.3f, larger one*4b %.3f"%(a,z,b,L,abs(tb-s1)/L,abs(tb-s2)/L,4*b*max(abs(tb-s1),abs(tb-s2))/L))
