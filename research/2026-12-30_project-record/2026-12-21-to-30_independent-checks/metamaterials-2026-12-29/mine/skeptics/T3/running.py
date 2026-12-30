# pattern length needed for the running Earth's lean (swing 3.21e-6 instead of 4.65e-8): shift the numbers printed in rows.out, light goes as a^(2m)
from math import log10
for p,m,lp,lo in ((14,9,2,6),(16,10,-12,-10),(18,11,-22,-26),(20,13,-62,-56),(24,15,-86,-87)):
    x=2*m*log10(3.21e-6/4.65e-8); print("%d parts, order %d: log10(light/Earth's heat) pace %+.0f, ohms %+.0f"%(p,m,lp+x,lo+x))
