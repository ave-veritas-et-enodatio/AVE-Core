# "Time is a rate of exchange between voxels" (Grant, 13:22). Does a trade around a closed loop come back the same?
# 1) mass at rest: rate between two resting clocks = sqrt(g_tt) ratio. Product round random loops of places outside the mass.
# 2) turning things: the count (not the rate) is off after one lap: Sagnac on the turning Earth, frame dragging round it.
# 3) what does show curvature: a gyroscope carried round (geodetic turn), here for a circular orbit.
import numpy as np
rng=np.random.default_rng(3); c=299792458.; G=6.674e-11; M=5.972e24; R=6.378e6; rs=2*G*M/c**2
worst=0
for _ in range(1000):
    r=R*(1+rng.random(12)*5); q=np.sqrt(1-rs/r); rate=q[np.r_[1:12,0]]/q; worst=max(worst,abs(np.prod(rate)-1))
print('product of rates round 1000 random loops about the resting Earth differs from 1 by at most',worst)
Om=7.2921159e-5; print('one lap of the equator, turning Earth: count off by', 2*Om*np.pi*R**2/c**2*1e9,'ns')
J=0.3307*M*(6.371e6)**2*Om; print('frame dragging alone, same lap:',4*np.pi*G*J/(c**4*R),'s')
a=7027.4e3; w=np.sqrt(G*M/a**3); yr=365.25*86400; print('gyroscope in a 642 km orbit turns by', 1.5*G*M/(c**2*a)*w*yr*180/np.pi*3600,'arcsec a year')
g=9.80665
# GPS net
rg=26.56e6; v=np.sqrt(G*M/rg); print('GPS: height +',86400*G*M/c**2*(1/R-1/rg)*1e6,'us/day, speed -',86400*v**2/2/c**2*1e6,'us/day (ground spin left out)')
