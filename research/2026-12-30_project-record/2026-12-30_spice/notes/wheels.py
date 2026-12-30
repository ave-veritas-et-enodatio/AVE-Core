"""Wheels at every wall (sheet M9b in a net): the kick, how fast they turn, and how much light's own noise makes them tremble. Sums, without a circuit.
A wheel's angle is the wall's volt-seconds, one turn = h/e. Its spin is the charge pushed across the wall, one unit = e. Cubes 1e-31 m wide, 471 ohm."""
import numpy as np
h,e,c,eps=6.62607015e-34,1.602176634e-19,299792458.,8.8541878128e-12; hbar=h/2/np.pi; a,Z=1e-31,471.
C=a/c/Z; L=a*Z/c; g2=e*e*Z/hbar                                                      # one wall, one seam; g2 = 4 pi / 109.6
Q,U,gap=1e-6*1e3,1e3,1e-5; print('single wheels: a capacitor of 1 uF at 1 kV with a gap of 10 um would take up %.2g J s'%(Q*hbar/e*gap/a))
year=365.25*86400; turn=h/e; print('at 1 V a meter one turn takes %.3g years'%(turn/(1*a)/year)); print('a Bohr radius from a proton: %.3g days'%(turn/(e/(4*np.pi*eps*5.29177e-11**2)*a)/86400))
n=96; k=2*np.pi*(np.arange(n)+.5)/n; s=4*np.sin(k/2)**2; K=np.sqrt(s[:,None,None]+s[None,:,None]+s[None,None,:])   # light's beat in units of c/a, for every wave that fits
ang=np.sqrt(g2/2*(2/3)*(1/K).mean()); spin=np.sqrt(1/g2/2*(2/3)*K.mean())             # two waves over three walls, half a quantum each
print('light\'s own noise: each wheel trembles by %.3f rad = %.1f degrees, its spin by %.2f units'%(ang,np.degrees(ang),spin)); print('noise energy in a cube: %.0f J'%(hbar*c/a*K.mean()))
print('in volts on a wall: %.2g, against %.0g from 1 V a meter'%(spin*e/C,1*a))
