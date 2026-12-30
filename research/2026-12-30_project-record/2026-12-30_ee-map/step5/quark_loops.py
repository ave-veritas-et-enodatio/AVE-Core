"""Step 5, helper: what quarks do to the W's weight, the Z's angle and the Z's lepton doors. My own one-loop sum. 2026-12-30.
Known physics, borrowed law: loops of fermions on the lines of light, W and Z (functions as in Peskin and Takeuchi 1992), coupling set by the bias.
Used to take the outside's load OFF the published full sums, so the board can be run closed. Units GeV. Nothing fitted.
Lossy part of the loops (real pairs) is dropped here: only the reactive load counts for the settings. Energy: a load is energy lent and given back."""
import numpy as np
from math import pi, sqrt, log
GF=1.1663788e-5; AL=1/137.035999177; MZ=91.1879; MH=125.13; MT=172.60; DAH=.02760; AS=.1177
x,wx=np.polynomial.legendre.leggauss(400); x=(x+1)/2; wx=wx/2
def _i(f): return float((f*wx).sum())
def LL(q2,m1,m2,lam=1e3):
    M0=x*m1*m1+(1-x)*m2*m2; M=np.abs(M0-x*(1-x)*q2)+1e-30; return -4/(16*pi**2)*_i(np.log(lam*lam/M)*(x*(1-x)*q2-.5*M0))
def LR(q2,m1,m2,lam=1e3):
    M0=x*m1*m1+(1-x)*m2*m2; M=np.abs(M0-x*(1-x)*q2)+1e-30; return -4/(16*pi**2)*_i(np.log(lam*lam/M)*(.5*m1*m2))
def loops(doublets,s2,MW,lam=1e3,mz=MZ):
    """doublets: list of (copies, mu, Qu, md, Qd, strength factor). Returns the pieces the filter needs, first order.
    coupling g^2 = 4 sqrt2 GF MW^2 (the bias), so that part of the next order is in."""
    g2=4*sqrt(2)*GF*MW**2; c2=1-s2; e2=g2*s2
    def P(q2):
        W=T3=TQ=QQ=0.
        for N,mu,Qu,md,Qd,k in doublets:
            if md is not None and mu is not None: W+=k*N*.5*LL(q2,mu,md,lam)
            for m,Q,I in ((mu,Qu,.5),(md,Qd,-.5)):
                if m is None: continue
                a,b=LL(q2,m,m,lam),LR(q2,m,m,lam); T3+=k*N*I*I*a; TQ+=k*N*I*Q*(a+b); QQ+=k*N*Q*Q*2*(a+b)
        return dict(WW=g2*W, ZZ=g2/c2*(T3-2*s2*TQ+s2*s2*QQ), gZ=sqrt(e2*g2/c2)*(TQ-s2*QQ), gg=e2*QQ)
    pZ,pW,p0=P(mz*mz),P(MW*MW),P(1e-8); d=1.; dZ=(P((mz+d)**2)['ZZ']-P((mz-d)**2)['ZZ'])/((mz+d)**2-(mz-d)**2)
    return dict(WWw=pW['WW']/MW**2, WW0=p0['WW']/MW**2, ZZz=pZ['ZZ']/mz**2, dZZ=dZ, gZz=pZ['gZ']/mz**2, ggz=pZ['gg']/mz**2, P=P)
def quark_part(s2,MW,mt=MT,dah=DAH,als=AS,lam=1e3):
    """first-order quark part of: delta r (without its two big pieces), delta alpha, delta rho, kappa, rho of the Z's lepton door"""
    kl=1+als/pi                                                        # color's own first load on light quark loops
    light=loops([(3,.05,2/3,.05,-1/3,kl),(3,1.5,2/3,.1,-1/3,kl)],s2,MW,lam); c2=1-s2
    at=als/(1+23/(6*pi)*als*log(mt/MZ)); kt=1-2/3*(1+pi*pi/3)*at/pi      # color's load on the top's uneven pull
    heavy=loops([(3,mt,2/3,4.7,-1/3,1.)],s2,MW,lam)
    rho_t=3*GF*mt*mt/(8*sqrt(2)*pi**2)
    r={k:light[k]+heavy[k] for k in ('WWw','WW0','ZZz','dZZ','gZz','ggz')}
    fix=rho_t*(kt-1)                                                   # move color's load on the uneven pull in by hand: it sits in WW0 - ZZ
    da=dah-7e-5                                                        # light quarks as read from outside, top by its known tiny share
    # delta r = [-gg'(0) + ggz] - ggz + (WWw - WW0) + c2/s2 (ZZz - WWw)
    dr1=da-r['ggz']+(r['WWw']-r['WW0'])+c2/s2*(r['ZZz']-r['WWw']-fix)
    drho=rho_t*kt; rem=dr1-da+c2/s2*drho
    kap=c2/s2*(r['WWw']-r['ZZz']+fix)-sqrt(c2/s2)*r['gZz']
    rhoZ=r['WW0']-r['ZZz']+r['dZZ']+fix
    return dict(da=da,drho=drho,rem=rem,dr=dr1,kap=kap,rhoZ=rhoZ)
# ---- the published full sums ------------------------------------------------------------------------------------------------------------------
DAL=.0314979                                                          # leptons' load on light's line up to the Z, 1804.10236's inputs use the sum of both
def mw_full(mh=MH,mt=MT,mz=MZ,dah=DAH,als=AS):                         # hep-ph/0311148, eq. 6
    L=log(mh/100); h=(mh/100)**2; t=(mt/174.3)**2-1; z=mz/91.1875-1; a=(DAL+dah)/.05907-1; s=als/.119-1
    return 80.3779-.05263*L-.010239*L*L+.000954*L**4-.000054*(h-1)-1.077*a+.5252*t-.0700*t*t-.004102*L*t+.000111*h*t-.0774*s+115.0*z
