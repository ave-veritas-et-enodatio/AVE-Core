import numpy as np
from math import sqrt
# weak mixing from 1/137 and color's strength, one loop, a partner for each particle: sin2 = 1/5 + (7/15) alpha/alpha_s
al=1/127.95; 
for a in (0.1171,0.1180,0.1189): print("alpha_s %.4f: sin2 = %.4f, measured 0.2312, off %.2f percent"%(a,0.2+7/15*al/a,100*((0.2+7/15*al/a)/0.23122-1)))
# without partners: b=(41/10,-19/6,-7)
b1,b2,b3=41/10,-19/6,-7
r=(b1-b2)/(b2-b3)   # (1/a1-1/a2)=r(1/a2-1/a3)
# 1/a1=.6(1-s)/al, 1/a2=s/al
as_=0.118; s=(0.6/al + r/as_)/( (0.6+1+r)/al ); print("without partners: sin2 = %.4f"%s)
b1,b2,b3=33/5,1,-3; r=(b1-b2)/(b2-b3); s=(0.6/al + r/as_)/( (0.6+1+r)/al ); print("with partners, same way: %.4f"%s)
# Koide
me,mm=0.51099895,105.6583755
from math import isclose
lo,hi=1000.,2500.
f=lambda m:(me+mm+m)/(sqrt(me)+sqrt(mm)+sqrt(m))**2-2/3
for _ in range(100):
    mid=(lo+hi)/2
    if f(lo)*f(mid)<=0: hi=mid
    else: lo=mid
print("Koide: tau = %.3f MeV against 1776.93 +- 0.09 (1 part in %.0f)"%(mid,1776.93/0.09))
