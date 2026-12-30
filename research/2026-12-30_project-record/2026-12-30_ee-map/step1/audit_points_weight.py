"""The audit's points on "Weight, in circuit terms" (16:33Z, 2026-12-30), worked out again before they go onto the page. Units: rest beat = light's pace = Z0 = 1, 386 fm = 1.
Energy: slabs in = through + back, printed."""
import numpy as np
from math import *
ok=[0,0]
def check(n,g,w,t):
    good=abs(g-w)<=t; ok[0]+=good; ok[1]+=1; print(('  ok   ' if good else '  MISS ')+n+': %.6g (wanted %.6g)'%(g,w))
def run(part,E,d,n=4000):                                            # wave from the left on a matched line meets d of the part; returns share back, share on, joules inside over an empty stretch
    x=np.linspace(0,d,n+1); h=d/n
    A={'offsets':np.array([[0,-1j*(E+1)],[-1j*(E-1),0]]),'transformer':np.array([[1,-1j*E],[-1j*E,-1]],complex),'coil':np.array([[0,-1j*E],[-1j*(E-1/E) if E else 0,0]],complex)}[part]
    lam,V=np.linalg.eig(A*h+0j); 
    I2=np.eye(2); M=A*h; S=I2+M+M@M/2+M@M@M/6+M@M@M@M/24                # step forward
    Si=np.linalg.inv(S); v=np.array([1.,1.],complex); u=[v]
    for _ in range(n): v=Si@v; u.append(v)
    u=np.array(u[::-1]); f=(u[0,0]+u[0,1])/2; b=(u[0,0]-u[0,1])/2; e=(abs(u)**2).sum(1)/2; return abs(b/f)**2,1/abs(f)**2,np.trapezoid(e,x)/d/abs(f)**2
print('1. ECHO OF 386 fm between matched lines')
for E,w in ((1.,.5),(1e-6,tanh(1)**2),(2.,None)):
    r=[run(p,E,1.) for p in ('offsets','transformer')]; print('  beat %.1f: offsets send back %.4f, transformers %.4f'%(E,r[0][0],r[1][0])); check('   same share for both forms',r[0][0],r[1][0],1e-6); check('   books',r[0][0]+r[0][1],1,1e-6)
    if w: check('   share',r[0][0],w,1e-4)
print('  joules inside at the rest beat, over an equal empty stretch: %.3f (offsets), %.3f (transformers)'%(run('offsets',1.,1.)[2],run('transformer',1.,1.)[2]))
print('2. THIN SLICE: amplitude back over slice length'); d=1e-3
for E in (.5,1.,2.): print('  beat %.1f: offsets %.3f, transformer %.3f, coil to ground %.3f'%(E,*[sqrt(run(p,E,d,20)[0])/d for p in ('offsets','transformer','coil')]))
print('3. THE GYRATORS DO NOT MAKE IT ONE-WAY: slab run from both ends'); 
a=run('offsets',1.7,.8)[1]; A=np.array([[0,-1j*2.7],[-1j*.7,0]]); lam,V=np.linalg.eig(A*.8); T=V@np.diag(np.exp(lam))@np.linalg.inv(V); den=lambda T:(T[0,0]+T[0,1]+T[1,0]+T[1,1])/2
Ti=np.linalg.inv(T); J=np.diag([1,-1]); check('   share through, from the left and from the right',abs(1/den(Ti))**2,abs(1/den(J@T@J))**2,1e-9)
print('4. HYDROGEN WITHOUT SPIN, in units of alpha^4 m = %.1f GHz'%(510998.95/4.135667696e-15/1e9*(1/137.035999177)**4/(1+1/1836.1527)))
U=510998.95/4.135667696e-15/1e9*(1/137.035999177)**4/(1+1/1836.1527)
tie=U/32; coil=U/12; shift=U/8                                       # first order in alpha^2: Dirac 2p3/2-2p1/2 = 1/32 ; coil by the textbook rule 1/12 ; extra part when every part feels the voltage raises 2s by 1/8
print('  tie with spin %.2f ; coil, textbook rule %.2f ; coil, every part feels the voltage %.2f (2p below 2s) ; two arms without spin, mean of the six 2p states %.2f'%(tie,coil,coil-shift,(4*tie)/6))
print('5. TWO CORES PREMAGNETIZED AGAINST EACH OTHER'); f=lambda i,P:(P+i)**2-(P-i)**2; g=(log(f(1.0001,5.))-log(f(.9999,5.)))/(log(1.0001)-log(.9999)); check('   percent of weight for a percent of bias',g,1,1e-6)
print('6. ROW OF STAGES, 5 dB links'); q=10**(5/20); need=20*log10(174103.6/.51099895); print('  %.1f dB under the bias = one link on the bias and %.1f links of 5 dB ; lightest partner %.2f of a stage\'s weight'%(need,need/5,1-1/q))
from scipy.optimize import minimize_scalar
def gap(k,v,W):                                                      # both halves of stage i feel the same push v_i ; k is the wave's own push, which takes up any difference between the row's two ends
    n=len(v); H=np.block([[k*np.eye(n)+np.diag(v),W],[W.T,-k*np.eye(n)+np.diag(v)]]); w=np.linalg.eigvalsh(H); return w[n]-w[n-1]
n=21; W0=np.eye(n+1)/q+np.diag(np.ones(n),1); base=gap(0.,np.zeros(n+1),W0)/2; check('   even row: weight over a stage in dB',20*log10(base),-20*(n+1)*log10(q)+20*log10(1-q**-2),.01)
U,sv,Vh=np.linalg.svd(W0); R,L=abs(U[:,-1])**2,abs(Vh[-1])**2
for eps in (.03,.1,.2):
    out=[]
    for sd in range(300):
        v=eps*np.random.default_rng(sd).uniform(-1,1,n+1); k0=(L@v-R@v)/2; h=max(abs(k0)*.2,5*eps*eps)
        ks=np.linspace(k0-h,k0+h,41); g=[gap(k,v,W0) for k in ks]; i=int(np.argmin(g)); lo,hi=ks[max(i-1,0)],ks[min(i+1,40)]
        for _ in range(9): ks=np.linspace(lo,hi,21); g=[gap(k,v,W0) for k in ks]; i=int(np.argmin(g)); lo,hi=ks[max(i-1,0)],ks[min(i+1,20)]
        out.append(min(g)/2/base)
    out=np.array(out); print('  push uneven by up to %.0f %% of a stage\'s weight: the weight itself comes out %.3f to %.3f of the even case (middle 90 %% of 300 rows), the rest is an extra push'%(100*eps,*np.quantile(out,[.05,.95])))
print('7. ONE PERCENT MORE BIAS costs %.2f keV an electron'%(.01*510.99895))
print('\n%d of %d checks pass'%tuple(ok))
