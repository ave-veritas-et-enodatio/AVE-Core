"""Circuits with fewer settings than the numbers they copy. Published relations only, checked on today's measured numbers.
Nothing here is worked out from parts, so nothing here is a try. Energy: comparing numbers moves none.
"""
import numpy as np, math
from math import sqrt,pi,cos,acos,degrees,radians,sin,asin,atan2
np.set_printoptions(precision=5,suppress=True)
me,mm,mt,dmt=0.51099895069,105.6583755,1776.93,0.09
print('=== 1. Three alike coils in a ring (Koide 1981): sqrt(weight_k) = A + 2 B cos(d + 120k)')
def koide(a,b,c): return (a+b+c)/(sqrt(a)+sqrt(b)+sqrt(c))**2
K=koide(me,mm,mt); dK=abs(koide(me,mm,mt+dmt)-K)
print('ratio = %.6f +- %.6f, 2/3 = %.6f, off by %.1f uncertainties'%(K,dK,2/3,(K-2/3)/dK))
s=np.array([sqrt(me),sqrt(mm),sqrt(mt)])
A=s.mean(); common=3*A*A; total=(s**2).sum(); diff=total-common
print('common-mode share of the weight %.5f, differential share %.5f'%(common/total,diff/total))
B=sqrt(diff/6); print('A=%.5f B=%.5f sqrt(MeV); B/A=%.6f = %.3f dB'%(A,B,B/A,20*math.log10(B/A)))
# angle between amplitudes and the common axis
print('angle to the common-mode axis %.4f deg'%degrees(acos(s.sum()/sqrt(3)/np.linalg.norm(s))))
# predict tau from e, mu with ratio 2/3
from scipy.optimize import brentq
f=lambda x: koide(me,mm,x)-2/3
mtp=brentq(f,1700,1850); print('tau weight that follows from e and mu: %.4f MeV, measured %.2f +- %.2f'%(mtp,mt,dmt))
# phase
s2=np.array([sqrt(me),sqrt(mm),sqrt(mtp)]); A2=s2.mean(); B2=A2/sqrt(2)
d=acos((s2[2]/A2-1)/sqrt(2)); print('phase d = %.7f rad; 2/9 = %.7f; diff %.2e'%(d,2/9,d-2/9))
# clean three-setting check: with B/A=1/sqrt2 and d=2/9, scale from m_e
v=np.array([(1+sqrt(2)*cos(2/9+2*pi*k/3)) for k in range(3)]); v=np.sort(np.abs(v))**2
sc=me/v[0]; print('scale from the electron alone:',v*sc,'(mu measured 105.65838, tau 1776.93)')
sc=mm/v[1]; print('scale from the muon alone:',v*sc,'(e measured 0.51099895)')
for n,t in (('up kinds u c t',(2.16,1273.,172600.)),('down kinds d s b',(4.70,93.5,4183.)),('neutrinos, lightest 0',(1e-12,8.6e-3,50.1e-3))):
    print('same rule on',n,': %.3f'%koide(*t))
print('chance: a random ratio between 1/3 and 1 this near a given fraction: %.1e'%(2*abs(K-2/3)/(2/3)))

print('\n=== 2. Neutrals: three coupled lines. Clarke transform against the measured mixing')
C=np.array([[2,-1,-1],[sqrt(2)]*3,[0,sqrt(3),-sqrt(3)]])/sqrt(6)   # rows alpha, zero, beta
print('Clarke, squared (columns e mu tau; rows alpha, common, beta):\n',C**2)
def U(s12,s23,s13,dcp):
    a,b,c=[asin(sqrt(x)) for x in (s12,s23,s13)]
    c1,s1,c2,s2,c3,s3=cos(a),sin(a),cos(b),sin(b),cos(c),sin(c); e=np.exp(-1j*dcp)
    return np.array([[c1*c3,s1*c3,s3*e],[-s1*c2-c1*s2*s3/e,c1*c2-s1*s2*s3/e,s2*c3],[s1*s2-c1*c2*s3/e,-c1*s2-s1*c2*s3/e,c2*c3]])
u=U(0.3036,0.470,0.02215,radians(212)); print('measured, squared (rows modes 1 2 3; columns e mu tau):\n',(abs(u)**2).T)
s13=0.02215
tm1=1-2/(3*(1-s13)); tm2=1/(3*(1-s13))
for n,x in(('mode 1 locked to alpha',tm1),('mode 2 locked to the common mode',tm2)):
    print(n,'-> sin2 th12 = %.4f ; JUNO 2026 0.3036+-0.0064: off by %.1f ; JUNO 2025 0.3092+-0.0087: %.1f'%(x,(x-0.3036)/0.0064,(x-0.3092)/0.0087))
print('plain Clarke needs sin2 th13 = 0; measured 0.02215 +- 0.0006: off by %.0f'%(0.02215/0.0006))
# detuning against coupling, pair by pair and in full
for n,s2 in(('1-2 (sun, JUNO)',0.3036),('2-3 (mu and tau)',0.470),('2-3 other solution',0.561),('1-3 (reactors)',0.02215)):
    th=asin(sqrt(s2)); print(n,'angle %.1f deg, detuning/coupling = %.2f, largest swap %.3f'%(degrees(th),1/math.tan(2*th),sin(2*th)**2))
d21,d31=7.388e-5,2.509e-3
M2=(u*np.array([0,d21,d31]))@u.conj().T
print('self and mutual terms of weight squared, meV^2 (lightest taken as 0):\n',np.round(M2.real*1e6,1),'\n imaginary\n',np.round(M2.imag*1e6,1))
print('settings in: 3 self + 3 mutual + 1 phase - 1 common = 6; measured out: 2 differences + 3 angles + 1 phase = 6')

print('\n=== 3. Two coils, one with no spring of its own (Gatto, Sartori, Tonin 1968)')
md,ms,mb=4.70,93.5,4183.; mc,mtp_=1273.,172600.; mu=2.16
# two coils, one without a spring of its own: the TANGENT of the angle is sqrt(down/strange). |Vus| is the SINE. Put right 2026-12-30, audit thread.
dmd,dms=0.07,0.8
t=sqrt(md/ms); dt=t/2*math.hypot(dmd/md,dms/ms); s_=t/sqrt(1+t*t); ds=dt/(1+t*t)**1.5
t2=sqrt(1/20.07); s2_=t2/sqrt(1+t2*t2)
print('tangent = sqrt(down/strange) = %.4f +- %.4f ; the sine it gives = %.4f +- %.4f ; measured |Vus| = 0.2243 +- 0.0008 (tangent 0.2304): off by %.1f uncertainties, %.1f %%'%(t,dt,s_,ds,(0.2243-s_)/math.hypot(ds,0.0008),100*(s_/0.2243-1)))
print('same with the lattice ratio 27.23 and mu/md 0.474 (strange/down 20.07): tangent %.4f, sine %.4f'%(t2,s2_))
print('next pair: sqrt(strange/bottom) = %.3f, measured |Vcb| = 0.041'%sqrt(ms/mb))
