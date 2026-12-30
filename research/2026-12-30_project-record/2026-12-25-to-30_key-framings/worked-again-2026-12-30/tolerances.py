"""How perfect a voxel has to be, worked again by hand from the check's table (cubes, 1e-31 m wide, 471 ohm at one part).
Each line: what each voxel may stray if all on light's way stray alike, but the last, where they stray by chance."""
import math
hbar=1.054571817e-34;c=2.99792458e8;e=1.602176634e-19;eps0=8.8541878128e-12
w=1e-31; eps=eps0*376.730313/471; Cw=eps*w
T=13.8e9*365.25*86400
# 1 leak: half of a wave's energy sits in the walls, each wall loses it at rate 2/(R C) -> share lost T/(R C)
print(f'wall of a cube {Cw:.3e} F'); loss=1e-4
print(f'leak: over {T/(Cw*loss):.1e} ohm, if the oldest light may have lost 1 part in 10,000 (static space, so rough)')
# 2 coil across a wall: a lowest beat of 1e-18 eV
om=1e-18*e/hbar; print(f'coil across a wall: over {1/(om*om*Cw):.1e} H')
# 3 a hand: a full hand turns light by (k w)^2 a voxel. a burst at 1e26 m, turn between two colors under a quarter turn
d=1e26
for keV in (100,250,500):
    k=keV*1e3*e/(hbar*c); print(f'hand: under {math.pi/2/(k*k*w*d):.0e} of a full one, by light of {keV} keV from 1e26 m')
# 4 chance differences: scattering by grains, path = 6 pi / (k^4 w^3 delta^2); the hardest light of Cygnus X-3 comes 3e20 m
k=3.1e15*e/(hbar*c); L=3e20
print(f'chance: under {math.sqrt(6*math.pi*3/(k**4*w**3*L)):.0e}, if three paths fit in the way')
print(f'voxels on the way: oldest light {T*c/w:.0e} by time, Cygnus X-3 {L/w:.0e}')
