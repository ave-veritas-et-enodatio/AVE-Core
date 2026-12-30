"""An estimate for our own voxels, NOT one of the tries: how much do two neighbors know about each other through one wall?
Even net of cubes, light at 1/137, resting state. On our voxels a wall holds a whole number of field lines, and both sides know it.
H = (hbar c/s)[ g^2/2 sum E^2 + 1/(2 g^2) sum B^2 ], g^2 = 4 pi/137, E = whole lines through a wall.
Noise of the lines through a flat sheet of walls, wave by wave along the sheet:
   C(k) = khat^2 <1/w>/(2 g^2),  khat^2 = 4 sin^2(kx/2)+4 sin^2(ky/2),  w^2 = khat^2 + 4 sin^2(kz/2)
Count shared by the two sides (nats a wall) = mean of 1/2 ln(2 pi e C(k))   (many lines: whole numbers count like a smooth spread).
Second way: a small sheet, the real spread of whole numbers, wall by wall with its neighbors held out (chain rule bound)."""
import numpy as np, json, os
from scipy.special import ellipk
al=1/137.035999; g2=4*np.pi*al
def C(k2):  # <1/w> over kz in closed form: 2/(pi sqrt(k2+4)) K(m), m=4/(k2+4)
    return k2*(2/(np.pi*np.sqrt(k2+4)))*ellipk(4/(k2+4))/(2*g2)
def sheet(n,fine=True):
    k=(np.arange(n)+0.5)*2*np.pi/n; kx,ky=np.meshgrid(k,k); return C(4*np.sin(kx/2)**2+4*np.sin(ky/2)**2)
for n in (50,200,800):
    c=sheet(n); print(f"grid {n}: spread of lines through one wall {np.sqrt(c.mean()):.4f}, shared count {np.mean(0.5*np.log(2*np.pi*np.e*c)):.5f} nats a wall")
c=sheet(800); one=np.sqrt(c.mean()); h=np.mean(0.5*np.log(2*np.pi*np.e*c))
n=np.arange(-60,61); p=np.exp(-n**2/(2*one**2)); p/=p.sum()
print(f"whole numbers, one wall alone: {-(p*np.log(p)).sum():.5f} nats; smooth formula {0.5*np.log(2*np.pi*np.e*one**2):.5f}")
cond=np.exp(np.mean(np.log(c)))**0.5   # spread of a wall's count once all walls before it are known (Szego)
p=np.exp(-n**2/(2*cond**2)); p/=p.sum(); print(f"whole numbers, one wall once the others before it are known: spread {cond:.4f}, {-(p*np.log(p)).sum():.5f} nats (chain rule, should equal the shared count)")
# energy check of the noise: electric half of light's noise, 3 walls a voxel
k=(np.arange(80)+0.5)*2*np.pi/80; a=4*np.sin(k/2)**2; w=np.sqrt(a[:,None,None]+a[None,:,None]+a[None,None,:]); print(f"check: 3 walls x g^2/2 x spread^2 = {1.5*g2*one**2:.5f}, half of light's noise a voxel = {w.mean()/2:.5f} hbar c/s")
d=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'out','cut.json')))
tot=h+d['light_nats']
print(f"\nwith light's own links ({d['light_nats']:.3f} nats): {tot:.3f} nats a wall. If that were all a horizon counts (area/4), a cube would be {np.sqrt(4*tot):.2f} Planck lengths wide")
for kap in (7.3**2/(16*np.pi),12.2**2/(16*np.pi)): print(f"what gravity's strength asks for on our foams (test 18, 16 pi kappa = {16*np.pi*kap:.0f}): {4*np.pi*kap:.1f} nats for each square of a voxel's width")
