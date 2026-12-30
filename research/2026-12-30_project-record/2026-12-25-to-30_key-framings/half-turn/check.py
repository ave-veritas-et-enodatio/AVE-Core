"""Own check of the 15:29 result: do filled levels choose half a turn by themselves?
Separate code: foam builder of foam_light_waves.py (Delaunay), gradient descent on the turns, no use of the thread's scripts."""
import sys,math,itertools,time
sys.path.insert(0,'/home/user/work')
import numpy as np
hc=1.973269804e-7 # eV m
# 1. cubic net, one state a voxel, hop 1: energy a voxel with no turn and with half a turn round each square
N=120; k=(np.arange(N)+.5)/N*2*math.pi; c=np.cos(k)
s=c[:,None,None]+c[None,:,None]+c[None,None,:]; none=np.abs(2*s).mean()/2
c2=c*c; half=np.sqrt(c2[:,None,None]+c2[None,:,None]+c2[None,None,:]).mean()
print('cubic net: none %.4f, half a turn %.4f hops a voxel'%(none,half))
gain=(half-none)*0.5   # a hop is half a beat when the light electrons run at light's speed (2 t d/hbar = c)
print('gain %.4f beats a voxel = %.2e eV at 3.5e-29 m'%(gain,gain*hc/3.5e-29))
al=1/137.035999; beta=1/(4*math.pi*al)
print('price for light\'s own phase: %.1f beats a voxel (cosine), %.1f (square); %.0f and %.0f times the gain'%(3*2*beta,3*beta*math.pi**2/2,6*beta/gain,3*beta*math.pi**2/2/gain))
print('break-even a square: %.4f beats'%(gain/3))
# 2. facings
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1]).astype(complex)
P=(1j*sx)@(1j*sy)@(1j*sx)@(1j*sy); print('once round a square: ',np.round(P,12).tolist())
rng=np.random.default_rng(1)
worst=0
for _ in range(1000):
    p=rng.normal(size=(3,3)); U=np.eye(2,dtype=complex)
    for a,b in ((0,1),(1,2),(2,0)):
        n=p[b]-p[a]; n/=np.linalg.norm(n); U=(1j*(n[0]*sx+n[1]*sy+n[2]*sz))@U
    ph=np.sort(np.angle(np.linalg.eigvals(U)))/(2*math.pi); worst=max(worst,abs(ph[0]+.25),abs(ph[1]-.25))
print('round 1000 seams the two states come back turned by -1/4 and +1/4, worst miss %.1e'%worst)
print('beat at 3.5e-29 m %.2e eV, at 1e-31 m %.2e eV; a carrier of 0.26 to 0.31 beats is %.1e to %.1e electrons'%(hc/3.5e-29,hc/1e-31,.26*hc/3.5e-29/510998.95,.31*hc/3.5e-29/510998.95))
