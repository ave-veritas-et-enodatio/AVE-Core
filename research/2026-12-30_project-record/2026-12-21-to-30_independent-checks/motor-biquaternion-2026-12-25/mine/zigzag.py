# Own short check (25 Dec 2026): a lossless line with one wave speed c everywhere and an impedance Z(x) = exp(2 A(x)); A' = a(x) climbs and falls.
# v=V/sqrt Z, i=I sqrt Z:  v' = -a v - jk i,  i' = a i - jk v.   Claims to test:
#  1 no cut-off if A stays bounded; slow waves run at c/sqrt(<Z><1/Z>)   2 for a triangle of height M: c M/sinh M
#  3 with a steady lean abar on top the cut-off is abar times that same speed (for small abar)
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq
def cell(k,parts):
    M=np.eye(2,dtype=complex)
    for a,l in parts: M=expm(l*np.array([[-a,-1j*k],[-1j*k,a]]))@M
    return M
tr=lambda k,p:(np.trace(cell(k,p))/2).real
for M in (0.5,1,2,4):
    L=1.; p=[(M,L),(-M,L)]; k=1e-4
    bl=np.arccos(tr(k,p)); print('triangle M',M,'speed',k*2*L/bl,'M/sinh M',M/np.sinh(M), 'tr at 0',tr(0,p))
    ab=1e-4; q=[(M+ab,L),(-M+ab,L)]        # lean: at k=0 trace/2=cosh(2 L ab)>1, cut-off where trace/2=1
    kc=brentq(lambda k:tr(k,q)-1,1e-9,10*ab); print('   lean',ab,'cut-off over lean',kc/ab)
# a random zigzag with bounded A: many steps of random length, A pulled back to nought at the end of the repeat
rng=np.random.default_rng(1)
for t in range(3):
    a=rng.normal(size=40); l=rng.uniform(.2,1,40); a-= (a*l).sum()/l.sum()
    p=list(zip(a,l)); k=1e-5; bl=np.arccos(tr(k,p)); A=0; I1=I2=0
    for x,y in p:
        I1+=np.exp(2*A)*(np.expm1(2*x*y)/(2*x)); I2+=np.exp(-2*A)*(-np.expm1(-2*x*y)/(2*x)); A+=x*y
    S=l.sum(); print('random zigzag: speed',k*S/bl,'1/sqrt(<Z><1/Z>)',1/np.sqrt(I1/S*I2/S))
