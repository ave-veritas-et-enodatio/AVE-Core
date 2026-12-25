"""Q1637, Q1638: Grant's plus and minus displacement as what makes a voxel plus or minus.

The four-port net with a second hop that turns the spin (Fu, Kane and Mele, 2007).  One half of the voxels is slid against the
other by u; a contact that gets shorter hops more: t_i = t (1 - b (|d_i + u|/|d| - 1)).  Cube side 1, contact length sqrt(3)/4.
parts: weights | cost | walls"""
import sys, itertools
import numpy as np
D = np.array([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)])/4; d0 = np.sqrt(3)/4; T = 1.0; LS = 0.15; BB = 3.0
SIG = np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]], complex)
X = 2*np.pi*np.eye(3)
hop = lambda u: T*(1 - BB*(np.linalg.norm(D + u, axis=1)/d0 - 1))
SO = [(D[i]-D[j], 8*LS*np.cross(D[i], -D[j])) for i in range(4) for j in range(4) if i != j]   # A to A by way of B; B to B has the other sign
def H(k, u):
    """k: (n,3)"""
    f = (hop(u)[None]*np.exp(1j*k @ D.T)).sum(1); h = np.zeros((len(k), 4, 4), complex)
    g = sum(np.exp(1j*k @ r)[:,None]*(1j*c)[None] for r, c in SO)             # three numbers per k, real
    s = np.einsum('ka,abc->kbc', g, SIG)
    h[:,:2,:2] = s; h[:,2:,2:] = -s; h[:,0,2] = h[:,1,3] = f; h[:,2,0] = h[:,3,1] = f.conj(); return h
def index(u):
    """strong index after Fu and Kane: the product of the signs of the contact sum at the eight still points of the zone"""
    B = 2*np.pi*np.array([(-1,1,1),(1,-1,1),(1,1,-1)]); p = 1.
    for n in itertools.product((0,1), repeat=3):
        k = np.array(n) @ B/2; z = (hop(u)*np.exp(1j*(D - D[0]) @ k)).sum(); p *= np.sign(z.real)
    return 'other' if p < 0 else 'one'

