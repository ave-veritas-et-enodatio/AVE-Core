# Numbers for step 6. SI units. By hand, worked from textbook constants.
import math as m
h=6.62607015e-34; hb=h/2/m.pi; c=299792458.; G=6.6743e-11; e=1.602176634e-19; k=1.380649e-23; Msun=1.98841e30
lP=m.sqrt(hb*G/c**3); EP=m.sqrt(hb*c**5/G)
kg=lambda J:J/c**2
print(f"Planck length {lP:.3e} m, Planck energy {EP:.3e} J")
print("A) least miss = hbar/(2 dt) = root(F)/2")
eps=h*429.228004229873e12
print(f"  strontium clock: step {eps:.3e} J, half of it {eps/2:.2e} J = {kg(eps/2):.1e} kg")
for N in (1e5,):
    print(f"  {N:.0e} strontium atoms, each locked by itself: {m.sqrt(N)*eps/2:.1e} J = {kg(m.sqrt(N)*eps/2):.1e} kg, timing {hb/(m.sqrt(N)*eps):.1e} s")
def coh(E,nu): return m.sqrt(h*nu*E)
E=2.05e6; nu=c/351e-9
print(f"  a laser shot of 2 MJ at 351 nm, if it were one perfect wave: {coh(E,nu):.1e} J = {kg(coh(E,nu)):.1e} kg")
E=1.; print(f"  1 J of green light (532 nm), one perfect wave: {coh(E,c/532e-9):.1e} J")
E=3*Msun*c**2; print(f"  merging black holes, 3 suns in waves at 150 Hz: {coh(E,150):.1e} J = {kg(coh(E,150))*1e9:.1f} micrograms, of {E:.1e} J")
print("  13.6 TeV as one step, half:",f"{13.6e12*e/2:.1e} J")
Me=5.972e24; print(f"  cap for the whole Earth: natural spread of its energy. heat: kT*root(3N) with N~1.3e50 atoms, 4000 K: {k*4000*m.sqrt(3*1.3e50):.1e} J; its ride round the Sun: v*root(m k T) = {2.98e4*m.sqrt(Me*k*300):.1e} J; rest energy {Me*c**2:.1e} J")
print("B) what has been weighed by its pull")
print(f"  smallest: 92 mg to about 10 percent: {0.1*92e-6*c**2:.1e} J; against a laser's 1.1e-6 J: {0.1*92e-6*c**2/1.1e-6:.0e} times; against the clock's 1.4e-19: {0.1*92e-6*c**2/(eps/2):.0e}")
def B(Z,A): return 15.8*A-18.3*A**(2/3)-0.714*Z*(Z-1)/A**(1/3)-23.2*(A-2*Z)**2/A+(12/A**.5 if (Z%2==0 and (A-Z)%2==0) else 0)
# measured binding energies per nucleon: Al-27 8.3316, Fe-56 8.7903 MeV
d=(8.7903-8.3316)/931.494; print(f"  Al against Fe: binding differs by {d:.2e} of the weight; 3.9e-14 / that = {3.9e-14/d:.1e}, so binding energy pulls like the rest to about 1 part in {d/3.9e-14:.0e}")
print("C) waves of the pace, if they run at s times light's speed: loss = 1/6 of the standard one over s^5, room 1.3e-4")
s=(1/6/1.3e-4)**.2; print(f"  at light's speed {1/6/1.3e-4:.0f} times too much; needs s > {s:.2f}")
print("D) a breach fed by loops on a grain a: (lP/a)^2 / pi per kind of wave, by order of magnitude, against the tightest limits")
for a in (1e-31,3.5e-29,3.7e-31):
    r=(lP/a)**2; print(f"  a={a:.1e} m: (lP/a)^2 = {r:.1e}, /pi = {r/m.pi:.1e}; over 1e-15 (pace): {r/m.pi/1e-15:.0e}; over 1e-7 (tie between paces): {r/m.pi/1e-7:.1e}; over 1e-20: {r/m.pi/1e-20:.0e}")
print("E) price on swelling lambda = 1 + d: pull that slows growth / pull between bodies = 1/(1+1.5 d)")
for d in (6.3e-4,1.6e-3,.01,.1): print(f"  d={d}: {1/(1+1.5*d)-1:+.2%}")
rho=3*(67.4e3/3.0857e22)**2/(8*m.pi*G)*c**2; print(f"  today's critical energy {rho:.2e} J per m^3; extra part 1.5 d of it at d=6.3e-4: {1.5*6.3e-4*rho:.1e} J per m^3")
print(f"  choke: 3GM/2c^2 over the edge 2GM/c^2 = {1.5/2}")
print("F) scandium: 1 mol lifted by 12.4 keV each, half up:",f"{6.022e23*12.4e3*e/2:.1e} J = {kg(6.022e23*12.4e3*e/2)*1e9:.1f} micrograms")
