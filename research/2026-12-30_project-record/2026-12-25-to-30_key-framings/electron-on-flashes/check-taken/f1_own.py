# F1 once more from the readings alone, in SI, by a road of my own.
h=6.62607015e-34; hb=h/(2*3.141592653589793); e=1.602176634e-19; m=9.1093837e-31; c=299792458.; NA=6.02214076e23
GeV3=(1e9*e/c)**2*(1e9*e/hb)     # one GeV^3 of "momentum squared per second" in SI
# white push: d<p^2>/dt = 6k, so energy per electron 3k/m, whatever state it sits in (double commutator with p^2/2m is a pure number)
n=4*NA/28.0855; P=39.8/86400/n*4.9*e; k=P*m/3
print("silicon: %.2e J/s = %.2e eV/s an electron, k %.2e GeV^3"%(P,P/e,k/GeV3))
two=55/100.72; print("two and more loose: %.2f a gram and day, %.0f times rarer, energy share %.1f %%"%(two,39.8/two,100*(two*8.7+4/100.72*12.5)/(39.8*4.9)))
kt=2.302585/(0.83*638870)*m*(h*148e9)/2; print("trap: k %.2e GeV^3, all three directions %.2e eV/s = %.1e J/s; ratio %.1e"%(kt/GeV3,3*kt/m/e,3*kt/m,kt/k))
def hop(l,L): return 0.1824*(m*c)**2*c*l**(8/3)/L**(11/3)
L=hb/(m*c)
print("memory of the electron's own length at 1e-31 m: %.1e GeV^3, %.0f times over silicon, %.1e times under the trap"%(hop(1e-31,L)/GeV3,hop(1e-31,L)/k,kt/hop(1e-31,L)))
print("shortest memory that passes: trap %.1e m, silicon %.1e m = %.1f own lengths; own length passes for flashes closer than %.1e m"%(L*(hop(1e-31,L)/kt)**(3/11),L*(hop(1e-31,L)/k)**(3/11),(hop(1e-31,L)/k)**(3/11),1e-31*(k/hop(1e-31,L))**(3/8)))
print("one hop lasts about %.1e s; light of 4.9 eV swings once in %.1e s, its angle by one radian in %.1e s"%(L/c,h/(4.9*e),hb/(4.9*e)))
yr=13.8e9*3.15576e7; print("since the beginning: silicon %.1e eV, trap %.1e eV"%(P*yr/e,3*kt/m*yr/e))
