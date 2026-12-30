# Numbers for the growth front, the cavitation picture and the bulk circuit.
# Constants: CODATA 2022 / PDG. Two values of the expansion rate, because they still disagree.
from math import pi, log, log10, sqrt
c=299792458.0; hbar=1.054571817e-34; h=2*pi*hbar; G=6.67430e-11
qe=1.602176634e-19; me=9.1093837139e-31; eps0=8.8541878188e-12
kB=1.380649e-23
Mpc=3.0856775814913673e22; yr=365.25*86400
lam=hbar/(me*c); lP=sqrt(hbar*G/c**3)
OL=0.685
for H0kms in (67.4,73.0):
    H0=H0kms*1e3/Mpc
    rho=3*H0**2/(8*pi*G)*c**2
    uL=OL*rho
    E=sqrt(2*uL/eps0)
    print(f"H0 {H0kms}: critical energy density {rho:.4e} J/m3, steady level {uL:.4e} J/m3 = {uL/qe/1e9:.3f} GeV/m3")
    print(f"   as an electric field {E:.2f} V/m ; Hubble time {1/H0/yr/1e9:.2f} Gyr; volume doubling (now) {log(2)/(3*H0)/yr/1e9:.2f} Gyr; mean wait per voxel 1/(3H) {1/(3*H0)/yr/1e9:.2f} Gyr")
    Hinf=H0*sqrt(OL)
    print(f"   far future: length doubling {log(2)/Hinf/yr/1e9:.2f} Gyr, volume doubling {log(2)/(3*Hinf)/yr/1e9:.2f} Gyr")
    Es=me**2*c**3/(qe*hbar)
    print(f"   pair field {Es:.3e} V/m, ratio {Es/E:.3e} = {20*log10(Es/E):.1f} dB")
H0=67.4e3/Mpc
uL=OL*3*H0**2/(8*pi*G)*c**2
for name,d in (("5e-28",5e-28),("3.5e-29",3.5e-29),("Planck",lP)):
    vol=d**3   # one voxel per d^3, plain estimate
    Ev=hbar*c/d
    print(f"d={d:.3e} ({name}): voxel energy hbar c/d {Ev:.3e} J = {Ev/qe/1e9:.3e} GeV; level * d^3 = {uL*vol:.3e} J ; ratio {uL*vol/Ev:.2e}; natural density hbar c/d^4 {Ev/vol:.2e} J/m3 = {log10(Ev/vol/uL):.1f} powers above the level")
print("volume of observable Universe voxels at 3.5e-29:", 4/3*pi*(4.4e26)**3/(3.5e-29)**3)
print("new voxels per second in a cubic metre at 3.5e-29:", 3*H0/(3.5e-29)**3)
print("new voxels per second in one electron-size cube:", 3*H0*(lam/3.5e-29)**3)
print("mechanical: tension level equals pressure 5e-10 Pa; atmosphere 101325 Pa ratio", 101325/uL)
print("\n-- neutron checks: mn-mp %.4f MeV, minus me %.4f ; electron magnet / neutron magnet %.1f ; hbar c / 0.8409 fm %.0f MeV"%(939.56542194-938.27208943,939.56542194-938.27208943-0.51099895,1838.281972/1.91304276,197.3269804/0.8409))
from math import log10
v=174.0; me_=0.51099895e-3
for n,E in (("3.5e-29",5.638e12),("Planck",1.2209e19)):
    print(n,"bias below voxel level: %.2f decades, squared %.1f ; grip squared %.1f ; loss per decade %.1f dB"%(log10(E/v),2*log10(E/v),2*log10(v/me_),20*log10(v/me_)/log10(E/v)))
d4=1.5396*(3.5e-29)**3
print("four-port volume per voxel 1.5396 d^3: allowed energy per new voxel / hbar c/d = %.2e"%(5.2532e-10*d4/903.3))
