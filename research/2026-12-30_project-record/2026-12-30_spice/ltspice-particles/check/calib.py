"""Endless straight strings, one step long, on both nets: find Vc and Cw that give a pull of 180 MeV a step and flux that falls to 1/e in 0.875 steps (0.175 fm, arXiv 1410.4394)"""
import numpy as np
from scipy.optimize import minimize,brentq
P2=2*np.pi
def sq(u,M=14,dia=False):
    """square net, string along a row. u = Vc C. Returns pull x C, and the profile q_j (corner rows)"""
    d=np.zeros(2*M+1); d[M]=1                                       # voxel rows 0..2M, corner rows 0..2M-1 between them
    def f(q):
        Q=d.copy(); Q[:-1]+=q; Q[1:]-=q; return (Q**2).sum()/2+u/P2*(1-np.cos(P2*q)).sum(),Q[:-1]-Q[1:]+u*np.sin(P2*q)
    q=np.r_[-.3*np.ones(M)*np.exp(-np.arange(M)[::-1]),.3*np.ones(M)*np.exp(-np.arange(M))]*0
    r=minimize(f,q,jac=True,method='L-BFGS-B',options=dict(maxiter=20000,ftol=1e-17,gtol=1e-12)); return r.fun,r.x
def six(u,M=14):
    """six walls, string of one color along a row; the charge round a corner is s times that color, two of three slip parts feel it"""
    n=2*M                                                           # strips; rows 0..2M, row M carries the string
    def f(z):
        U,D=z[:n],z[n:]; Q=np.zeros(n+1); Q[M]=1; Q[:-1]+=U; Q[1:]-=D; S=U-D
        E=(Q**2).sum()/2+(S**2).sum()+2*u/P2*((1-np.cos(P2*U)).sum()+(1-np.cos(P2*D)).sum())
        return E,np.r_[Q[:-1]+2*S+2*u*np.sin(P2*U),-Q[1:]-2*S+2*u*np.sin(P2*D)]
    r=minimize(f,np.zeros(2*n),jac=True,method='L-BFGS-B',options=dict(maxiter=20000,ftol=1e-17,gtol=1e-12)); return r.fun,r.x[:n]
def depth_sq(u): return 1/np.arccosh(1+np.pi*u)                    # small signals on a square net, exact: 2 cosh k - 2 = 2 pi u
def depth_six(u):
    """small signals: U_j - D_(j-1) + 2(U_j - D_j) + 4 pi u U_j = 0, mirrored for D. U,D ~ x^j"""
    a=3+4*np.pi*u                                                   # a U = D(2 + 1/x); a D = U(2 + x)  ->  a^2 = (2+x)(2+1/x) = 5 + 2(x+1/x)
    c=(a*a-5)/4; return (3**.5/2)/np.arccosh(c)                    # x + 1/x = 2 cosh k, rows are sqrt3/2 of a step apart
if __name__=='__main__':
    for nm,dep,g in(('four walls',depth_sq,sq),('six walls',depth_six,six)):
        u=brentq(lambda u:dep(u)-.875,1e-3,2); E,q=g(u); C=E/180; print('%s: Vc Cw = %.5f, pull x Cw = %.5f -> Cw = %.5g F, Vc = %.3f V; profile'%(nm,u,E,C,u/C),np.round(q[10:18],4),'tail ratio',np.round(np.log(q[20]/q[21]),4))