if __name__ == '__main__':
    part = sys.argv[1]
    if part == 'weights':
        print("weights of the three waves at rest (half the gap at X_x, X_y, X_z), in units of t; slide in parts of the contact length")
        for v in ((0,0,0),(0,0,.05),(0,0,-.05),(.02,.03,.05),(.02,.03,-.05),(-.02,-.03,.05),(.1,.1,.1),(-.1,-.1,-.1)):
            u = np.array(v)*d0; m = [np.linalg.eigvalsh(H(X[[i]], u))[0,2] for i in range(3)]
            sg = [np.sign((hop(u)*np.exp(1j*X[i] @ D.T)).sum().imag) + 0. for i in range(3)]
            lin = np.abs(T*BB*4/np.sqrt(3)*np.array(v))
            print(f"  u = {str(v):20s} weights {np.round(m,4)} signs {[float(q) for q in sg]}  in step with u: {np.round(lin,4)}  strong index: {index(u) if all(np.abs(v)) else 'a wave without weight in the body'}")
        k = X[2][None] + 1e-3*np.array([(1,0,0),(0,1,0),(0,0,1)]); print("  speeds at X_z along x, y, z (cube sides x t):", np.round([np.linalg.eigvalsh(H(k[[i]], np.zeros(3)))[0,2]/1e-3 for i in range(3)],3))
    if part == 'cost':
        n = 36; g = np.arange(n)/n; F = np.stack(np.meshgrid(g,g,g, indexing='ij'),-1).reshape(-1,3); K = F @ (2*np.pi*np.array([(-1,1,1),(1,-1,1),(1,1,-1)]))
        E = lambda u: sum(np.linalg.eigvalsh(H(K[i:i+4000], u))[:,:2].sum() for i in range(0,len(K),4000))/len(K)
        print("cost of the filled levels for a slide and its opposite, in units of t a pair of voxels")
        for name, e in (('along a cube edge (0,0,1)', (0,0,1)), ('along a port (1,1,1)', (1,1,1)), ('along (1,1,0)', (1,1,0)), ('(.4,.6,1)', (.4,.6,1))):
            e = np.array(e)/np.linalg.norm(e); r = []
            for s in (.05, .1, .2): r.append((s, E(s*d0*e), E(-s*d0*e)))
            print(f"  {name}: " + "; ".join(f"slide {s}: {a:+.6f} and {b:+.6f}, apart by {a-b:+.2e}" for s,a,b in r) + (f"; doubling the slide multiplies the difference by {(r[1][1]-r[1][2])/(r[0][1]-r[0][2]):.2f} and {(r[2][1]-r[2][2])/(r[1][1]-r[1][2]):.2f}" if abs(r[2][1]-r[2][2]) > 1e-9 else ""))
        u = np.array((.4,.6,1.))/np.linalg.norm((.4,.6,1.))*.1*d0
        print("  a slide with three unlike parts, every choice of signs: " + "; ".join(f"{s}: {E(u*np.array(s)):+.7f} index {index(u*np.array(s))}" for s in itertools.product((1,-1), repeat=3)))
    if part == 'walls':
        Lz = 28                                                             # cube sides along z; flips at 7 and 21
        a1, a2 = np.array((.5,.5,0)), np.array((.5,-.5,0))
        A = [np.array((0,0,z)) for z in range(Lz)] + [np.array((.5,0,z+.5)) for z in range(Lz)]
        nA = len(A); pos = np.array(A)
        def slab(kp, up, um):
            h = np.zeros((4*nA, 4*nA), complex)                             # A up, A down, B up, B down for each cell
            prof = lambda z: up if 7 <= z % Lz < 21 else um
            def find(r):
                for j, p in enumerate(pos):
                    q = r - p; q[2] -= Lz*np.round(q[2]/Lz)
                    if abs(q[2]) < 1e-6:
                        c = np.linalg.solve(np.array([[.5,.5],[.5,-.5]]).T, q[:2])
                        if np.all(np.abs(c - np.round(c)) < 1e-6): return j
            for i, p in enumerate(pos):
                for d, tt in zip(D, range(4)):                               # B site that belongs to A site j sits at pos[j] + D[0]
                    j = find(p + d - D[0]); v = hop(prof(p[2] + d[2]/2))[tt]*np.exp(1j*kp @ d)
                    for s in (0,1): h[4*i+s, 4*j+2+s] += v; h[4*j+2+s, 4*i+s] += np.conj(v)
                for r, c in SO:
                    j = find(p + r); s = np.einsum('a,abc->bc', 1j*c, SIG)*np.exp(1j*kp @ r)
                    h[4*i:4*i+2, 4*j:4*j+2] += s; h[4*i+2:4*i+4, 4*j+2:4*j+4] -= s
            assert np.abs(h - h.conj().T).max() < 1e-10
            return h
        pts = {'middle of the zone (X_z lies here)': np.zeros(3), 'corner (X_x and X_y lie here)': X[0]}
        print("a slab with two flips of the slide: levels next to zero, in t; a two-part wave shows as 2 levels at zero a wall, so 4 in all")
        e = .25*d0
        for name, up, um in (('one sign flips, u along the cube edge z: (0,0,+) to (0,0,-)', (0,0,e), (0,0,-e)),
                             ('one sign flips: (+,+,+) to (+,+,-)', (e,e,e), (e,e,-e)),
                             ('two signs flip: (+,+,+) to (-,-,+)', (e,e,e), (-e,-e,e)),
                             ('two signs flip: (+,+,+) to (+,-,-)', (e,e,e), (e,-e,-e)),
                             ('three signs flip: (+,+,+) to (-,-,-)', (e,e,e), (-e,-e,-e)),
                             ('none', (e,e,e), (e,e,e))):
            out = []
            for pn, kp in pts.items():
                w = np.linalg.eigvalsh(slab(kp, np.array(up), np.array(um))); w = np.sort(np.abs(w)); out.append(f"{pn}: {np.round(w[:10],4)}")
            print(f"  {name}\n      " + "\n      ".join(out), flush=True)
