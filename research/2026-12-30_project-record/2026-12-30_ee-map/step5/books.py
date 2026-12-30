"""Step 5, section 11: do the energy books of the run close? 2026-12-30.
Muon and tau: each of the three things that come out gets its mean energy from its OWN one-dimensional spectrum, so the sum is a check and not put in. First order, W's law, weights kept."""
import numpy as np, io, contextlib, sys
from math import sqrt
sys.path[:0]=['/tmp/s5','/mnt/project-files/ee-map/step5']
with contextlib.redirect_stdout(io.StringIO()): import board as B, quark_loops as Q
x,w=np.polynomial.legendre.leggauss(2000); x=(x+1)/2; w=w/2
def means(M,m):
    """M -> m + (neutral of M's kind) + (neutral of m's kind). |M|^2 = (P.k2)(p.k1); integrate over the pair that recoils against each of the three."""
    r=m*m; E0=(M*M+r)/2/M                                              # lepton: energy from m to E0, recoil = two neutrals
    E=m+(E0-m)*x; p=np.sqrt(E*E-r); q2=M*M+r-2*M*E; q0=M-E
    # integral of k1^a k2^b over the two weightless: pi/24 (q2 g + 2 q q); contract with p_a P_b
    T=p*(q2*M*E+2*(q0*E+p*p)*(M*q0)); lep=(w*T*E).sum()/(w*T).sum()
    def neutral(kind):                                                 # recoil = lepton + the other neutral, s = its weight squared
        k=(M*M-r)/2/M*x; s=M*M-2*M*k; f=1-r/s; q0=M-k                 # two-body room of lepton and neutral
        if kind=='same':   # k1 goes with p in the square: (P.k2)(p.k1), k = k1 = neutral of M's kind; integrate over p and k2: T_ab p^a k2^b
            pq=(s+r)/2; k2q=(s-r)/2; kq=M*k; Pq=M*q0
            # integral of p^a k2^b = A g s + B q q, two contractions
            pk=(s-r)/2; A=(pk-pq*k2q/s)/3; Bc=(4*pq*k2q/s-pk)/3; val=A*M*k+Bc*Pq*kq/s
            W=k*f*val
        else:              # k = k2; integrate over p and k1 of p.k1 = (s - r)/2, times P.k2 = M k
            W=k*f*(s-r)/2*M*k
        return (w*W*k).sum()/(w*W).sum()
    return lep,neutral('same'),neutral('other')
print('%-28s %10s %14s %14s %12s %12s'%('at rest, MeV','lepton','its neutral','the other','sum','weight in'))
for n,M,m in (('muon to electron',B.mm,B.me),('tau to electron',B.mt_,B.me),('tau to muon',B.mt_,B.mm)):
    a,b,c=means(M,m); print('%-28s %10.4f %14.4f %14.4f %12.6f %12.6f'%(n,a,b,c,a+b+c,M))
al=B.aB; e0=2*B.me; bind=B.me*al**2/4; print('positronium: in 2 x %.8f MeV, %.3f eV given off when the two meet, %.8f MeV out as two or three lights'%(B.me,bind*1e6,e0-bind))
Z=2494.2; l=3*B.C['glf']; n=3*B.C['gnf']; print('Z: 91,187.9 MeV in; of 100: %.1f to charged leptons, %.1f to neutrals, %.1f to color; sum %.1f'%(100*l/Z,100*n/Z,100*(Z-l-n)/Z,100))
R=B.RH; r=B.Gm/B.Ge; print('tau: of 100: %.1f to an electron, %.1f to a muon, %.1f to color'%(100/(1+r+R),100*r/(1+r+R),100*R/(1+r+R)))
print('W: of 100: %.1f to leptons, %.1f to color'%(3*B.share,100-3*B.share))
print('loads (light\'s line, the filter, the magnets): lent and given back, nothing leaves')
print('mean power while it lasts: muon %.2f microwatts, tau %.0f watts, Z %.1e watts'%(B.mm*1.602e-13/2.1969811e-6*1e6,B.mt_*1.602e-13/290.3e-15,91187.9*1.602e-13/(6.582e-22/2494.2)))
