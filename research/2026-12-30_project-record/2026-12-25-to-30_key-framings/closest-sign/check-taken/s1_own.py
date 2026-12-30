# My own sum for "what can DESI's whole map say", written before opening the audit's scripts.
# BAO: DR2 table as printed (2503.14738, read 28 Dec). CMB: short form theta*, wb, wbc (from memory, same paper, appendix A).
# Supernovae: 20 bins, one free offset, sized so that Omega_m comes out to +-0.015 in the steady model (as DES's new calibration prints).
import numpy as np, sys
from scipy.optimize import least_squares
from scipy.stats import chi2, norm
c=299792.458
z_=np.array([0.295,0.510,0.706,0.934,1.321,1.484,2.330])
DV=(7.942,0.075)
DM=np.array([13.588,17.351,21.576,27.601,30.512,38.988]); eM=np.array([0.167,0.177,0.152,0.318,0.760,0.531])
DH=np.array([21.863,19.455,17.641,14.176,12.817,8.632]);  eH=np.array([0.425,0.330,0.193,0.221,0.516,0.101])
r =np.array([-0.459,-0.404,-0.416,-0.434,-0.500,-0.431])
cm=np.array([0.01041,0.02223,0.14208]); cC=1e-9*np.array([[0.006621,0.12444,-1.1929],[0.12444,21.344,-94.001],[-1.1929,-94.001,1488.4]])
cL=np.linalg.cholesky(np.linalg.inv(cC)).T
x,w=np.polynomial.legendre.leggauss(64)
# supernovae: bins and weights: 197 near ones (0.025-0.1), 1623 far ones (0.1-1.13), scatter per piece grows with z
zs=np.concatenate([np.linspace(0.03,0.09,4),np.linspace(0.15,1.10,16)])
n=np.concatenate([np.full(4,197/4.),1623*np.exp(-0.5*((np.linspace(0.15,1.10,16)-0.50)/0.23)**2)/np.exp(-0.5*((np.linspace(0.15,1.10,16)-0.50)/0.23)**2).sum()])
sig=np.concatenate([np.full(4,0.17),0.14+0.12*np.linspace(0.15,1.10,16)])
def E2(z,Om,Or,w0,wa): 
    a=1/(1+z); return Om*(1+z)**3+Or*(1+z)**4+(1-Om-Or)*a**(-3*(1+w0+wa))*np.exp(-3*wa*(1-a))
def comov(z,Om,Or,w0,wa):
    # integral 0..z dz/E, for an array of z, Gauss in ln(1+z)
    z=np.atleast_1d(z); L=np.log1p(z)[:,None]; u=0.5*L*(x+1); zz=np.expm1(u)
    return (0.5*L*w*(1+zz)/np.sqrt(E2(zz,Om,Or,w0,wa))).sum(1)
def rs(z,wb,wm,h):  # sound horizon by integral
    Og=2.4728e-5/h**2; Or=Og*(1+0.2271*3.044); Om=wm/h**2
    a=1/(1+z); s=0.5*np.sqrt(a)*(x+1)  # a=s^2
    A=s*s; R=3*wb/(4*2.4728e-5)*A
    H=np.sqrt(Om/A**3+Or/A**4)
    return (0.5*np.sqrt(a)*w*2*s*c/np.sqrt(3*(1+R))/(A*A*100*h*H)).sum()
def thstar(Om,h,wb,w0,wa):
    wm=Om*h*h; g1=0.0783*wb**-0.238/(1+39.5*wb**0.763); g2=0.560/(1+21.1*wb**1.81); zs_=1048*(1+0.00124*wb**-0.738)*(1+g1*wm**g2)
    Or=2.4728e-5/h**2*(1+0.2271*3.044); 
    return rs(zs_,wb,wm,h)/(c/(100*h)*comov(zs_,Om,Or,w0,wa)[0])
cal=1.0
def model(p):
    Om,h,wb,w0,wa=p; Or=2.4728e-5/h**2*(1+0.2271*3.044)
    wbc=Om*h*h-0.06/93.14
    rd=147.05*(wb/0.02236)**-0.13*(wbc/0.1432)**-0.23
    d=comov(z_,Om,Or,w0,wa)*c/(100*h)/rd; H=c/(100*h*np.sqrt(E2(z_,Om,Or,w0,wa)))/rd
    dv=(z_[0]*d[0]**2*H[0])**(1/3.)
    t=np.array([thstar(Om,h,wb,w0,wa)*cal,wb,wbc])
    mu=5*np.log10((1+zs)*comov(zs,Om,Or,w0,wa))
    return dv,d[1:],H[1:],t,mu
# calibrate theta* on Planck's own best fit
h,wb,wbc=0.6736,0.02237,0.14237; Om=(wbc+0.06/93.14)/h**2
cal=0.0104110/thstar(Om,h,wb,-1.,0.)
def baoresid(dv,dM,dH,D,gain=1.0):
    a=(dM-D[1])/eM; b=(dH-D[2])/eH; q=np.sqrt(gain)
    return np.concatenate([[q*(dv-D[0])/DV[1]],q*a,q*(b-r*a)/np.sqrt(1-r*r)])
def snresid(mu,m,f):
    d=(mu-m)/sig*np.sqrt(n)*f; u=np.sqrt(n)*f/sig; return d-u*(d@u)/(u@u)
def fit(data,use,free,f=1.0,extra=None,p0=None):
    p0=np.array([0.31,0.68,0.0223,-1.,0.]) if p0 is None else np.array(p0)
    idx=[0,1,2,3,4] if free else [0,1,2]
    sc=np.array([0.01,0.01,0.0002,0.1,0.3])
    def res(q):
        p=np.array([0.31,0.68,0.0223,-1.,0.]); p[idx]=p0[idx]+q*sc[idx]
        dv,dM,dH,t,mu=model(p); o=[]
        if 'B' in use: o.append(baoresid(dv,dM,dH,data['B']))
        if 'C' in use: o.append(cL@(t-data['C']))
        if 'S' in use: o.append(snresid(mu,data['S'],f))
        if extra is not None: o.append(baoresid(dv,dM,dH,extra[0],extra[1]))
        return np.concatenate(o)
    s=least_squares(res,np.zeros(len(idx)),method='lm',xtol=1e-9,ftol=1e-9)
    p=np.array([0.31,0.68,0.0223,-1.,0.]); p[idx]=p0[idx]+s.x*sc[idx]
    J=s.jac; C=np.linalg.inv(J.T@J); return 2*s.cost,p,np.sqrt(np.diag(C))*sc[idx]
def S(d2): return norm.isf(chi2.sf(max(d2,0),2)/2)
real={'B':(DV[0],DM,DH),'C':cm}
if __name__=="__main__":
    a=fit(real,'BC',False); b=fit(real,'BC',True)
    print("BAO+CMB: steady chi2 %.2f Om %.4f h %.4f | w0wa chi2 %.2f w0 %.2f+-%.2f wa %.2f+-%.2f | gain %.2f = %.2f sigma"%(a[0],a[1][0],a[1][1],b[0],b[1][3],b[2][3],b[1][4],b[2][4],a[0]-b[0],S(a[0]-b[0])))
