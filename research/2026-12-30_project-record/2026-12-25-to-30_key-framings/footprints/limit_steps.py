# Does an electron's short wave outrun light, if a step is as strong as (or stronger than) the making of a pair?
# Mine, by hand on Kelvin's foam (14 neighbours on a body-centred grid), one light particle: E^2 = (M - r C)^2 + |S|^2, M = r C(0).
# C = sum of g cos(k.R), S = sum of g n sin(k.R). Unit of speed: the pace of the long wave, which is light's.
import numpy as np
from scipy.optimize import minimize, brentq
R = np.array([[x,y,z] for x in (-.5,.5) for y in (-.5,.5) for z in (-.5,.5)] + [[s*(i==0),s*(i==1),s*(i==2)] for i in range(3) for s in (-1,1)], float)
len_ = np.linalg.norm(R,axis=1); n = R/len_[:,None]
# wall areas of Kelvin's cell on a grid with cube edge 1: hexagons (8) and squares (6), side a = 1/(2 sqrt 2)
a = 1/(2*np.sqrt(2)); A = np.array([1.5*np.sqrt(3)*a*a]*8+[a*a]*6)
def run(g, name):
    c = np.einsum('i,ij,ij->', g*len_, n, n)/3      # pace of the long wave
    def E(k, r):
        ph = R@k; C = g@np.cos(ph); S = (g*np.sin(ph))@n; return np.sqrt((r*(g.sum()-C))**2 + S@S)
    def v(k, r):                                    # group speed, by hand
        ph = R@k; C = g@np.cos(ph); S = (g*np.sin(ph))@n; m = r*(g.sum()-C)
        dm = r*((g*np.sin(ph))@R); dS = (g*np.cos(ph))[:,None]*R       # d/dk
        return np.linalg.norm((m*dm + np.einsum('ia,ib,b->a', dS, n, S))/np.sqrt(m*m+S@S))/c
    # check the slope against a plain difference
    k0 = np.array([.7,-1.1,2.]); h=1e-6; num = np.linalg.norm([(E(k0+h*e,1.)-E(k0-h*e,1.))/(2*h) for e in np.eye(3)])/c
    assert abs(num - v(k0,1.)) < 1e-6
    rng = np.random.default_rng(1)
    def top(r):
        K = rng.uniform(-2*np.pi, 2*np.pi, (4000,3)); V = np.array([v(k,r) for k in K]); best = 0
        for i in np.argsort(-V)[:12]:
            s = minimize(lambda k: -v(k,r), K[i], method='Nelder-Mead', options=dict(xatol=1e-7,fatol=1e-10,maxiter=2000)); best = max(best, -s.fun)
        return best
    print(name)
    for r in (.5,.7,.8,.85,.9,1.,1.2,1.45,1.5,1.6): print(f"   steps {r:4.2f} of the pairs: fastest wave {top(r):.3f} of light's pace")
    print("   level with light at", round(brentq(lambda r: top(r)-1.0005, .6, 1.1, xtol=1e-4),3), "(the fastest wave 0.05 percent over)")
run(np.ones(14), "walls alike")
run(A/A.mean(), "walls by area")
