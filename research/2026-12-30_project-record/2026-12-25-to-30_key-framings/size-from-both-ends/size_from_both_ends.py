# How wide may a voxel be, if its walls carry light alone and the vacuum has a state of rest?
# Lower end: a foam that swaps every N beats resists a slow slide with G*(N/2pi)^2 (in hbar/(c s^2)); gravity's own is (s/lP)^2/(16 pi).
# Upper end: the hardest cosmic ray, 0.2 to 3 Planck lengths in foam (independent check, 18:20).
import numpy as np
hb=1.054571817e-34; c=299792458.; Gn=6.67430e-11
lP=np.sqrt(hb*Gn/c**3)
print(f"Planck length {lP:.3e} m; widest voxel {3.5e-29/lP:.2e} of them")
print("light alone: spring 13 to 22 beats a voxel; a pattern lasts 2 to 20 beats")
for name,lim in (("only bending set by hand (0.0035 left over)",0.0035),("all three of gravity's terms set by hand (up to all of gravity, 1)",1.0)):
    print(name)
    for N in (2,5,20):
        lo,hi=[np.sqrt(16*np.pi*g/lim)*N/(2*np.pi) for g in (13,22)]
        print(f"  pattern lasts {N:2d} beats: voxels wider than {lo:7.1f} to {hi:7.1f} Planck lengths = {lo*lP:.1e} to {hi*lP:.1e} m")
print("Where light's noise in a foam that stands still would be as stiff as gravity itself:")
for g in (13,22): print(f"  spring {g}: {np.sqrt(16*np.pi*g):.0f} Planck lengths, {np.sqrt(16*np.pi*g)*lP:.1e} m")
print("cosmic ray: 0.2 to 3 Planck lengths, so the gap is a factor of")
a=np.sqrt(16*np.pi*13)*2/(2*np.pi)/3; b=np.sqrt(16*np.pi*22/0.0035)*20/(2*np.pi)/0.2
print(f"  {a:.1f} at best, {b:.0f} at worst; with only bending by hand {np.sqrt(16*np.pi*13/0.0035)*2/(2*np.pi)/3:.0f} at best")
# the plain nets of the gravity thread: noise resists sliding with 0.119 (slantwise) and 0.443 (along a cube) hbar/(c s^2)
for k in (0.119,0.443): print(f"  still cube net, light's noise {k}: equals gravity at {np.sqrt(16*np.pi*k):.1f} Planck lengths")
