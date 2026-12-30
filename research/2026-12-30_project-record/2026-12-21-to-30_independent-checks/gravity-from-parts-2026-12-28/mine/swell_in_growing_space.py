# Our look at "One equation behind both roads": what if the body stands in a universe that grows?
# div(N^2 grad p) = 0 on one slice. Regular centre: only p = const. So the swelling is the same everywhere, but it's the universe's 3H, not nought.
# 1) numbers. 2) spherical case: N^2 r^2 p' = C, C has to be 0 at a regular centre; with a hole, p grows as INT C/(N^2 r^2) and blows up where N goes to 0.
import math as m
H=67.4e3/3.0857e22; yr=3.156e7; c=299792458.; G=6.6743e-11
print(f"swelling 3H = {3*H:.2e} per second = {3*H*yr:.2e} per year, at every place, inside a body too")
R=6.371e6; V=4/3*m.pi*R**3
for a in (1e-31,): print(f"voxels {a} m wide: {1/a**3:.1e} per m^3, new ones {3*H/a**3:.1e} per m^3 and second; through the Earth's surface they'd leave at H R = {H*R:.1e} m/s")
for d in (6.3e-4,.004/1.5,.1):
    rho=d*(3*H)**2*c**2/(16*m.pi*G); print(f"extra weight d={d:.1e}: uniform term d*(3H)^2 c^2/16piG = {rho:.1e} J/m^3, against the Earth's {5514*c**2:.1e}")
