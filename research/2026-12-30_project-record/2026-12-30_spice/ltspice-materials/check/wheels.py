"""Wheels at every wall (sheet M9b in a net): the kick, how fast they turn, and how far light's own noise spreads their angles. Sums, without a circuit.
A wheel's angle is the wall's volt-seconds, one turn = h/e. Its spin is the charge pushed across the wall, one unit = e. Cubes 1e-31 m wide, 471 ohm.
Turning all wheels round one voxel together changes no seam, so one wheel's angle can't be read. The sum of the four round a seam can. It's a spread between readings, not a jitter."""
import numpy as np
h,e,c,eps=6.62607015e-34,1.602176634e-19,299792458.,8.8541878128e-12; hbar=h/2/np.pi; a,Z=1e-31,471.
C=a/c/Z; L=a*Z/c; g2=e*e*Z/hbar                                                      # one wall, one seam; g2 = 4 pi / 109.6
Q,U,gap=1e-6*1e3,1e3,1e-5; print('single wheels: a capacitor of 1 uF at 1 kV with a gap of 10 um would take up %.2g J s'%(Q*hbar/e*gap/a)); print('pairs, half of it on each wheel: if the two differ by 1 part in 10^18, %.1g J s is left'%(Q*hbar/e*gap/a/2*1e-18))
year=365.25*86400; turn=h/e; print('at 1 V a meter one turn takes %.3g years'%(turn/(1*a)/year)); print('a Bohr radius from a proton: %.3g days'%(turn/(e/(4*np.pi*eps*5.29177e-11**2)*a)/86400))
n=96; k=2*np.pi*(np.arange(n)+.5)/n; s=4*np.sin(k/2)**2; K=np.sqrt(s[:,None,None]+s[None,:,None]+s[None,None,:])   # light's beat in units of c/a, for every wave that fits
ang=np.sqrt(g2/2*(2/3)*(1/K).mean()); spin=np.sqrt(1/g2/2*(2/3)*K.mean()); seam=np.sqrt(g2/2*(2/3)*K.mean())             # two waves over three walls, half a quantum each
print('light\'s own noise spreads each wheel\'s angle by %.3f rad = %.1f degrees, the sum round a seam by %.1f degrees, a wheel\'s spin by %.2f units'%(ang,np.degrees(ang),np.degrees(seam),spin)); print('noise energy in a cube: %.0f J'%(hbar*c/a*K.mean()))
print('in volts on a wall: %.2g, against %.0g from 1 V a meter'%(spin*e/C,1*a))
w=np.pi; S=Q*hbar/e*gap/a/2; vol=Q/U*gap/eps*gap                                                 # that capacitor turned over in one second: each wheel resists, its partner resists the other way, their axle holds both
print('turn it over in 1 s: the axles of the pairs hold %.1g N m in all, %.1g N m each, and nothing is felt outside. One voxel\'s own scale, light\'s pace x h/(2 pi) / width, is %.1g J'%(S*w,S*w/(vol/a**3),hbar*c/a))
