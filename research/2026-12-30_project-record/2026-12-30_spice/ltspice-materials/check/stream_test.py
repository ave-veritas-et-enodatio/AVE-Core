# If a magnet's lines were a stream of what carries light: how fast could it run, and how dense would it be?
# Lodge (reported 1907, from his book The Ether of Space, 1909): two million C.G.S. units of magnetic potential along the light's path don't hurry it by 1/50 of a wave.
# Taken for granted: one beam, green light, the stream carries light along in full and is in proportion to the field. Two beams going opposite ways would halve the speed and make it four times as dense.
# In Kelvin's net (sheet M7) a magnet's field is such a stream, of balls. In walls and seams it is a whirl round each seam, as small as a voxel, and wouldn't show up this way.
from math import pi
c=299792458.; mu0=4e-7*pi
Bl=2e6*1e-4*1e-2              # gauss times centimeters -> tesla times meters
wave=550e-9                   # green light, taken; Lodge's color isn't given
shift=wave/50                 # meters of path that one beam gained at most
u=shift*c/Bl                  # shift = (u/c) x length, u in proportion to the field -> m/s at 1 tesla
w=1/(2*mu0)                   # joules in a cubic meter at 1 tesla
rho=2*w/u**2                  # if that energy is the stream's motion, half rho u^2
print('field times length %.1f tesla meters, shift under %.0f nm'%(Bl,shift*1e9))
print('stream at 1 tesla: at most %.2f m/s'%u)
print('energy at 1 tesla: %.0f J in a cubic meter'%w)
print('then its density is at least %.2g kg in a cubic meter, %.0f times water, the same at every field'%(rho,rho/1000))
own=1e-3/9*1e4; print('Lodge\'s own figure, 1/9 mm a second for each C.G.S. unit of field: %.1f m/s at 1 tesla, %.0f times water. (He adds "or 16 miles per hour". 1/9 mm a second is %.1f inches per hour, so that looks like a slip.)'%(own,2*w/own**2/1000,1/9*3600/25.4))
