# Two of the row results worked another way, as smooth lines (no voxel grid), measure mu = .63
import numpy as np, math
from scipy.integrate import solve_ivp
from scipy.special import hankel1
mu=.63
# 1. a melt that hands lines on: long waves lose a*(ks)^2 of their power for each swap a voxel.
#    x = ln y, y voxels to the edge, local wave number ks = mu/y, local loss per beat r*a*(mu/y)^2
#    -> stiffness D = 1 - i r a mu/y  (loss of power per beat = r a (ks)^2)
def back(ra,end,ycut=1e-6,ytop=1e7):
    D=lambda x:1-1j*ra*mu*np.exp(-x)
    x0,x1=math.log(ycut),math.log(ytop)
    # state: psi, F = D psi'   ; psi'=F/D, F'=-mu^2 psi
    y0=[1+0j,0j] if end=='free' else [0j,1+0j]
    s=solve_ivp(lambda x,u:[u[1]/D(x),-mu*mu*u[0]],(x0,x1),y0,rtol=1e-9,atol=1e-14,method='DOP853')
    p,F=s.y[:,-1];q=F/(1j*mu)/D(x1)
    out=(p+q)/2;inn=(p-q)/2   # e^{+i mu x} runs outward with e^{-i w t}
    return abs(out/inn)**2
for a in(5.8,15):
    for r in(1,.1,.01):
        print('hands on, loss %4.1f (ks)^2, %.2f swaps a beat: cut at one voxel %.3f, at a tenth %.3f (free end)'%(a,r,back(a*r,'free',1.0),back(a*r,'free',.1)))
print('limit without a last voxel: free %.3f, e^-pi mu %.3f'%(back(5.8,'free'),math.exp(-math.pi*mu)))
# 2. bonds alone weaken as y^q from y_b inward, endless fade: psi = e^{-qx/2} H1(u), u=(2mu/q)e^{-qx/2}
def fade(q):
    f=lambda x:np.exp(-q*x/2)*hankel1(1,2*mu/q*np.exp(-q*x/2))
    h=1e-5;r=(f(h)-f(-h))/2/h/f(0)/(1j*mu)
    return abs((1+r)/(1-r))**2
def fade2(q):
    R=fade(q);return min(R,1/R)
for loss in(.10,.15,.19,.25,.5):
    q=-math.log2(1-loss);print('bonds lose %2.0f%% at each halving: back %.4f'%(loss*100,fade2(q)))
