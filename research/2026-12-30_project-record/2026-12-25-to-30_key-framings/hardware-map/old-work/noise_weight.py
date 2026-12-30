# Light's own noise on neat rows (cubes) that keep their places, and the weight it gives gravity's waves.
# By hand, one small sum. The rows' links carry light as the shape of space tells them to:
#   beat of a wave k:  w^2 = (c/a)^2 * sum_i g^ii * 4 sin^2(k_i/2),   two waves for each k, half a quantum each.
# A gravity wave that stands still for a moment is  g_xx = 1+h, g_yy = 1/(1+h), g_zz = 1  (same volume).
import numpy as np
hbar=1.054571817e-34; c=299792458.; G=6.6743e-11; e=1.602176634e-19
n=160; k=(np.arange(n)+0.5)*2*np.pi/n; s=4*np.sin(k/2)**2
X,Y,Z=np.meshgrid(s,s,s,indexing='ij')
def E(h): return np.sqrt(X/(1+h)+Y*(1+h)+Z).mean()     # in hbar c/a a cube
E0=E(0.); print('noise of a cube at rest: %.4f hbar c/a = %.0f J at 1e-31 m'%(E0,E0*hbar*c/1e-31))
# way 1: numbers either side
for d in (0.05,0.02,0.01):
    # h and -h are not mirror images (1/(1+h)), so use u=ln(1+h), even in u
    Eu=lambda u:E(np.exp(u)-1)
    mu=(Eu(d)+Eu(-d)-2*E0)/d**2; print('  d=%.2f  stiffness mu, energy = mu h^2/2: %.4f hbar c/a^4'%(d,mu))
# way 2: second order by formula. w=sqrt(X e^-u+Y e^u+Z): w''=(X+Y)/(2w)-(Y-X)^2/(4 w^3)
w=np.sqrt(X+Y+Z); mu2=((X+Y)/(2*w)-(Y-X)**2/(4*w**3)).mean(); print('  by formula                              : %.4f'%mu2)
# the slanting stretch, g = exp(h*(e_xy+e_yx)), same volume: w^2 = (1+h^2/2)(X+Y) + Z - 2 h sin kx sin ky   (one natural way to lay the slant on cubes)
SX,SY=np.meshgrid(np.sin(k),np.sin(k),indexing='ij'); S=(SX*SY)[:,:,None]
mu3=((X+Y)/(2*w)-S**2/w**3).mean(); print('  slanting stretch, by formula            : %.4f'%mu3)
# gravity's wave h (plus): kinetic energy c^2/(32 pi G) * hdot^2, stored mu h^2/2  ->  w^2 = 16 pi G mu/c^2
lim=1.9e-23   # eV, the measured limit used on the branch and by the check of 2026-12-26
for a in (3.5e-29,3.7e-31,1e-31):
    m=mu2*hbar*c/a**4; W=np.sqrt(16*np.pi*G*m/c**2); mev=hbar*W/e
    print('a=%.1e m: weight %.2e eV, %.1e times the limit; the stiffness is %.1e times too much'%(a,mev,mev/lim,(mev/lim)**2))
