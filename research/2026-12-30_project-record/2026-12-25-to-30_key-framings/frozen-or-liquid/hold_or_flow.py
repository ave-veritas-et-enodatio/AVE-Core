# Simple numbers of "a foam is frozen or a liquid" (18:49) and of "the electron with two wires" (18:51), worked again.
import numpy as np
h=6.62607015e-34; hb=h/2/np.pi; c=299792458.; G=6.67430e-11; e=1.602176634e-19; me=9.1093837e-31
lP=np.sqrt(hb*G/c**3)
s0=3.5e-29; beat=hb*c/s0; tb=s0/c
print(f"one beat {beat:.1f} J, {tb:.3e} s; Planck length {lP:.4e} m")
print("\nMost beats that gravity allows, N = 2 pi sqrt(0.0035/(f*spring)), f = 16 pi (lP/s)^2")
for s in (3.5e-29,1e-31,2e-32,lP):
    f=16*np.pi*(lP/s)**2; N=lambda g: 2*np.pi*np.sqrt(0.0035/(f*g))
    print(f"  s={s:.2e}: light alone, as settled (17 to 22): {N(22):.4g} to {N(17):.4g}; in order (13 to 19): {N(19):.4g} to {N(13):.4g}; all known (98 to 284): {N(284):.4g} to {N(98):.4g}; in order (117 to 218) {N(218):.4g} to {N(117):.4g}")
s=np.sqrt(16*np.pi*lP**2*19*(np.array([2,2.5,3])/(2*np.pi))**2/0.0035)
print("  a hold of 2, 2.5, 3 beats at spring 19 is fine for voxels wider than", s)
print("\nCosts at the widest voxel:")
for b in (0.35,0.36,0.40,0.43): print(f"  {b} beat = {b*beat:.0f} J")
for name,b in (("all known, loose tie",(88,97)),("all known, tight tie",(37,38)),("light alone",(22,22))): print(f"  noise, {name}: {b[0]*beat:.0f} to {b[1]*beat:.0f} J a voxel")
print("\nFrozen foam:")
print(f"  a hump of exponent 24: 4.5 e^24 = {4.5*np.exp(24):.1e} beats")
for g in (98,284):
    mu=g*beat/s0**3; w=np.sqrt(16*np.pi*G*mu)/c
    print(f"  spring {g} beats a voxel = {mu:.2e} Pa: no gravity wave slower than {w/2/np.pi:.1e} a second")
Tcmb=2.7255; a=7.565733e-16; u=a*Tcmb**4
print(f"  glow: one swap gives 12 beats = {12*beat:.0f} J; share of voxels that outshines the oldest light: {u/(12*beat/s0**3):.1e}")
print(f"  age of the vacuum {4.35e17/tb:.1e} beats; e^(2*63) = {np.exp(126):.1e}")
Erot=2.57e29; V=1.083e21; w=7.292e-5; J=5.86e33
drag=2*G*J/(c**2*6.371e6**3)*6.371e6   # rate of dragging at the ground times radius (order of size)
rate=3*2.1e-7/6.371e6
print(f"  slide near the turning Earth {rate:.1e} per second: one voxel past the next in {1/rate/3.156e7:.0f} years; its turning is spent after {np.sqrt(2*Erot/V/(98*beat/s0**3))/rate:.1e} s")
print("\nHow far a voxel strays, scaled from all known waves (0.11 to 0.13, twelve like light) as 1/sqrt(number of kinds):")
for n in (1,2,3,12): print(f"  {n} kinds like light: {0.11*np.sqrt(12/n):.2f} to {0.13*np.sqrt(12/n):.2f}   (solid helium melts at 0.29)")
print("  count at the far end, spin included: all known 12*2+4 = 28 hold, 24*4 = 96 pull; light alone 2 against 0; light and one kind of electron 2 against 4")

print("\nElectron with two wires")
hop=hb*c/2/s0; step=9.0*hop; E=me*c**2
print(f"  hop {hop:.0f} J, step {step:.0f} J, price 6.3 steps = {6.3*step:.0f} J; Kelvin's foam 5.1 hops a step")
print(f"  rest energy {E/step:.2e} steps; price right to 1 part in {6.3*step/E:.1e}")
for s in (3.5e-29,lP):
    st=9*hb*c/2/s; print(f"  s={s:.2e}: rest energy {E/st:.1e} steps; wires alike to {E/st/1.25:.1e}; far levels leave {2.7*E/st:.1e} to {3.5*E/st:.1e} in g/2")
off=0.0074*step/e; print(f"  offset of a small handed foam {off:.1e} eV, over the limit 1.2e-19 eV by {off/1.2e-19:.1e}")
print(f"  dipole at 3.5e-29 m 1.3e-27 e cm over 4.1e-30: {1.3e-27/4.1e-30:.0f}; all of the weight allowed under {s0/310:.1e} m")
print(f"  electron at rest on Earth (370 km/s) thrown off after 71 km: {71e3/370e3:.2f} s; Planck 1.5e11 m: {30.4*86400/(1.5e11/370e3):.1f} times a month")

# g and weight of ANY light pair of halves: plain cube net, two halves tied by m + sum(1-cos k), field along z.
def lowest(m,N,q):
    # one block of spin along the field, kz = 0; q whole turns of phase through N x N cells
    phi=2*np.pi*q/N**2
    n=N*N; I=lambda x,y:(x%N)*N+(y%N)
    Tx=np.zeros((n,n),complex); Ty=np.zeros((n,n),complex)
    for x in range(N):
        for y in range(N):
            Tx[I(x+1,y),I(x,y)]=np.exp(-1j*phi*N*y) if x==N-1 else 1
            Ty[I(x,y+1),I(x,y)]=np.exp(1j*phi*x)
    Sx=(Tx-Tx.conj().T)/2j; Sy=(Ty-Ty.conj().T)/2j
    W=m*np.eye(n)+2*np.eye(n)-(Tx+Tx.conj().T+Ty+Ty.conj().T)/2
    H=np.block([[W,Sx-1j*Sy],[Sx+1j*Sy,-W]])
    ev=np.linalg.eigvalsh(H); return ev,phi
print("\nAny light pair of halves, on a plain net of another kind (cube, my own table): g/2 from the lowest level in a field")
for m in (0.02,0.05,0.1,0.3,1.0):
    N=22; ev,phi=lowest(m,N,1)
    pos=ev[ev>0].min(); neg=-ev[ev<0].max()
    lo=min(pos,neg)
    # lowest level: E^2 = m^2 + B(1 - g/2) (in units of the end's own top speed 1)
    print(f"  rest energy {m:.2f} beat: lowest level {lo:.5f}, g/2 = {1-(lo**2-m**2)/phi:.4f}, by hand 1/(1) - m = {1-m:.3f}")
