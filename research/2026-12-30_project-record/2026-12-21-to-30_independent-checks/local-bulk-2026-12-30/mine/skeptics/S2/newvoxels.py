# ours: what may each new voxel take out of light, and what may it put in? Closed formulas, sizes given.
import math
a=1e-31; H0=67.4e3/3.0857e22; T=13.8e9*365.25*86400
n=3*math.log(1091); print('new voxels for each old one since the oldest light set out: e-folds %.1f'%n)
print('share of the light in its own place that a new voxel may swallow: %.3f'%(math.log(2)/n))
rate=3*H0/a**3; u=4.17e-14
print('new ones %.2g a m3 a second; what each may put into light, if all of it stays under the oldest light (4.2e-14 J/m3): %.1g J, 1 part in %.1g of 3.7e6 J'%(rate,u/(rate*T),3.7e6*rate*T/u))
