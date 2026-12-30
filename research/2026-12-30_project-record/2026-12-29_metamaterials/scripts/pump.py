# A line whose ohms or pace swing in time, exact two-by-two products. No stepping of a medium, one wave at a time.
# x' = w y + g x, y' = -w x - g y with w = c k / n(t), g = (dZ/dt)/(2Z). Steps in Z: x jumps by sqrt(Z2/Z1), y by the inverse.
import numpy as np
from math import pi, sqrt, log
def turn(phi): return np.array([[np.cos(phi),np.sin(phi)],[-np.sin(phi),np.cos(phi)]])
def jump(r): return np.array([[sqrt(r),0],[0,1/sqrt(r)]])
def growth(M): return max(abs(np.linalg.eigvals(M)))
# square swing: half a pump beat with (Z1, n1), half with (Z2, n2). ck = 1.
def cycle(T,Z1,n1,Z2,n2):
    return jump(Z1/Z2)@turn(T/2/n2)@jump(Z2/Z1)@turn(T/2/n1)
print("largest growth per pump beat, searched over 20000 pump beats T:")
Ts=np.linspace(0.05,12.6,20001)
for name,(Z1,n1,Z2,n2) in {"ohms swing 10 percent, pace fixed":(1.05,1,0.95,1),
                      "pace swings 10 percent, ohms fixed (matched)":(1,1.05,1,0.95),
                      "pace swings 50 percent, ohms fixed (matched)":(1,1.25,1,0.75),
                      "only the capacitor swings 10 percent":(1/sqrt(1.05),sqrt(1.05),1/sqrt(0.95),sqrt(0.95))}.items():
    g=[growth(cycle(T,Z1,n1,Z2,n2)) for T in Ts]
    i=int(np.argmax(g)); print("  %-48s max growth %.9f per beat, at wave beats per pump beat %.3f"%(name,g[i],Ts[i]/(2*pi)))
# smooth swing Z = Z0 (1+d cos W t): rate from the formula W d/4 against a product of 4000 thin slices for one pump beat
def smooth(d,W,n=4000):
    M=np.eye(2); T=2*pi/W; dt=T/n
    Z=lambda t:1+d*np.cos(W*t)
    for i in range(n):
        t=i*dt; M=jump(Z(t+dt)/Z(t))@turn(dt)@M
    return log(growth(M))/T
for d in (0.02,0.1):
    best=max(smooth(d,W) for W in np.linspace(1.98,2.02,9))
    print("smooth swing d=%.2f: rate %.6f, formula W d/4 = %.6f"%(d,best,2*d/4))
# One wave carried through the pump's resonance by a slow stretch: quanta made against n = exp(pi w d^2/(4H)) - 1
def sweep(d,H,n=200000,span=60):
    # wave beat w(t) = 1 - H t around the resonance of a pump at W = 2, one product of thin slices
    r=sqrt(H); tmax=span/r; dt=2*tmax/n; a,b=1+0j,0j
    from cmath import exp as ce
    k=d/2 # = W d/4 with W=2
    # exact two-level step for constant detuning D over dt: a' = -iD a + k b, b' = iD b + k a
    for i in range(n):
        D=-H*(-tmax+(i+0.5)*dt); q=np.sqrt(complex(k*k-D*D)); ch,sh=np.cosh(q*dt),(np.sinh(q*dt)/q if abs(q)>1e-300 else dt)
        a,b=(ch-1j*D*sh)*a+k*sh*b, k*sh*a+(ch+1j*D*sh)*b
    return abs(b)**2
from math import exp
for d,H in ((0.02,1e-3),(0.05,1e-3),(0.05,3e-3)):
    print("swept wave d=%.2f H/w=%.0e: quanta %.4f, formula %.4f"%(d,H,sweep(d,H,n=60000),exp(pi*d*d/(4*H))-1))
