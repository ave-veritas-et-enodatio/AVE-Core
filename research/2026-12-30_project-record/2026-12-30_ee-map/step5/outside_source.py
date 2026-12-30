"""Step 5, section 6: the outside as an equivalent source (Thevenin). 2026-12-30.
Color's load on light's line and the top's uneven pull are UNKNOWN here and are read from 13 lepton rows only; then held against what the outside says itself.
Known physics (published full sums, see quark_loops.py), borrowed law: consistency. Energy: a load lends and gives back, nothing leaves."""
import csv, numpy as np
from math import sqrt, log
from scipy.optimize import least_squares
from scipy.stats import chi2
import sys; sys.path[:0]=['/tmp/s5','/mnt/project-files/ee-map/step5']
import quark_loops as Q
R={r['id']:r for r in csv.DictReader(open(__file__.rsplit('/',1)[0]+'/tests.tsv'),delimiter='\t')}
ROWS=['wz1','wz12','wz13','wz14']+['wz%d'%k for k in range(17,26)]
Al=lambda s:2*(1-4*s)/(1+(1-4*s)**2)
def sums(dah,mt,mh=Q.MH,extra=0.):
    """extra = an uneven pull (delta rho) on top, moves W, angle and doors as the top's does, first order"""
    W=Q.mw_full(mh=mh,dah=dah,mt=mt); s=Q.s2_full(mh=mh,dah=dah,mt=mt); gl,gt=Q.gam_full('l',mh=mh,dah=dah,mt=mt),Q.gam_full('t',mh=mh,dah=dah,mt=mt)
    if extra:
        s2=1-(W/Q.MZ)**2; c2=1-s2; W*=1+.5*c2/(c2-s2)*extra; s-=.23154*(1-.23154)/(1-2*.23154)*extra; gl*=1+1.2*extra; gt*=1+1.2*extra       # 1.2: 1 from the pull, 0.2 through the angle
    A=Al(s); return {**{'wz1':W,'wz2':W,'wz12':gl,'wz13':gl,'wz14':gt},**{'wz%d'%k:A for k in range(17,23)},**{'wz%d'%k:.75*A*A for k in range(23,26)}}
THEORY={'wz1':.004,'wz2':.004,'wz12':.02,'wz13':.02,'wz14':.02}      # the sum's own missing orders (hep-ph/0311148: 4 MeV; 1804.10236: 0.018 MeV; angle 4.7e-5)
def pulls(p,rows=ROWS,w=None,**k):
    S=sums(p[0],p[1],**k); out=[]
    for i in rows:
        v,e=float(R[i]['reading']),float(R[i]['minus']); th=THEORY.get(i,7.9*4.7e-5*(1 if int(i[2:])<23 else 1.5*.147))
        if w and i=='wz1': v,e=w
        out.append((v-S[i])/sqrt(e*e+th*th))
    return np.array(out)
def fit(rows=ROWS,w=None,start=(.0276,172.6)):
    f=least_squares(lambda q:pulls((q[0]*1e-2,q[1]*100),rows,w),(start[0]*100,start[1]/100)); C=np.linalg.inv(f.jac.T@f.jac); s=np.array((1e-2,100.)); e=np.sqrt(np.diag(C))*s
    return f.x*s,e,C[0,1]/sqrt(C[0,0]*C[1,1]),float((f.fun**2).sum()),f.fun
if __name__=='__main__':
    OUT=((.02760,.00010),(172.60,.27))
    print('WHAT THE OUTSIDE SAYS ITSELF: load on light\'s line %.5f +- %.5f, top %.2f +- %.2f GeV'%(*OUT[0],*OUT[1]))
    cdf=(float(R['wz2']['reading']),float(R['wz2']['minus']))
    a,b=float(R['wz1']['reading']),float(R['wz1']['minus']); wm=(a/b**2+cdf[0]/cdf[1]**2)/(1/b**2+1/cdf[1]**2); we=1/sqrt(1/b**2+1/cdf[1]**2)
    for name,w in (('W: mean without CDF, 80.3625 +- 0.0077',None),('W: CDF alone, 80.4335 +- 0.0094',cdf),('W: both together, %.4f +- %.4f (they differ by %.1f uncertainties)'%(wm,we,(cdf[0]-a)/sqrt(b*b+cdf[1]**2)),(wm,we))):
        p,e,rho,c,_=fit(w=w); ch2=c; n=len(ROWS)-2
        off=[(p[k]-OUT[k][0])/sqrt(e[k]**2+OUT[k][1]**2) for k in (0,1)]
        D=np.array([p[0]-OUT[0][0],p[1]-OUT[1][0]]); V=np.array([[e[0]**2+OUT[0][1]**2,rho*e[0]*e[1]],[rho*e[0]*e[1],e[1]**2+OUT[1][1]**2]]); both=float(D@np.linalg.solve(V,D))
        print('\n%s\n  read from 13 lepton rows: load %.5f +- %.5f (%+.1f), top %.1f +- %.1f GeV (%+.1f), the two hang together %.2f'%(name,p[0],e[0],off[0],p[1],e[1],off[1],rho))
        print('  the 13 rows fit: chi2 %.1f for %d (odds of more %.2f); both numbers at once against the outside: chi2 %.1f for 2 (odds %.3f)'%(c,n,chi2.sf(c,n),both,chi2.sf(both,2)))
        q=pulls((OUT[0][0],OUT[1][0]),w=w); print('  the 13 rows with the outside\'s own numbers put in: chi2 %.1f for 13 (odds %.3f), worst %s %+.1f'%((q**2).sum(),chi2.sf((q**2).sum(),13),ROWS[int(np.argmax(np.abs(q)))],q[int(np.argmax(np.abs(q)))]))
    print('\nHOW BIG THE OUTSIDE IS, SEEN FROM THE LEPTON ROWS: with load and top both at nought the rows give')
    p=(0.,1e-3); 
    from math import isfinite
    # leave the outside out step by step, using my own loop sum for the closed board
    from closed_w import B as CW      # AFTER THE FREEZE: closed W from leptons and bosons
    C=Q.closed(); S=sums(.0276,172.6)
    print('  W %.4f instead of %.4f GeV, angle %.5f instead of %.5f, lepton door %.3f instead of %.3f MeV (board.py, run A)'%(CW['W'],C['mwf'],C['s2c'],C['s2f'],C['glc'],C['glf']))
    print('\nWITHOUT the lepton rows\' angle (only W and doors), and without W:')
    for name,rows in (('W and the three doors',ROWS[:4]),('nine lopsidedness rows and the doors',ROWS[1:])):
        p,e,rho,c,_=fit(rows); print('  %-40s load %.5f +- %.5f, top %.1f +- %.1f, chi2 %.1f for %d'%(name,p[0],e[0],p[1],e[1],c,len(rows)-2))
    # angle from the nine rows alone
    from scipy.optimize import brentq
    def chi_s(s): 
        t=0
        for i in ROWS[4:]:
            A=Al(s); v=A if int(i[2:])<23 else .75*A*A; t+=((float(R[i]['reading'])-v)/float(R[i]['minus']))**2
        return t
    g=np.linspace(.228,.234,60001); c=np.array([chi_s(s) for s in g]); k=int(c.argmin()); lo=g[c<c[k]+1]; print('\nangle from the nine lepton rows alone: %.5f +- %.5f, chi2 %.1f for 8; full sum %.5f, off by %+.1f'%(g[k],(lo[-1]-lo[0])/2,c[k],Q.s2_full(),(g[k]-Q.s2_full())/sqrt(((lo[-1]-lo[0])/2)**2+6e-5**2)))
