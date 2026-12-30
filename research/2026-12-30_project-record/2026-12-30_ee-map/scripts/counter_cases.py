"""Trying the opposite of each "can't" in the plan (2026-12-30).
Paper and small sums only. No try spent. Constants: CODATA 2022, PDG 2026.
Borrowed from known physics: E = hf, the weak force's law, the running of light's strength.
"""
import math, sys
sys.path.insert(0, '/mnt/project-files/ee-map/template')
import circuit_law as cl
h=6.62607015e-34; e=1.602176634e-19; c=299792458.0; hbar=h/2/math.pi
hbarc=1.973269804e-16  # GeV m
me=0.51099895069e-3; mmu=0.1056583755; bias=174.104; MW=80.3625; MZ=91.188; mt=172.56
print('1. A linear tank: L = (hbar/q^2)/omega, C = 1/((hbar/q^2) omega): the weight goes in twice, nothing comes out.')
print('\n2. A linear structure with a SIZE: a line of length l, open at both ends, f = c/2l')
f=me*1e9*e/h; print('   electron: l = %.4e m, that is half of h/(m c) = %.4e m: the length is the weight in other words'%(c/2/f, h/(me*1e9*e/c**2*c)/2))
print('   its overtones are 1:2:3..., so 206.768 is no overtone, and %d others would sit below the muon'%(int(mmu/me)-1))
print('\n3. A linear ROW OF STAGES (isolation transformer): the tie fades by a fixed factor a stage')
dB=20*math.log10(bias/me); print('   from the bias 174 GeV down to the electron: %.1f dB'%dB)
for s in (3,4,5,6): print('   at %d dB a stage: %.1f stages'%(s,dB/s))
for d in (1e-31,3.5e-29):
    E=hbarc/d; D=20*math.log10(E/me); print('   from a voxel of %.1e m (%.2e GeV): %.0f dB, %.0f to %.0f stages at 5 to 4 dB'%(d,E,D,D/5,D/4))
print('   one dB off on the whole row moves the weight by %.0f %%: a row gives the size, not the digits, unless the step is exact'%(100*(10**(1/20)-1)))
print('\n4. Light\'s strength at a voxel\'s own rate, if the known charged waves are all there are (one loop)')
# SM one-loop: alpha_1 (GUT norm) b=41/10, alpha_2 b=-19/6, from MZ
al=1/127.95; s2=0.23122
a1i=3/5*(1-s2)/al; a2i=s2/al
for d in (1e-31,3.5e-29):
    mu=hbarc/d; t=math.log(mu/MZ)/2/math.pi
    A1=a1i-41/10*t; A2=a2i+19/6*t; aem=1/(5/3*A1+A2)
    print('   %.1e m = %.2e GeV: 1/%.1f, still %.0f times below 1'%(d,mu,1/aem,1/aem))
print('\n5. Charge passed once or twice a beat')
print('   once: %.1f ohm; twice (the trembling at twice the beat): %.1f ohm. The figure is a way of counting.'%(h/e**2,h/e**2/2))
print('\n6. The top quark through a plain filter hit by one tone, against the spread of pairs')
x=mt/MW; q=38.5; one_tone=1/((1-x*x)**2+(x/q)**2); loads=3+6*(1+0.118/math.pi)
plain=cl.leak_rate(mt*1e3,bias)*cl.HB/cl.MEV*loads   # MeV, fifth-power law without any corner
print('   fifth-power law alone: %.1f MeV; one tone through the filter: %.2f MeV; spread over all pair weights: %.0f MeV; measured 1420'%(plain,plain*one_tone,plain*cl.corner_factor(mt*1e3)))
print('   one tone misses by a factor of %.0f, the spread by %.1f %%'%(1420/(plain*one_tone),100*(plain*cl.corner_factor(mt*1e3)/1420-1)))
print('\n7. A mirror with -1 near or at a horizon: how late is the echo? (Schwarzschild, black hole of 63 suns)')
G=6.67430e-11; Ms=1.98841e30; lp=1.616255e-35; M=63*Ms*G/c**2   # m
def delay(prop):   # proper distance outside the edge: prop = sqrt(8 M eps); round trip from the light ring at 3M, outside clock
    eps=prop**2/(8*M); rs=lambda r_minus: 2*M*math.log(r_minus/(2*M))
    return 2*((3*M+rs(M))-(2*M+eps+rs(eps)))/c
for name,p in (('a tenth of M',0.1*M),('one meter',1.0),('a voxel, 1e-31 m',1e-31),('a Planck length',lp),('1e-100 m',1e-100),('1e-1000 of a meter',None)):
    if p: print('   %-20s echo after %.3f s'%(name,delay(p)))
print('   each factor of ten closer adds %.2f ms, so exactly at the edge the echo never comes.'%(1e3*2*2*M*2*math.log(10)/c))
