"""How wide may neat rows be if their running law is taken from the densest grid of four like directions (24 links at each place)?  Framings thread, 2026-12-30, by hand, checked by nobody.
Short waves run AHEAD there: pace = 1 + C (k l)^4, l = length of a link, C = (1 - sum u^6)/720 for a plain wave going along u. Light that runs ahead of itself can split into three softer photons.
Rate from arXiv 2611.14028 (eq. 3; their E_LIV means pace = 1 + (E/E_LIV)^2 / 2, so their (E/E_LIV)^10 is (2 x miss)^5):  5e-14 E (E/m)^8 (2 miss)^5.   Hardest light 3.05e15 eV (95 percent) over about 9 kpc.
"""
import numpy as np
hc, me, mp, mpi, lp = 1.973269804e-7, 0.51099895e6, 0.938272e9, 0.13498e9, 1.616255e-35      # eV m, eV, eV, eV, m
E, L = 3.05e15, 9.0*3.0857e19
two = (hc/L/(5e-14*E*(E/me)**8))**0.2; print(f'largest miss of the hardest light: {two/2:.2e}')
print(f'same as a scale: {E/two**0.5:.2e} eV (the paper says 1.73e26)')
pair = 2*me**2/E**2; print(f'a pair out of that light needs a miss of {pair:.2e}, so the three photons bite first')
for u in ((1,0,0),(1,1,0),(1,1,1),'mean'):
    if u == 'mean': c = (1 - 3/7)/720                       # mean of u_x^6 over all directions is 1/7
    else: v = np.array(u)/np.linalg.norm(u); c = (1-(v**6).sum())/720
    if c < 1e-12: print(u, 'no miss at the 4th power'); continue
    l = (two/2/c)**0.25*hc/E; print(f'{str(u):10} C = {c:.2e}: links up to {l:.1e} m, rows {l/2**0.5:.1e} m apart')
# the hardest cosmic ray, 3.2e20 eV: a nucleon whose insides run ahead weighs more than softer pieces and throws off a pion. s = share of the miss that a whole nucleon feels (theirs, by head: 3e-5 if only the glue runs ahead, 5e-4 if quarks do too)
x = np.linspace(.3,.98,6801); c = (1-3/7)/720
for name, p in (('a lone proton', 3.2e20), ('iron, 56 nucleons', 3.2e20/56)):
    need = ((mp**2/x + mpi**2/(1-x) - mp**2)/(1 - x**5 - (1-x)**5)).min()
    for s in (3e-5, 5e-4):
        l = (need/(2*c*s*p**2))**0.25*hc/p; print(f'{name}, share {s:.0e}: links up to {l:.1e} m = {l/lp:.2g} Planck lengths')
# plain grid for comparison: 8 links, light lags with the square, so what bites is an electron that sheds hard light
print('plain grid (cubes_width.py): 2.0e-31 m. Gain by the hardest light:', f'{1.6e-27/2.0e-31:.0f} times')
