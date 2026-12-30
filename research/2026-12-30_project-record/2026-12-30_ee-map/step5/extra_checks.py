"""Step 5, after the freeze: the few extra numbers the page quotes. 2026-12-30. Small sums only, nothing new enters the frozen run."""
import sys; sys.path[:0]=['/tmp/s5','/mnt/project-files/ee-map/step5']
import io, contextlib
from math import sqrt
from scipy.stats import chi2, norm, binom
with contextlib.redirect_stdout(io.StringIO()): import board as B
rows,S,judge=B.rows,B.S,B.judge
val=[i for i in rows if judge(i,2)[1] is not None]; p=2*norm.sf(3)
print('rows with a pull %d, limits and floors %d'%(len(val),len(rows)-len(val)))
from collections import Counter
print('sums by kind:',Counter(S[i][4] for i in rows))
print('odds that an honest table of %d values has at least one miss past 3: %.0f in 100; of 120: %.0f'%(len(val),100*(1-(1-p)**len(val)),100*(1-(1-p)**120)))
def apart(a,ea,b,eb): d=abs(a-b); return d/sqrt(ea*ea+eb*eb), d>3*(ea+eb)
print('cesium and rubidium: %.1f apart, too far for one law within 3 of each: %s'%apart(137.035999046,.27e-7,137.035999206,.11e-7))
print('CDF and the other W: %.1f apart, %s'%apart(80.4335,.0094,80.3625,.0077))
print('CDF with newer quark tables (2607.09861) and the other W: %.1f apart, %s; off the sum by %.1f'%(*apart(80.432,.016,80.3625,.0077),(80.432-80.3562)/sqrt(.016**2+.006**2)))
print('the two positronium splits: %.1f apart, %s'%apart(203.38865,.00067,203.3942,.0021))
s=203.39191; print('with the newer sum 203.39191(22) (1402.0876): older %.1f, newer %+.1f'%((203.38865-s)/sqrt(.00067**2+.00022**2),(203.3942-s)/sqrt(.0021**2+.00022**2)))
print('gallium with the newer capture chance (2610.22219, table 1): %.1f and %.1f'%((.81-1)/sqrt(.04**2+.011**2),(.78-1)/sqrt(.04**2+.011**2)))
m,e=.980,.050; w=[(.81,.04),(.78,.04)]; print('the Sun caught in gallium, 0.980 +- 0.050 of the sum: against the two tanks (%.3f +- %.3f, no share for a common error): %.1f apart'%(.795,.04/sqrt(2),(m-.795)/sqrt(e*e+.04**2/2)))
print('BaBar worked up anew (1705.03782): %+.1f; Belle 1.79(10): %+.1f; CLEO 1.75(18): %+.1f; BaBar against Belle: %.1f apart'%((1.704-1.645)/sqrt(.05**2+.02**2),(1.79-1.645)/.102,(1.75-1.645)/.181,abs(1.847-1.79)/sqrt(.054**2+.1**2)))
# the same outside for both: what if the bigger, computed load on light's line is used at the Z as well?
import quark_loops as Q
for d in (.02760,.02769,.02783):
    w=Q.mw_full(dah=d); s=Q.s2_full(dah=d); sw=(80.3625-w)/sqrt(.0077**2+.006**2); print('load %.5f: W %.4f (%.1f off), angle %.5f (nine lepton rows %.1f off), leptons\' own reading of the load %.1f off'%(d,w,sw,s,(.23113-s)/sqrt(.0002**2+.00006**2),(.02615-d)/sqrt(.00081**2+.0001**2)))
