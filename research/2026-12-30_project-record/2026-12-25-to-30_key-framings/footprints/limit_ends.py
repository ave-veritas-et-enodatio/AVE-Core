# How many ends (electrons, positrons and the like) sit on a voxel at any moment, and what their own half units add to its turning.
import sys, numpy as np
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import fp_quick as q
from limit_turning import solve
def ends(M,s,r): e=1e-3; return (q.sea(M+e,s,r)-q.sea(M-e,s,r))/(2*e)
for r in (.85,1.):
    M,l,d2,p,m=solve(24,r,1.); s=2*np.sqrt(l*(1-l)); n=ends(M,s,r)
    print(f"r {r}: price {M:.2f}, {n:.4f} ends a voxel for one kind, {24*n:.2f} for 24; walls' halves alone <J(J+1)> {d2:.2f}, with the ends' halves at random {d2+.75*24*n:.2f}, least inertia {.5*np.sqrt(d2):.2f} and {.5*np.sqrt(d2+.75*24*n):.2f}")
