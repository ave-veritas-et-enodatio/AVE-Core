"""Step 5, after the freeze: the W's weight on the closed board, built up from leptons and bosons instead of taking quarks off the published sum. 2026-12-30.
Why: one of the audit thread's four readers, who made their sums without seeing mine, found that "published sum minus my one-loop quarks" leaves color's higher loads in.
This is my own redo with my own loops. Borrowed: the published one-loop total and its Higgs steps (hep-ph/0311148, table 1), pole conventions as there.
Reactive loads only, no energy leaves."""
import sys; sys.path[:0]=['/tmp/s5','/mnt/project-files/ee-map/step5']
import numpy as np, quark_loops as Q
from math import pi, sqrt, log
from scipy.optimize import brentq
GF,AL=1.166379e-5,1/137.03599976; A2=pi*AL/(sqrt(2)*GF); x,wx=Q.x,Q.wx
def dal(m,MZ): return 2*AL/pi*float((wx*x*(1-x)*np.log(np.abs(1-x*(1-x)*MZ**2/m**2))).sum())
def dr(doublets,da,MW,MZ,lam=1e3):
    s2=1-(MW/MZ)**2; c2=1-s2; l=Q.loops(doublets,s2,MW,lam,mz=MZ); f=(4*pi*AL/s2)/(4*sqrt(2)*GF*MW**2)       # couplings here from 1/137 as in the table, not from the bias
    return da-f*l['ggz']+f*(l['WWw']-l['WW0'])+c2/s2*f*(l['ZZz']-l['WWw'])
LEP=[(1,1e-9,0.,m,-1.,1.) for m in (.51099895e-3,.1056583755,1.77693)]
def quarks(ml,mt): return [(3,ml,2/3,ml,-1/3,1.),(3,1.5,2/3,ml,-1/3,1.),(3,mt,2/3,4.7,-1/3,1.)]
def solve(D,MZ): return MZ*sqrt(.5+sqrt(.25-A2*(1+D)/MZ**2))
pole=lambda m,g:m-g*g/2/m
DL3=.0314977                                                              # leptons' load on light's line, three loops, as in the table's source
def build():
    MWp,MZp=80.399,pole(91.1875,2.4952)                                   # the table's own working point
    light=lambda ml:3*((4/9+1/9+1/9)*dal(ml,MZp)+4/9*dal(1.5,MZp)+1/9*dal(4.7,MZp)); ml=brentq(lambda m:light(m)-.027572,.01,1.)
    dl=sum(dal(m,MZp) for m in (.51099895e-3,.1056583755,1.77693)); top=3*4/9*dal(174.3,MZp)
    l=dr(LEP,dl,MWp,MZp); q=dr(quarks(ml,174.3),.027572+top,MWp,MZp); tot=283.41e-4; bos=tot-l-q
    bosH=bos+(307.35-283.41)*1e-4*log(125.13/100)/log(2); MZq=pole(91.1879,2.4955)
    one=l+bosH; two=one+DL3**2+(DL3-dl)                                   # leptons' load a second time, and its own higher loads
    lo,hi=two+2*DL3*(bosH+l-dl),two                                       # leptons times bosons: between nothing and twice
    W=[solve(D,MZq)+.0270 for D in (one,two,lo)]
    return dict(l=l,q=q,bos=bos,one=W[0],two=W[1],cross=W[2],W=(W[1]+W[2])/2,dW=sqrt(((W[1]-W[2])/2)**2+.004**2),check=solve(.035557,MZp)+.0270)
B=build()
if __name__=='__main__':
    print('one loop, Higgs 100: leptons %.5f, quarks %.5f, so bosons %.5f (table total 0.02834). The audit\'s reader has 0.03306, -0.00808, 0.00336 (0.00329 by a sum of their own)'%(B['l'],B['q'],B['bos']))
    print('check of the conventions: the table\'s full sum 0.035557 gives W %.4f, published 80.380'%B['check'])
    print('closed W: one loop only %.4f, with the leptons\' load twice %.4f, and leptons times bosons %.4f. Taken: %.4f +- %.4f GeV (4 MeV for what is left out, a guess)'%(B['one'],B['two'],B['cross'],B['W'],B['dW']))
    W=Q.mw_full(); print('full sum %.4f, so the outside as a whole moves the W by %+.0f MeV'%(W,1e3*(W-B['W'])))
    s2=1-(80.356/91.1879)**2; c2=1-s2; print('but it is two big pieces that nearly cancel: color\'s load on light\'s line alone %+.2f GeV (published derivative), the top\'s uneven pull alone %+.2f GeV (first order)'%(-1.077*.0276/.05907,.5*c2/(c2-s2)*80.356*3*1.1663788e-5*172.6**2/(8*sqrt(2)*pi**2)))
