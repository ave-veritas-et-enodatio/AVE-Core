"""Step 5, section 8: is the lepton board balanced by itself? 2026-12-30.
Two sums over one family's left halves (right halves written as left halves of the mirror particle): charge that leaks where three lines of light and W meet, and the count of left pairs.
Known (1972, 1982), borrowed. Range: formula of arXiv 1705.06726, scaled by hand. Energy: an unbalanced board isn't lossy, it just has no consistent sum above that range."""
from fractions import Fraction as F
from math import pi, sqrt
def sums(fields):
    """fields: (copies, pair?, Y) of left halves"""
    ww=sum(n*y for n,p,y in fields if p); yyy=sum(n*(2 if p else 1)*y**3 for n,p,y in fields); g=sum(n*(2 if p else 1)*y for n,p,y in fields); c=sum(n for n,p,y in fields if p); return ww,yyy,g,c
lep=[(1,True,F(-1,2)),(1,False,F(1))]; qu=[(3,True,F(1,6)),(3,False,F(-2,3)),(3,False,F(1,3))]
def show(n,f): w,y,g,c=sums(f); print('  %-44s two W with one light %6s   three lights %6s   with gravity %3s   left pairs %d (%s)'%(n,w,y,g,c,'even' if c%2==0 else 'odd'))
print('ONE FAMILY (every sum has to be 0, the count even)'); show('leptons',lep); show('leptons with a far half for the neutrino',lep+[(1,False,F(0))]); show('quarks',qu); show('both',lep+qu)
print('THREE FAMILIES: leptons %d left pairs, with quarks %d'%(3*sums(lep)[3],3*sums(lep+qu)[3]))
print('\nTHE OPPOSITE: what else balances a lepton family? N copies of a pair with charges q and q-1, their far halves without the W')
for N in range(1,8):
    q=(1+F(1,N))/2; f=lep+[(N,True,q-F(1,2)),(N,False,-q),(N,False,1-q)]; w,y,g,c=sums(f); print('  N = %d: charges %5s and %5s, sums %s %s %s, left pairs %d %s'%(N,q,q-1,w,y,g,c,'balanced' if (w,y,g)==(0,0,0) and c%2==0 else 'not balanced (odd count)'))
print('  N = 1 is the mirror family: the same charges with the other half on the W. Any odd N does it, so the balance asks for charges in Nths and not for a three.')
g2=4*sqrt(2)*1.1663788e-5*80.3625**2; f_=sqrt(1/(sqrt(2)*1.1663788e-5))/2
L=4*pi*f_/(3*g2/(16*pi**2)); print('\nUP TO WHERE? weight over grip of the filter %.1f GeV, W\'s pull squared %.4f: formula %.0f TeV for A = 3/2 (baryon count); leptons alone have A = 3/4, so about %.0f TeV'%(f_,g2,L/1e3,2*L/1e3))
print('quarks show up from 0.135 GeV on, so nature closes the gap a million times earlier')
