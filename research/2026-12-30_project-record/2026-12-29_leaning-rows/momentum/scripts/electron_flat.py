# How far do electrons miss light's pace on rows whose beat goes flat instead of ending? Second order in the charge, a weightless electron, by closed
# formulas and one sum over the zone. Nothing stepped in time. alpha is taken as measured, nothing of it comes out.
# The pull at a distance (Coulomb):  dv = +alpha/(6 pi^2) * sum d3q  V(q) q^2 / q^3         (V in units where smooth space has 1/q^2)
# Light's own waves:                dv = -alpha/(2 pi^2) * sum d3q (1 + n.u/3)/(w D^2),    D = w + e, e = the electron's beat at turn q, u = its slope, n = q/|q|
# For w = e = q and V = 1/q^2 the two cancel shell by shell. What's left then is alpha/(6 pi) from long waves (electron_pace.py). It stays in every line below.
import numpy as np
al=1/137.036; base=al/(6*np.pi)
def grid(n):
    g=(np.arange(n)+0.5)*np.pi/n; return np.meshgrid(g,g,g,indexing='ij'), (2*np.pi/ (2*n))**3*8
def slope(f,Q,h=1e-4):   # n.u
    q=np.sqrt(sum(x*x for x in Q)); lam=1+h/q; return (f([x*lam for x in Q])-f([x*(2-lam) for x in Q]))/(2*h)
def dv(w,e,V,n=160):
    Q,vol=grid(n); q=np.sqrt(sum(x*x for x in Q)); W=w(Q); EE=e(Q); u=slope(e,Q)
    return base+vol*np.sum(al/(6*np.pi**2)*V(Q)/q-al/(2*np.pi**2)*(1+u/3)/(W*(W+EE)**2))
absq=lambda Q:np.sqrt(sum(x*x for x in Q)); near=lambda Q:2*np.sqrt(sum(np.sin(x/2)**2 for x in Q))
def flat(top): return lambda Q:np.minimum(absq(Q),top)
def fast(a=2.2,top=6.0):
    f=lambda Q:np.minimum(np.sqrt(sum((x*np.sqrt(1+(x/a)**6))**2 for x in Q)),top); return f
print('check: straight beats to the edge of the zone, V=1/q^2:',f'{dv(absq,absq,lambda Q:1/absq(Q)**2):.3e}','against',f'{base:.3e}')
print('light goes flat at | the pull at a distance | electrons straight | electrons flat at the same beat')
lo,hi=1,-1
for top in (1.6,2.1,2.6,3.0):
    for name,V in (('1/q^2 (as in smooth space)',lambda Q:1/absq(Q)**2),('1/beat^2 (flat, too)',lambda Q,top=top:1/flat(top)(Q)**2),('as on nearest neighbors',lambda Q:1/near(Q)**2)):
        a=dv(flat(top),absq,V); b=dv(flat(top),flat(top),V); lo=min(lo,a,b); hi=max(hi,a,b)
        print(f'   {top} | {name:28s} | {a:+.1e} | {b:+.1e}')
print('light and electrons outrun light first (sixth power, rule 3) and go flat at 6:')
for name,V in (('1/q^2',lambda Q:1/absq(Q)**2),('1/beat^2',lambda Q:1/fast()(Q)**2),('as on nearest neighbors',lambda Q:1/near(Q)**2)):
    a=dv(fast(),fast(),V); lo=min(lo,a); hi=max(hi,a); print(f'   {name:28s} | {a:+.1e}')
print('for comparison, light and electrons both tied to nearest neighbors:',f'{dv(near,near,lambda Q:1/near(Q)**2):+.1e}')
print(f'range over all lines: {lo:+.1e} to {hi:+.1e}; grid halved, first line: {dv(flat(1.6),absq,lambda Q:1/absq(Q)**2,80):+.3e} against {dv(flat(1.6),absq,lambda Q:1/absq(Q)**2,160):+.3e}')
m=0.511e6
print('what is measured: electrons faster: light of 1.1e15 eV from the Crab takes electrons at least that hard, they mustn\'t give off light: gap <',f'{0.5*(m/1.1e15)**2:.1e}')
print('                  electrons slower: light of 3.7e15 eV mustn\'t fall apart into pairs: gap <',f'{2*(m/3.7e15)**2:.1e}')
for g in (hi,lo): 
    lim=0.5*(m/1.1e15)**2 if g>0 else 2*(m/3.7e15)**2
    thr=m/np.sqrt(2*abs(g)) if g>0 else 2*m/np.sqrt(2*abs(g))
    print(f'   a gap of {g:+.1e}: {np.log10(abs(g)/lim):.1f} digits; shows above {thr:.1e} eV')
print(f'   a gap of {base:+.1e}: {np.log10(base/(0.5*(m/1.1e15)**2)):.1f} digits')
