"""The densest grid of four like directions (24 links at each place) as neat rows' running law: does every wave have one real beat, and does energy stay?
By hand and by computer (framings thread, 2026-12-30, 20:00 UTC), checked by nobody. Free waves only, ohms alike on all links, one step in time as long as one row.
A place at whole (t,x,y,z) with an even sum; links to (+-1,+-1,0,0) in any two of the four directions.
Law: sum over 24 links of (value here - value there) = 0.  For a wave with angles a,b,c per row and a fade E per step:
   12 - 2*[cosh E (A+B+C) + AB + AC + BC] = 0,   A = cos a ...   so   cosh E = (6 - AB - AC - BC)/(A+B+C)
"""
import numpy as np
rng = np.random.default_rng(7)
k = rng.uniform(-np.pi, np.pi, (4_000_000, 3)); A, B, C = np.cos(k).T
e1, e2 = A+B+C, A*B+A*C+B*C
r = (6-e2)/np.abs(e1)
print('smallest cosh E over 4 million waves:', f'{r.min():.9f}', '(under 1 would be a wave without a real beat)')
# a negative sum e1 means the same wave seen half a turn off in every direction, because the grid has only even places: angles + pi, fade with a flip each step
a = np.array([[0.4,0.1,-0.2]]); b = a+np.pi
f = lambda q: (6-(np.cos(q[:,0])*np.cos(q[:,1])+np.cos(q[:,0])*np.cos(q[:,2])+np.cos(q[:,1])*np.cos(q[:,2])))/np.cos(q).sum(1)
print('same wave seen half a turn off:', f(a)[0], f(b)[0])
print('beat over wave number, less 1 (light on the densest grid, and on the plain one):')
for q in (0.6, 0.3, 0.15, 0.075):
    row = []
    for d in ((1,0,0),(1,1,0),(1,1,1)):
        p = q*np.array(d)/np.linalg.norm(d)
        E = np.arccosh(f(p[None])[0]); P = 2*np.arcsinh(np.sqrt((np.sin(p/2)**2).sum()))
        row.append(f'{E/q-1:+.2e} | {P/q-1:+.2e}')
    print(f'{q:6}', '   '.join(row))
# mirror test: a mirror through the places of one step (t = 0). links reach one step at most, so none jumps over it. A mirror halfway between steps is crossed by links to strangers.
L = [(s,u*(j==0),u*(j==1),u*(j==2)) for s in (-1,1) for j in range(3) for u in (-1,1)] + [(0,)+tuple(v) for v in ((1,1,0),(1,-1,0),(-1,1,0),(-1,-1,0),(1,0,1),(1,0,-1),(-1,0,1),(-1,0,-1),(0,1,1),(0,1,-1),(0,-1,1),(0,-1,-1))]
print('links:', len(L), ' longest reach in time:', max(abs(l[0]) for l in L), 'step  -> none jumps over a mirror laid through the places of one step')
# VOID since 20:13 UTC: light runs AHEAD here, so the test below (light that lags) is the wrong one. See dense_width.py.
# widest link by the Crab's hardest light: light behind electrons is what counts there (what's left at the wave's own size), limit 1.1e-19 for 1.1e15 eV waves as in step_like_space.py
hc = 1.973269804e-7
p = 0.05*np.array([1,0,0.]); c4 = max(abs(np.arccosh(f((0.1*np.array(d)/np.linalg.norm(d))[None])[0])/0.1-1)/0.1**4 for d in ((1,0,0),(1,1,0),(1,1,1)))
print('share of the 4th power, largest of three directions:', f'{c4:.4f}')
for lim, E in ((1.1e-19,1.1e15),(4.2e-19,1.12e15)):
    a = (lim/c4)**0.25*hc/E; print(f'limit {lim:.1e} at {E:.2e} eV: rows up to {a:.1e} m apart, links up to {a*2**0.5:.1e} m long')