def s2_full(mh=MH,mt=MT,mz=MZ,dah=DAH,als=AS):                         # hep-ph/0608099, eq. 48
    H=mh/100; L=log(H); a=(DAL+dah)/.05907-1; t=(mt/178.)**2-1; s=als/.117-1; z=mz/91.1876-1
    return .2312527+4.729e-4*L+2.07e-5*L*L+3.85e-6*L**4-1.85e-6*(H*H-1)+2.07e-2*a-2.851e-3*t+1.82e-4*t*t-9.74e-6*t*(H-1)+3.98e-4*s-6.55e-1*z
def gam_full(which='l',mh=MH,mt=MT,mz=MZ,dah=DAH,als=AS):             # 1804.10236, eq. 13, MeV
    L=log(mh/125.7); t=(mt/173.2)**2-1; s=als/.1184-1; a=(DAL+dah)/.059-1; z=mz/91.1876-1
    c=dict(l=(83.983,-.061,.810,-.096,-.01,.25,-1.1,286),t=(83.793,-.060,.810,-.095,-.01,.25,-1.1,285),n=(167.176,-.071,1.26,-.19,-.02,.36,-.1,504))[which]
    return c[0]+c[1]*L+c[2]*t+c[3]*s+c[4]*s*s+c[5]*s*t+c[6]*a+c[7]*z
A0=sqrt(pi*AL/(sqrt(2)*GF))
def solve_mw(rhs,mz=MZ):                                              # MW^2 (1 - MW^2/MZ^2) = A0^2 rhs
    q=A0*A0*rhs/mz**2; return mz*sqrt((1+sqrt(1-4*q))/2)
def g_l(s2eff,rho,mz=MZ): return GF*mz**3/(6*sqrt(2)*pi)*rho*(1+(1-4*s2eff)**2)/4*(1+.75*AL/pi)*1e3
def closed(verbose=False,lam=1e3):
    mwf=mw_full(); s2=1-mwf**2/MZ**2; q=quark_part(s2,mwf,lam=lam); rf=mwf**2*s2/A0**2; c2=1-s2
    big=lambda da,dr: 1/((1-da)*(1+c2/s2*dr))
    rc=rf-(big(DAL+q['da'],q['drho'])+q['rem'])+big(DAL,0.); mwc=solve_mw(rc)
    kf=s2_full()/s2; kc=kf-q['kap']; s2c=1-mwc**2/MZ**2; sc=kc*s2c
    rhof=gam_full()/g_l(s2_full(),1.); rhoc=rhof-q['rhoZ']; gc=g_l(sc,rhoc)
    gnf=gam_full('n'); g0=GF*MZ**3/(6*sqrt(2)*pi)*.5*1e3; gnc=gnf-g0*q['rhoZ']
    out=dict(mwf=mwf,mwc=mwc,s2f=s2_full(),s2c=sc,glf=gam_full(),glc=gc,gnf=gnf,gnc=gnc,q=q,rf=rf,rc=rc,rhof=rhof,rhoc=rhoc)
    if verbose: print({k:(round(v,6) if not isinstance(v,dict) else {a:round(b,6) for a,b in v.items()}) for k,v in out.items()})
    return out
if __name__=='__main__':
    print('1. DOES MY LOOP SUM MATCH THE PUBLISHED ONE WHERE BOTH KNOW THE ANSWER? Top from 172.6 to 182.6 GeV')
    a,b=mw_full(),mw_full(mt=182.6); s2=1-a*a/MZ**2; q1,q2=quark_part(s2,a),quark_part(s2,a,mt=182.6); c2=1-s2
    f=lambda q:1/((1-DAL-q['da'])*(1+c2/s2*q['drho']))+q['rem']; rf=a*a*s2/A0**2; m=solve_mw(rf-f(q1)+f(q2))
    print('   W: published %+.1f MeV, mine %+.1f'%((b-a)*1e3,(m-a)*1e3))
    k=s2_full()/s2; s2n=1-m*m/MZ**2; print('   angle: published %+.6f, mine %+.6f'%(s2_full(mt=182.6)-s2_full(),(k+q2['kap']-q1['kap'])*s2n-s2_full()))
    r=gam_full()/g_l(s2_full(),1.); print('   lepton door: published %+.4f MeV, mine %+.4f'%(gam_full(mt=182.6)-gam_full(),g_l((k+q2['kap']-q1['kap'])*s2n,r+q2['rhoZ']-q1['rhoZ'])-gam_full()))
    print('   the cutoff of the loops has to drop out:',[round(quark_part(s2,a,lam=l)['rem'],9) for l in (1e2,1e3,1e6)],[round(quark_part(s2,a,lam=l)['kap'],9) for l in (1e2,1e3,1e6)],[round(quark_part(s2,a,lam=l)['rhoZ'],9) for l in (1e2,1e3,1e6)])
    print('   leptons\' load on light\'s line up to the Z, my loops: ',end='')
    L=loops([(1,1e-9,0.,m,-1.,1.) for m in (.51099895e-3,.1056583755,1.77693)],s2,a); e2=4*pi*AL
    def dal(q2):
        t=0
        for m in (.51099895e-3,.1056583755,1.77693):
            t+=2*AL/pi*_i(x*(1-x)*np.log(np.abs(1-x*(1-x)*q2/m**2)))
        return t
    print('%.6f (published first order .031419)'%dal(MZ**2))
    print('2. THE BOARD CLOSED AGAINST THE FULL SUM'); closed(True)
