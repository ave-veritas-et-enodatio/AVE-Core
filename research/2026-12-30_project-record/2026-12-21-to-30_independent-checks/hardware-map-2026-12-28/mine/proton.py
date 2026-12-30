# proton -> positron + pion if parts of size a tie three quarks to a lepton; my own sum
import math
hc=1.973269804e-16; hb=6.582119569e-25; mp=.93827; mpi=.13498; W=.11; yr=3.15576e7
def life(M,c=1): return hb/(mp/(32*math.pi)*(1-(mpi/mp)**2)**2*(c*W/M**2)**2)/yr
a=1e-31; lim=2.4e34
for nm,M in (("hbar c / a",hc/a),("pi hbar c / a (shortest wave a net carries)",math.pi*hc/a),("2 pi hbar c / a (a wave one part long, as in the 316,000 J)",2*math.pi*hc/a)):
    t=life(M); print(f"{nm}: M={M:.3g} GeV, {t:.2g} years, over the limit {t/lim:.2g}; with growth 2.5: {t/6.25/lim:.2g}")
