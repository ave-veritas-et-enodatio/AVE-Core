"""Energy in, stored and out, and the sizes the note quotes.  Known numbers of other sections are named where they are used."""
import json
import numpy as np
hc, J, yr, lP = 1.973269804e-7, 1.602176634e-19, 9.4607e15, 1.616255e-35     # eV m; J per eV; light year; Planck length
beat = lambda a: hc/a                                                       # one beat, eV
print("one beat:", ", ".join(f"{a:g} m: {beat(a):.2e} eV = {beat(a)*J:.3g} J" for a in (3.5e-29, 1e-31, lP)))
dark = 5.3e-10                                                              # J/m^3, the measured level
for a in (3.5e-29, 1e-31, lP): u = 2*beat(a)*J/a**3; print(f"   {a:g} m: light's noise at 2.0 beats a voxel (section 9PD, 8 equal wires) {u:.1e} J/m^3; the price of a beat has to cancel it to 1 part in {u/dark:.0e}")
print("\nfive wires, four ports and the own beat: a wave along a port grows by 0.0269 (kb)^3 a beat, its energy by twice that")
for a in (3.5e-29, 1e-31, lP):
    f = lambda E, L: .0269*(E/beat(a))**3*L/a
    print(f"   {a:g} m: 1 GeV gamma ray over 10 billion light years {f(1e9, 1e10*yr):.0e} e-folds; 100 GeV electron over a million rounds of 27 km {f(1e11, 2.7e10):.0e}; energy where 13 billion light years make one e-fold {(a/(.0269*1.3e10*yr))**(1/3)*beat(a):.1e} eV")
print("\nearly and late waves: a pair with nothing in and nothing out; in print they need a cutoff under 3 MeV; ours, one beat at 3.5e-29 m, is", f"{beat(3.5e-29)/3e6:.0e} times that")
D = [json.load(open(f'out/nl_lasting_{s}.json')) for s in (1, 2, 3)]; T = [r['T'] for r in D[0]]
def cross(v): v = np.array(v); i = np.flatnonzero((v[:-1] > 1) & (v[1:] <= 1))[0]; return T[i] + (T[i+1] - T[i])*(v[i] - 1)/(v[i] - v[i+1])
seams = [[r['seams_own']/r['seams_other'] for r in d] for d in D]; size = [[r['size_own']/r['size_other'] for r in d] for d in D]; k = T.index(1.)
print("\na foam that lasts, three foams: own wall over a neighbor's at one spacing a beat: seams", " ".join(f"{s[k]:.3f}" for s in seams), "size", " ".join(f"{s[k]:.2f}" for s in size))
a, b = [cross(s) for s in size], [cross(s) for s in seams]; print("   of one size at a beat of", " ".join(f"{x:.2f}" for x in a), "; equally many seams at", " ".join(f"{x:.2f}" for x in b), "; apart", " ".join(f"{y-x:.2f}" for x, y in zip(a, b)))
print("   other settings on record: light's noise loads own beat and wall alike at 1.14 to 1.19 (section 9PD), gravity's waves keep pace at 0.21 (section 9UD)")
N = (3.8615926796e-13/3.5e-29)**4; x = .0828; print(f"\nflashes with a chance phase each: an electron spreads over some {N:.0e} of them; direct tie left by chance {x/np.sqrt(N):.0e} of a beat = {x/np.sqrt(N)*beat(3.5e-29):.0e} eV")
print("a netlist wired by chance, five wires a node: steps from one end to the other of", ", ".join(f"{np.log(n)/np.log(4):.0f} for {name}" for name, n in (("all voxel-beats of the seen universe", (8.8e26/3.5e-29)**3*(4.35e17*2.998e8/3.5e-29)),)))
