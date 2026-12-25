"""Q1631 and Q1634 in numbers.  Arithmetic on the results of weight.py, misfit.py, pace.py.
Thin scattering off spots of weight g (weight times room): 1/l = n c g^2 k^2 / (2 pi (hbar v)^2), n = voxels per room, c = share of misfits."""
import numpy as np
hbarc = 1.973270e-7                                                         # eV m
me = 0.51099895e6; lc = hbarc/me; crab = 2.3e15/hbarc; turn = 6.9e14         # electron's length; wave number at 2.3 PeV; one turn in 112 microgauss (m)
print(f"electron's own length {lc:.4e} m; 2.3 PeV: {crab:.3e} radian a meter")
kinds = {'D (four-port net)': (1/1.5396, 3.35, .886, 1.74, 2.69), "K1 (Kelvin's foam)": (1/.7698, 4.01, .899, 1.78, 2.98), 'K2': (1/.7698, None, .862, 1.65, 2.05), 'G': (1/.7698, None, .821, 1.00, 1.48)}
for s in (3.5e-29, 1e-31):
    print(f"\nspacing s = {s:g} m: one beat hbar c/s = {hbarc/s:.2e} eV; k s at 2.3 PeV = {crab*s:.2e}")
    lo = min(k[3] for k in kinds.values()); hi = max(k[4] for k in kinds.values())
    print(f"  imbalance an electron's weight asks for, m = mu (hbar v/s)(p+ - p-), mu {lo} to {hi}: {s/lc/hi:.1e} to {s/lc/lo:.1e}")
    for name, (n, gg, v, *_) in kinds.items():
        if gg is None: continue
        g = gg/n*s**2; nn = n/s**3; v2 = v*v                                 # g in hbar v times m^2
        c = 2*np.pi*v2/(nn*g*g*crab**2*turn); pair = 8/9*(crab*s)**2
        print(f"  {name}: lone misfits at most one voxel in {1/c:.1e}; swapped neighbors at most one pair in {pair/c:.1e} voxels")
        for what, room in (("over the electron's own length", lc**3), ("over an atom", 4*np.pi/3*5.29e-11**3)):
            d = lambda cc: g*np.sqrt(cc*nn/room)*lc                          # change of weight over weight
            print(f"      weight from place to place, {what}: {d(c):.1e} of itself at that ceiling, {d(1.):.1e} if every voxel's sign were thrown at random; one part in 1e18 at one misfit in {1/(1e-18/d(1.))**2:.1e}")
    l = 11*s*(.5/(crab*s))**2
    print(f"  signs all at random: 11 voxels at half a radian a voxel, so {l:.1e} m at 2.3 PeV, {l*(2.3e15/1e11)**2:.1e} m at 100 GeV, {l*(2.3e15/me)**2:.1e} m at a momentum of one electron weight")
print("\nspacing at which short waves lag by the 2.5 parts in 1e20 that 2.3 PeV electrons allow (energy squared: twice that), if light does not lag with them:")
for b in (.005, .05, .25): print(f"  b = {b}: {np.sqrt(5e-20/b)/crab:.1e} m")
