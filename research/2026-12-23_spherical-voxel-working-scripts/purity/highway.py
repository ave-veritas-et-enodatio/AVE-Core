"""Q1665, Q1666, second half of Q1667: a pattern at rest in the common highway itself, the pull of the two speeds on each other, and what a trim leaves.

Local travel time n(r) = 1/speed is the same for light and electron and light sees 377 ohms at every point (eps = mu = n).
Electron: H = n^(-1/2) alpha.p n^(-1/2), top speed of its long waves from the four waves at rest.  Light: long waves run at 1/(n of the whole), from div(n grad) = 0."""
import re, os, sys
import numpy as np
import scipy.fft as sf
from halves import Sponge, SX, SY, SZ

def whole(n, B):
    """the long-wave constant of a medium with local constant n (field solved by conjugate gradients in momentum space), mean of the three axes"""
    N = n.shape[0]; G = np.stack(np.meshgrid(*[sf.fftfreq(N, 1/N)]*3, indexing='ij'), -1) @ B; G2 = (G**2).sum(-1); G2[0, 0, 0] = 1
    div = lambda F: 1j*sum(G[..., i]*sf.fftn(F[i]) for i in range(3)); grad = lambda f: [sf.ifftn(1j*G[..., i]*f).real for i in range(3)]
    out = []
    for x in range(3):
        E = [np.zeros_like(n) for _ in range(3)]; E[x] += 1.
        A = lambda f: -div([n*g for g in grad(f)]); P = lambda f: f/G2
        b = div([n*e for e in E]); b[0, 0, 0] = 0; f = np.zeros_like(b); r = b - A(f); z = P(r); p = z.copy(); rz = np.vdot(r, z).real
        for _ in range(400):
            q = A(p); q[0, 0, 0] = 0; al = rz/np.vdot(p, q).real; f = f + al*p; r = r - al*q; z = P(r); new = np.vdot(r, z).real
            if new < 1e-22*rz + 1e-26: break
            p = z + new/rz*p; rz = new
        out.append((n*(E[x] + grad(f)[x])).mean())
    return np.mean(out), np.ptp(out)

print("a pattern at rest in the common highway (light and electron at the same local speed, 377 ohms everywhere)")
for name in ('K1', 'D'):
    S = Sponge(name, 25); B = 2*np.pi*np.linalg.inv(S.A).T; s = S.sign()
    for kind, f in (('plus and minus voxels', s), ('walls and insides', (1 - 2*s**2 + 0*s))):
        f = f - f.mean(); f = f/np.abs(f).max()
        for eta in (.03, .1, .3):
            n = 1 + eta*f; e = 1/n.mean(); w, sp = whole(n, B); l = 1/w; var = n.var()/n.mean()**2
            # the electron by its own equation: the wave at rest is n^(1/2) times a constant spinor; check that it is one, and read its speed
            psi = np.sqrt(n)[None]*np.array([1, 0])[:, None, None, None]; psi = psi/np.sqrt((np.abs(psi)**2).sum(0).mean())
            inner = psi/np.sqrt(n); flat = np.ptp(inner[0]); v = ((np.abs(psi[0])**2 - np.abs(psi[1])**2)/n).mean()
            print(f"  {name}, {kind}, {eta:.2f}: electron {v:.6f} (mean of 1/speed gives {e:.6f}; its wave at rest exact to {flat:.0e}), light {l:.6f}; light faster by {l/e-1:.3e} = {(l/e-1)/(var/3):.3f} of a third of the mean square")
me = .51099895e6
print("\nallowed: electron slower than light by at most 2 (m/E)^2 (or a photon falls apart into a pair), faster by at most (m/E)^2/2")
for E, w in ((1.1e15, 'Crab, 1.1 PeV light'), (1.42e15, '1.42 PeV light'), (2.3e15, 'Crab, 2.3 PeV electrons')):
    lim = 2*(me/E)**2 if 'light' in w else (me/E)**2/2
    print(f"  {w}: {'slower' if 'light' in w else 'faster'} by {lim:.2e}: rms unevenness of a common highway {np.sqrt(3*lim):.1e}; depths of a mix (0.0153 to 0.0339 m^2) {np.sqrt(lim/.0339):.1e} to {np.sqrt(lim/.0153):.1e}")

al = 1/137.036; print("\npull of the two speeds on each other")
for sname, beat in (('3.5e-29 m', 5.64e21), ('1e-31 m', 1.97e24), ('Planck length', 1.22e28)):
    L = np.log(beat/me); known = sum(q2*np.log(beat/m) for q2, m in ((1, .511e6), (1, .1057e9), (1, 1.777e9), (3*4/9, .5e9), (3/9, .5e9), (3/9, .5e9), (3*4/9, 1.3e9), (3/9, 4.2e9), (3*4/9, 173e9)))
    one = 1 - np.exp(-2*al/np.pi*L); inv0 = 137.036 - 2/(3*np.pi)*known
    # with all known: gap' = -(alpha(l)/(3 pi)) (4 + 2 N(l)) gap; integrate downward
    l = np.linspace(0, L, 4000); en = np.log(beat) - l; a = np.empty_like(l); N = sum(q2*(en > np.log(m)) for q2, m in ((1, .511e6), (1, .1057e9), (1, 1.777e9), (2, .5e9), (3*4/9, 1.3e9), (3/9, 4.2e9), (3*4/9, 173e9)))
    inv = 137.036 - 2/(3*np.pi)*(np.trapezoid(N, l) - np.concatenate([[0], np.cumsum((N[1:]+N[:-1])/2*np.diff(l))])); allk = 1 - np.exp(-np.trapezoid((4 + 2*N)/(3*np.pi*inv), l))
    Nmax = 136.036*1.5*np.pi/L; most = 137.036**((2 + Nmax)/Nmax)
    print(f"  {sname}: {L:.1f} e-folds; one electron closes {100*one:.0f} per cent of the gap, all known charges {100*allk:.0f}; as many kinds as the 137 allows ({Nmax:.0f} electrons' worth, strength 1 at the voxel) a factor {most:.0f}")

print("\nafter a trim: next term in the wave number, E = u k (1 + d (ks)^2), and how much the trim leans on the mix's strength")
hc = 1.97327e-7
for name in ('D', 'K1', 'K2', 'G'):
    T = open(f'out/halves_{name}.txt').read().split('depths: at rest'); ms = [float(x.split()[-1]) for x in T[:-1]]
    for m, block in zip(ms, T[1:]):
        if m not in (.25, 1., 3., 6.): continue
        u = float(re.search(r'u = ([\d.]+)', block)[1]); one = [tuple(map(float, x)) for x in re.findall(r'0\.1: d = ([-+\d.]+).*?0\.3: d = ([-+\d.]+)', block)]
        d = [(b*.09 - a*.01)/.08 for a, b in one]; w = min(d)
        s = np.sqrt(8*(me/1.1e15)**2/abs(w))*hc/1.1e15
        print(f"  {name}, {m:4.2f} depths: d along the edge, the face diagonal, the body diagonal {', '.join(f'{x:+.4f}' for x in d)}; 1.1 PeV light asks for a spacing under {s:.1e} m; a change of the mix's strength by 1 part in {2*(1-u)/u/(2*(me/1.1e15)**2):.0e} moves the electron's top speed by all that is allowed")
