"""Step 4, S3. A line that loads itself. When does it start, where are light's and color's lines, and what else would ring?
Borrowed: the usual sum of loads for light's line in smooth space (ladder, Landau gauge: threshold pi/3), color's running (four loops), the pion's formula (Pagels, Stokar). Written 2026-12-30."""
import numpy as np, math
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
print('A. LIGHT\'S LINE IN SMOOTH SPACE: the weight function B with B = 1 at rest, followed up to the rate where nothing is left to put in by hand')
def bare(alpha, top):      # what has to be put in by hand at the top rate, in units of the weight at rest. y = ln p^2, B' = dB/dy
    lam = 3*alpha/4/math.pi
    def rhs(y, z): B, C = z; x = math.exp(y); return [C, -C-lam*x*B/(x+B*B)]       # from (x^2 B_x)_x = -lam x B/(x+B^2)
    s = solve_ivp(rhs, (-8, 2*math.log(top)), [1., 0.], rtol=1e-10, atol=1e-45, dense_output=True, max_step=.5); return s
for a in (.5, 1.0, math.pi/3, 1.06, 1.08, 1.10, 1.2, 1.5, 2.0):
    s = bare(a, 1e18); y = np.linspace(0, 2*math.log(1e18), 40001); g = s.sol(y)[0]+s.sol(y)[1]; i = np.where(g < 0)[0]
    if len(i): t = math.exp(y[i[0]]/2); print('   strength %.4f: starts by itself, top rate / weight = %.3g   (rule of thumb exp(pi/sqrt(a/ac - 1))/4 = %.3g)' % (a, t, math.exp(min(700, math.pi/math.sqrt(max(a*3/math.pi-1, 1e-9))))/4))
    else: print('   strength %.4f: never starts; at a top rate 1e18 times the weight, %.3g of the weight still has to be put in by hand' % (a, g[-1]))
ac = math.pi/3; hbc = 1.973269804e-16; me = .51099895e-3; vox = hbc/1e-31
print('   threshold pi/3 = %.4f' % ac)
print('B. LIGHT\'S LOOP GAIN = strength / threshold: electron\'s rate %.2f %%, the Z\'s %.2f %%, a voxel\'s (1e-31 m) %.2f %%. It climbs the wrong way, up with the rate' % tuple(100*x/ac for x in (1/137.036, 1/127.95, 1/110.0)))
s = bare(1/137.036, vox/me); y = 2*math.log(vox/me); print('   what light\'s load does do: from a voxel\'s rate down it adds %.0f %% of the finished weight (strength held at 1/137)' % (100*(1-(s.sol(y)[0]+s.sol(y)[1]))))
print('   on a net with whole charges the threshold is 1/(4 pi 1.011) = %.4f = 1/%.1f; at a voxel\'s rate light is %.1f times below it' % (1/4/math.pi/1.011, 4*math.pi*1.011, (1/4/math.pi/1.011)*110))
need = 110-4*math.pi*1.011; per = 2/3/math.pi*math.log(vox/1e3); print('   to get there takes %.0f more kinds of charged particle as heavy as 1 TeV, and then the weight would be a voxel\'s own unless the strength sits right on the edge' % (need/per))
r = vox/me; print('   on the edge: for top rate / weight = %.2g the strength has to sit within %.2f %% above the threshold' % (r, 100*(math.pi/math.log(4*r))**2))
print('C. COLOR\'S LINE: loop gain (4/3 x strength / (pi/3)) from 0.1180 at the Z, four loops, down')
z3 = 1.2020569031595942
def beta(a, n):
    b0 = 11-2*n/3; b1 = 102-38*n/3; b2 = 2857/2-5033*n/18+325*n*n/54; b3 = (149753/6+3564*z3)-(1078361/162+6508*z3/27)*n+(50065/162+6472*z3/81)*n*n+1093*n**3/729; x = a/4/math.pi
    return -2*a*(b0*x+b1*x*x+b2*x**3+b3*x**4)
def run(a, m1, m2, n): return solve_ivp(lambda t, z: [beta(z[0], n)], (math.log(m1), math.log(m2)), [a], rtol=1e-9).y[0, -1]
a = run(.1180, 91.188, 4.18, 5); a = run(a, 4.18, 1.273, 4)
for q in (1.273, 1.0, .9, .8, .7, .65, .6): x = run(a, 1.273, q, 3); print('   at %.2f GeV: strength %.3f, loop gain %.2f' % (q, x, x*4/3/ac))
for L in (2, 3, 4):
    def beta(a, n, L=L):
        b0 = 11-2*n/3; b1 = 102-38*n/3; b2 = 2857/2-5033*n/18+325*n*n/54; b3 = (149753/6+3564*z3)-(1078361/162+6508*z3/27)*n+(50065/162+6472*z3/81)*n*n+1093*n**3/729; x = a/4/math.pi
        return -2*a*(b0*x+b1*x*x+(b2*x**3 if L > 2 else 0)+(b3*x**4 if L > 3 else 0))
    b = run(run(.1180, 91.188, 4.18, 5), 4.18, 1.273, 4); lo, hi = .45, 1.27
    def g(q):
        try: x = run(b, 1.273, q, 3); return (x if abs(x) < 50 and x > 0 else 50)*4/3-ac
        except Exception: return 50.
    print('   gain one at %.2f GeV with %d loops' % (brentq(g, .5, 1.27), L))
print('   the proton weighs 0.938 GeV. Nobody types in a small number: 0.118 at 91 GeV turns into 0.7 GeV by itself')
print('D. WHERE NO THRESHOLD IS NEEDED: a sea with a surface (a superconductor). gap = 2 x top x exp(-1/strength)')
for lab, top in (('from the bias, 174 GeV', 174.104), ('from a voxel\'s own rate', vox)): print('   %-26s the electron\'s weight takes a strength of %.4f only' % (lab, 1/math.log(2*top/me)))
print('   price: the surface sits at a wave number of its own, so the lowest state would never be at rest, and the sea picks a state of rest')
print('   a strong magnet does it too: weight = about sqrt(eB) x exp(-(pi/2) sqrt(pi/(2 strength))) = sqrt(eB) x %.1e, and it picks a direction' % math.exp(-math.pi/2*math.sqrt(math.pi*137.036/2)))
print('E. WHAT ELSE WOULD RING: the electron\'s own "pion" (a wave of the tie\'s phase) and a ripple at twice the weight, 1.022 MeV')
for lab, top in (('1 GeV', 1.), ('1 TeV', 1e3), ('a voxel', vox)):
    f = me/2/math.pi*math.sqrt(math.log(top**2/me**2)-1); g = me/f; da = g*g/16/math.pi**2
    print('   loads up to %-8s its size f = %.2f MeV, pull on electrons g = %.2f, moves the electron\'s magnet by %.1e, %.0e times what the readings leave (1e-12)' % (lab, 1e3*f, g, da, da/1e-12))
print('   the largest pull the magnet leaves for a weightless one: g = %.1e' % math.sqrt(1e-12*16*math.pi**2))
print('   color\'s line DOES have such a wave: the pion, 135 MeV, f = 92 MeV')
print('F. COLOR IN THE BIAS\'S PLACE: W of some 30 MeV (0901.3958) against 80,360: %.0f times too light' % (80360/30))
print('   color\'s line scaled up to do the bias\'s job would ripple at %.1f to %.1f TeV (0.4 to 0.55 GeV x 246 GeV / 92 MeV); the ripple is at 0.125' % (.4*246/92.1, .55*246/92.1))
