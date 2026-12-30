"""Simple numbers for a quantum liquid as a vacuum. Run: python3 -I numbers.py"""
import math
hbar=1.054571817e-34; c=299792458.0; kB=1.380649e-23; NA=6.02214076e23; G=6.67430e-11; e=1.602176634e-19
m3=3.0160293*1.66053907e-27
print('HELIUM-3 near absolute zero, no outside pressure (speeds from cond-mat/9801308: 55 m/s and 3 cm/s)')
Vm=36.84e-6                          # molar volume, m^3 (from memory)
n=NA/Vm; pF=hbar*(3*math.pi**2*n)**(1/3)
cl,ct=55.0,0.03
print('  along the axis / across it: %.0f times'%(cl/ct))
D=pF*ct; ms=pF/cl
print('  gap = p_F x 3 cm/s = %.2e J = %.2f mK ; m* = %.2f atoms'%(D,D/kB*1e3,ms/m3))
EL=ms*ct**2
print('  where its waves stop being like light, m* c_t^2 = %.2e J, is %.0f times UNDER the gap (Einstein-like law asks for far ABOVE)'%(EL,D/EL))
Eb=2.473*kB                          # binding of one atom at absolute zero (from memory)
print('  binding: %.2e J an atom, %.2e J in a cubic meter, and the drop pushes on nothing: pressure 0 (2 sigma / R)'%(Eb,Eb*n))
noise=D**4/(hbar**3*cl*ct**2)
print('  what an observer inside would add up for the noise of its waves, up to the gap: gap^4/(hbar^3 c_l c_t^2) = %.1f J/m^3 (/(6 pi^2): %.2f)'%(noise,noise/(6*math.pi**2)))
sig=1.5e-4                           # N/m, surface tension of helium-3 (from memory)
for R in (1e-3,1e-2,1.0): print('  a drop of radius %g m: pressure 2 sigma/R = %.1e Pa'%(R,2*sig/R))
print('  its own 1/137: 1/alpha = (1/(3 pi)) ln(gap^2/T^2): T = gap/10 gives %.2f, gap/100 gives %.2f'%(2*math.log(10)/(3*math.pi),2*math.log(100)/(3*math.pi)))
print()
print('A VACUUM OF THAT KIND')
EP=math.sqrt(hbar*c**5/G); lP=math.sqrt(hbar*G/c**3)
print('  terms in light\'s law that show a state of rest: under 1e-18 (0801.0724, from the hardest cosmic rays), and they go as (E_Planck/E_L)^2')
r=1e-18**-0.5
print('  so E_L > %.0e E_Planck, and parts finer than %.1e m, %.0e Planck lengths'%(r,lP/r,1/r))
print('  our voxels at 1e-31 m are %.0f Planck lengths wide'%(1e-31/lP))
Om,OL=0.315,0.685
for z in (0.5,1.0,2.0):
    mz=Om*(1+z)**3
    print('  a level that keeps step with matter would have been %.1f times as high at redshift %.1f'%((1+z)**3,z))
print('  matter today %.2e J/m^3, dark energy 5.25e-10'%(5.25e-10*Om/OL))
print('  ratio today, kappa = %.1f'%(OL/Om))
