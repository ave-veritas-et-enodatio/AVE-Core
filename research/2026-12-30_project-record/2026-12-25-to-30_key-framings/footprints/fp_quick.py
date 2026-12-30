# Quick recount of the footprint balance (framing 34), walls alike, Kelvin's foam = 14 neighbours on a body-centred grid.
# Another way than the author's: one trial state for the vacuum with rings (every wall in cos|dark> + sin|lit>), which gives a true
# upper limit, and pairs on one wall for the dark vacuum. Unit: one step, 3 hbar c/(14 d) = 194 J at 3.5e-29 m.
import numpy as np
hop = 14/6                          # hbar c/2d in steps
own = .75*hop                       # one half unit on a voxel, inertia hbar d/c
lit = 2*own                         # a lit wall
if __name__=="__main__": print(f"half unit on a voxel {own:.3f}, lit wall {lit:.3f}, every second wall lit {3.5*lit:.2f} steps a voxel")

# neighbours: 8 along the space diagonals (six-sided walls), 6 along the axes (four-sided walls); directions only enter by n
R = np.array([[x,y,z] for x in (-.5,.5) for y in (-.5,.5) for z in (-.5,.5)] + [[s*(i==0),s*(i==1),s*(i==2)] for i in range(3) for s in (-1,1)], float)
n = R/np.linalg.norm(R, axis=1)[:,None]
def grid(L=24):
    # cell of a body-centred grid: phases along its three primitive vectors
    A = .5*np.array([[-1,1,1],[1,-1,1],[1,1,-1]])
    B = 2*np.pi*np.linalg.inv(A).T
    u = (np.arange(L)+.5)/L
    U = np.array(np.meshgrid(u,u,u,indexing='ij')).reshape(3,-1).T
    return U@B
K = grid(); ph = K@R.T
C = np.cos(ph).sum(1); S = np.sin(ph)@n; S2 = (S**2).sum(1)
def sea(M, s=1., t=1.):             # steps a voxel that one kind brings at price M, openness s, step t against pair 1
    return -2*np.mean(np.sqrt((M-s*t*C)**2 + s*s*S2) - M)
if __name__=="__main__": print("one kind, price 14, open walls:", round(sea(14.),4), "(author 1.320 on 16 voxels)")
if __name__=="__main__": print("one kind, price 13.55:", round(sea(13.55),4), "times 24:", round(24*sea(13.55),2), "(author 33.01)")

def dark(M, t=1.):                  # second order: one pair on one wall with its footprint, halves on a voxel adding to 0 or 1
    M0 = M-own
    e1, e2 = 2*hop, 4*hop           # (0,1),(1,0): one voxel with a whole unit; (1,1): two
    return -7*4*(.5/(2*M0+e1)+.5/(2*M0+e2))
if __name__=="__main__": print("dark vacuum, one kind, second order at 13.55:", round(dark(13.55),4), "times 24:", round(24*dark(13.55),2), "(author -22.81 with the rest)")

def ring(N, M, s2):                 # trial state: sin^2(theta) = share of lit walls
    s = 2*np.sqrt(s2*(1-s2)); return 7*lit*s2 + N*sea(M, s)
from scipy.optimize import minimize_scalar, brentq
def best(N, M): 
    r = minimize_scalar(lambda x: ring(N, M, x), bounds=(.02,.5), method='bounded'); return r.x, r.fun
def light(N):                       # price at which the electron is light in the trial state: M = 14 * openness
    f = lambda M: M - 14*2*np.sqrt(best(N,M)[0]*(1-best(N,M)[0]))
    return brentq(f, 8., 14.)
if __name__=="__main__":
  for N in (1, 8, 14, 18, 22.5, 24, 30, 40):
      M = light(N) if N >= 14 else 13.5
      x, E = best(N, M)
      print(f"{N:5} kinds, price {M:.2f}: lit {x:.3f}, rings {E:.2f}, dark {N*dark(M):.2f}, rings lie lower by {N*dark(M)-E:+.2f}")
