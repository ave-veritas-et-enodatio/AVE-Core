# T4 point 5: growing flat space in conformal time, by symbols and hand numbers
import sympy as sp, math
t,x,k,m,xi=sp.symbols('eta x k m xi',positive=True); a=sp.Function('a')(t)
# scalar wave of weight m on ds2=a^2(-deta^2+dx^2): (1/a^4) d(a^2 phi')... ; chi=a phi
chi=sp.Function('chi')(t); phi=chi/a
eq=sp.expand(sp.simplify((sp.diff(a**2*sp.diff(phi,t),t)+a**2*k**2*phi+a**4*m**2*phi)/a))
print("weight wave, chi=a phi:",sp.simplify(eq-(sp.diff(chi,t,2)+(k**2+m**2*a**2-sp.diff(a,t,2)/a)*chi)),"= 0, so chi''+(k^2+(m a)^2-a''/a)chi=0")
# light: sqrt(-g) g^{..} g^{..} = a^4 a^-2 a^-2 = 1 : both constants of the line unchanged
print("light: sqrt(g) g^00 g^11 =",sp.simplify(a**4*(-a**-2)*(a**-2)),", g^11 g^22 =",sp.simplify(a**4*a**-2*a**-2)," (no a left: matched, same beat on the rows for ever)")
# spinor: psi=a^(-3/2)chi : i g^mu d_mu chi = m a chi. one mode, k along z: H=((m a,k),(k,-m a)); check a^{3/2} removes 3a'/2a
print("spinor: damping term 3a'/(2a) minus from a^(-3/2):",sp.simplify(sp.Rational(3,2)*sp.diff(a,t)/a+sp.diff(a**sp.Rational(-3,2),t)/a**sp.Rational(-3,2)))
# gravity's waves: action a^2 M^2 (h'^2-(grad h)^2): stiffness and inertia both a^2, so pace even but ohms move
h=sp.Function('h')(t); print("gravity wave:",sp.expand(sp.diff(a**2*sp.diff(h,t),t)/a**2+k**2*h)," -> its ohms go as a^2: NOT matched; with a=eta (light's age) a''=0, with a=eta^2 (matter's age) a''/a=2/eta^2")
c=2.998e8;G=6.674e-11;hb=1.0546e-34;lP=math.sqrt(hb*G/c**3);H0=2.19e-18;eV=1.602e-19;yr=3.156e7
print("Planck length %.3e m"%lP)
print("part's width in meters if it stretches")
for s0 in (3.7e-31,1e-31,3*lP):
    print("  today %.2e:"%s0,"; ".join("%s %.1e m = %.1e lP"%(n,s0/z,s0/z/lP) for n,z in (("half size",2),("oldest light",1090),("first minutes",3e8),("first minutes",4e8))),"; reaches lP at 1+z=%.0f"%(s0/lP))
print("  today's width that gives lP in the first minutes: %.1e to %.1e m"%(lP*3e8,lP*4e8))
print("  gravity between two quanta of a part, (lP/s)^2: today %.1e, first minutes %.1e to %.1e"%((lP/1e-31)**2,(lP*3e8/1e-31)**2,(lP*4e8/1e-31)**2))
E1=755e3;s=1e-31;rho=E1/s**3;rc=3*H0**2*c**2/(8*math.pi*G);rg=4.17e-14
print("noise per m3 today %.2e J (755,000 J a cube), against all of space's reading %.1e: %.0e times"%(rho,rc,rho/rc))
print("noise of a fixed number of parts: each 1/a, per volume 1/a^4, push +1/3: like light. rho+p = 4/3 rho, not nought")
print("a part gives up %.1e J a second to the growth; ratio to the old light always %.0e"%(E1*H0,rho/rg))
extra=0.3*0.2271*rg
print("room for extra light-like energy (0.3 of a neutrino kind): %.1e J/m3 -> trim to %.0e; steady level 5.25e-10 -> trim to %.0e"%(extra,extra/rho,5.25e-10/rho))
print("if it weighed: growth rate %.1e per s against %.1e"%(math.sqrt(8*math.pi*G*rho/3)/c,H0))
print("level drops by a share 4*H0: %.1e a year of itself = %.1e J/m3 a year"%(4*H0*yr,4*H0*yr*rho))
# knobs: if the parts' own force settings stay put while weights rise by a
al=1/137.036
for nm,b in (("known particles, one loop",(5/3*4.1-19/6)/(2*math.pi)),("matter only (sum Q^2=8)",2*8/(3*math.pi))):
    print("1/137 read by atoms, parts' setting left alone, %s: 1/alpha moves %.2f per e-fold: %.2f %% since half size, %.1e a year now"%(nm,b,100*al*b*math.log(2),al*b*H0*yr))
print("strong setting has to move 1/alpha_s by %.2f per e-fold; left alone the proton's weight on the rows rises only as a^(2/9): p/e off by %.0f %% since half size"%(7/(2*math.pi),100*(1-2**(-7/9))))
print("stack w^N, N=61,54,50 at 6 dB: raising the common share by x lifts e, mu, tau by N x: for a factor 2 on e, mu/e off by %.1f %%"%(100*(1-2**(54/61-1))))
print("shares needed in the first minutes against today (ln 3.5e8=%.1f): e %.3f, mu %.3f, tau %.3f where today 0.5"%(math.log(3.5e8),*(0.5*math.exp(-math.log(3.5e8)/N) for N in (61,54,50))))
print("gravity on the rows falls 2H0 = %.1e a year; atoms' reading holds to about 1e-14..1e-13"%(2*H0*yr))
print("weights on rows rise H0 = %.1e a year"%(H0*yr))
