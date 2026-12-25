"""Q1659, second half: how the two new hands mix on the run in the orders D and G.   usage: mixing.py <mix> <depths> [grid]
The four waves nearest nought at wave number k, written in the four at rest (nearest orthogonal frame): the part of their energy that turns one new hand into the other."""
import sys
import numpy as np
from halves import Sponge, Wave, AL, inside

name, m = sys.argv[1], float(sys.argv[2]); S = Sponge(name, int(sys.argv[3]) if len(sys.argv) > 3 else None); S.balanced(m); Y0 = S.V0.reshape(4, 4, -1)
a = [inside(Y0, o) for o in AL]; u = np.sqrt(np.mean([np.trace(x @ x).real/4 for x in a])); X = -1j*a[0] @ a[1] @ a[2]/u**3; X = (X + X.conj().T)/2
print(f"mix {name}, grid {S.N}^3, {m} depths, top speed {u:.4f}")
for tag, n in (('100', (1, 0, 0)), ('110', (1, 1, 0)), ('111', (1, 1, 1)), ('123', (1, 2, 3))):
    n = np.array(n, float)/np.linalg.norm(n); U0 = S.V0.copy(); line = []
    for ks in (.05, .4, .8, 1.2):
        W = Wave(S.A, m*S.sign(), ks*n); e, U, r = W.lowest(4, it=250, tol=1e-10, strict=4, start=U0); U0 = U; Y = U.reshape(4, 4, -1)
        h = np.einsum('iag,jag->ij', Y.conj(), W.H(U).reshape(4, 4, -1)); O = np.einsum('iag,jag->ij', Y0.conj(), Y)      # rows: at rest, columns: on the run
        p, s, q = np.linalg.svd(O); F = p @ q; He = F @ h @ F.conj().T
        mix = (He - X @ He @ X)/2; k0 = sum(n[i]*a[i] for i in range(3))/u; same = (mix @ k0 + k0 @ mix)/2                 # the part that ties waves running the same way; the rest ties forward to backward
        line.append((ks, np.linalg.norm(mix)/np.linalg.norm(He), np.linalg.norm(same)/np.linalg.norm(He), s.min()))
    base = line[0][1]
    print(f"  [{tag}] share of the energy that mixes the new hands: " + "; ".join(f"{k}: {x:.2e} (between waves that run the same way {b:.1e})" for k, x, b, s in line) + f"; power of ks from .4 to .8: {np.log(line[2][1]/line[1][1])/np.log(2):.2f}, .8 to 1.2: {np.log(line[3][1]/line[2][1])/np.log(1.5):.2f}", flush=True)
