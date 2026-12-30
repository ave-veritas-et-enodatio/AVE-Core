# (f) 1D: i psi_t = -i sz psi_z + m(z) sx psi ; cells +M+d, -M+d, each length 1. exact transfer matrix. c=1,a=1
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq
sx=np.array([[0,1],[1,0]],complex);sz=np.diag([1,-1]).astype(complex)
def T(E,m,L=1.): # psi' = i sz (E - m sx) psi
    return expm(1j*sz@(E*np.eye(2)-m*sx)*L)
def half(E,M,d): return (np.trace(T(E,-M+d)@T(E,M+d))/2).real
def level(M,d,k): # smallest E>0 with cos(2k)=half trace
    f=lambda E: half(E,M,d)-np.cos(2*k)
    Es=np.linspace(1e-9,1.2,4001);v=[f(e) for e in Es]
    for a,b,x,y in zip(Es[:-1],Es[1:],v[:-1],v[1:]):
        if x*y<0: return brentq(f,a,b,xtol=1e-14)
    return np.nan
print(" M    speed(k=.001,d=0)  rest rate/d (d=.001)  M/sinh M  1/cosh M | k=.01,d=.01 E vs F*sqrt(k2+d2)")
for M in(.1,.25,.5,1.,1.5,2.):
    # near trace=1: E small; use closed form for accuracy
    sp=np.nan
    k=1e-2;E1=level(M,0.,k)/k;d=1e-2;E2=level(M,d,1e-7)/d;E3=level(M,d,k)
    F=M/np.sinh(M)
    print("%4.2f  %.6f  %.6f  %.6f %.6f | %.6f"%(M,E1,E2,F,1/np.cosh(M),E3/(F*np.sqrt(k*k+d*d))))
# large offset / large level: M alike with d comparable
for M,d in((1,.1),(1,.3),(1,.5),(1,1.)):
    print("M",M,"d",d,"rest rate/d",level(M,d,1e-7)/d,"F",M/np.sinh(M))
