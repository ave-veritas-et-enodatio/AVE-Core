"""Own check of the angles in the 15:32 result: when do the known particles' filled waves push two unlike voxels apart?
Closed form for flat faces: the energy goes as the sum over n of (-1)^(n+1) cos(n x)/n^4 = 7 pi^4/720 - pi^2 x^2/24 + x^4/48.
One two-halved particle with alike faces (x = 0) pulls 7/4 as hard as light; a field without spin half as hard as light."""
import math
def turn(pull_in_lights, kinds):
    s=pull_in_lights/(1.75*kinds); x=1-math.sqrt(1-7/15*(1+s)); return 180*math.sqrt(x)
print('no light: %.1f'%turn(0,1)); print('light and one electron: %.1f'%turn(1,1))
for kinds,what in ((22.5,'neutrinos with one half'),(24,'neutrinos with two halves')):
    print(what,': light alone %.1f; with W, Z and gluons (12 lights) %.1f; with the Higgs field too (14 lights) %.1f'%(turn(1,kinds),turn(12,kinds),turn(14,kinds)))
print('four states stand %.2f degrees apart, five %.2f'%(math.degrees(math.acos(-1/3)),math.degrees(math.acos(-1/4))))
