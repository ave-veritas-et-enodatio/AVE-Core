# T1, own sums 1: levels of a stack, how it hangs on its settings, ties from end to end, the weak label
import numpy as np
from math import log,log10,sqrt
E0=1.0545718e-34*2.99792458e8/1e-31/1.602176634e-19
me,mmu,mtau,mt=0.51099895e6,105.658e6,1776.9e6,172.6e9
print("part %.4g eV, electron/part %.3e, ln %.2f"%(E0,me/E0,log(E0/me)))
# at p=0 the stack is one real N x N matrix D between the two hands: D = W on the diagonal, -1 one step down. Levels = singular values
def D(N,W): return W*np.eye(N)-np.eye(N,k=-1)
sv=lambda A: np.linalg.svd(A,compute_uv=False)
print("\nA. smallest level against (1-w^2) w^N")
for W in (0.5,-0.5,0.631,0.2):
    print("  dial M=%.3f:"%(1-W),["N=%d %.6e / %.6e"%(N,sv(D(N,W))[-1],(1-W*W)*abs(W)**N) for N in (6,12,20)])
def stages(m,w): return log((1-w*w)*E0/m)/log(1/w)
print("\nB. stages and how the weight hangs on things")
for dB in (6.0206,5,4):
    w=10**(-dB/20); N=stages(me,w)
    print("  w=%.4f N e/mu/tau/top %.1f %.1f %.1f %.1f | dlnm/dlnw %.1f, dlnm/dln(dB) %.1f, dlnm/dlnN %.1f | dial M=1-w: %.1f, M=1+w: %.1f, dial from the bottom of the band (3-w | 3+w): %.0f %.0f | share for a quarter: %.2e, dB off by 0.003: %.3f"%(
      w,N,stages(mmu,w),stages(mtau,w),stages(mt,w),N-2*w*w/(1-w*w),-(N-2*w*w/(1-w*w))*log(1/w),-N*log(1/w),
      N*(1-w)/w,N*(1+w)/w,N*(3-w)/w,N*(3+w)/w,log(1.25)/N,(N*log(1/w))*0.003))
print("  proton: ln(E0/938 MeV)=%.1f = dln m/dln(strength) at one loop"%log(E0/938.272e6))
print("  end tie that alone gives the whole weight at w=.5: %.2e, a quarter of it %.2e"%(me/E0/0.75,me/E0/3))
print("\nC. links that jump: every stage tied to all below with strength g f^(d-1), beside the nearest one. weight at N, W=0.5")
def longl(N,W,g,f):
    A=D(N,W)
    for d in range(2,N): A-=g*f**(d-1)*np.eye(N,k=-d)
    return A
def longu(N,W,g,f):
    A=D(N,W)
    for d in range(1,N): A+=g*f**(d)*np.eye(N,k=d)
    return A
for f in (0.2,0.4,0.6,0.8):
    print("  f=%.1f g=0.05 down:"%f,["%.2e"%sv(longl(N,.5,.05,f))[-1] for N in (8,12,16,20,24)]," up (straight tie end to end):",["%.2e"%sv(longu(N,.5,.05,f))[-1] for N in (8,12,16,20,24)], "0.5^N:",["%.2e"%(.75*.5**N) for N in (8,24)])
print("  tail that keeps f a stage: f^61 = 3.5e-19 at f=%.3f"%(3.46e-19**(1/61)))
print("\nD. uneven stages: every stage its own share, spread 10 and 20 percent, N=20: level over (geometric mean)")
rng=np.random.default_rng(1)
for sp in (.1,.2,.5):
    r=[]
    for t in range(200):
        W=0.5*(1+sp*rng.standard_normal(20)); A=np.diag(W)-np.eye(20,k=-1); r.append(log(sv(A)[-1]/(0.75*np.prod(np.abs(W)))))
    print("  spread %.1f: ln ratio mean %.3f sd %.3f (over all of %.1f)"%(sp,np.mean(r),np.std(r),20*log(2)))
print("\nE. weak label only on the first n0 stages; the hop across the seam carries the Higgs, h = y*174 GeV/part")
v=174.1e9/E0; print("  174 GeV/part = %.2e"%v)
from mpmath import mp, matrix, svd_r, mpf
mp.dps=60
def seam(N,n0,W,h):
    A=matrix(N,N)
    for i in range(N):
        A[i,i]=mpf(W)
        if i: A[i,i-1]=-mpf(1) if i!=n0 else -mpf(h)
    S=svd_r(A,compute_uv=False); return sorted([S[i] for i in range(N)])[:3]
for N,n0,h in ((20,10,1),(20,10,1e-2),(20,10,1e-5),(20,10,0),(40,20,v),(18,9,v),(61,30,v),(104,52,v),(104,20,v),(104,5,v)):
    s=seam(N,n0,.5,h); print("  N=%d seam after %d h=%.1e: lowest three x part = %s eV ; no seam %.2e eV"%(N,n0,h,["%.3e"%(float(x)*E0) for x in s],0.75*.5**N*E0))
print("\nF. two stacks (one with the label throughout, one without), Higgs ties them stage to stage or at one end")
for nm,m in (("electron",me),("muon",mmu),("tau",mtau),("top",mt)):
    y=m/174.1e9; print("  %-8s grip %.2e: stages at w=.5 with (1-w^2): %.2f, without: %.2f ; at 5 dB %.1f, 4 dB %.1f"%(nm,y,log(.75/y)/log(2),log(1/y)/log(2),log((1-10**-.5)/y)/(5/20*log(10)),log((1-10**-.4)/y)/(4/20*log(10))))
for nm,m,N in (("electron",me,18),("muon",mmu,10),("tau",mtau,6)):
    y=m/174.1e9
    from scipy.optimize import brentq
    print("   share needed at N=%d: %.4f"%(N,brentq(lambda w:(1-w*w)*w**N-y,.2,.75)))
print("  digits: electron/part 10^%.1f = grip 10^%.1f x Higgs/part 10^%.1f ; Higgs' own weight squared: 1 in 10^%.1f"%(log10(me/E0),log10(me/174.1e9),log10(v),2*log10(E0/125.2e9)))
