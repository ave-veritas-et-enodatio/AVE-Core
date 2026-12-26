"""The trade of two electrons by way of one voxel through which other lines pass. No line was fixed for it: it was looked at after section 8 of the test note, and it decides about the idea.
Electron s on the voxel, electron t beyond port b, m other lines standing at 2m more ports. First way: s out through a, t in from b, t out through c. Second way: s out through c, t in from b, t out through a.
Both end with the same walls lit, but for which electron is where. All states of the voxel's lowest level are kept. For two electrons with like spins, -1: exclude, +1: share.
Use: ht_crowd.py draw make m draws [seed]     ht_crowd.py exact make m part parts     ht_crowd.py why     ht_crowd.py table"""
from ht_common import *
from math import comb
T = {k: Ties(k) for k in 'ABC'}
def leave(make, A, p): return np.einsum('nao,ua->nuo', T[make].one(A, p), wall(make, U[p]))              # through the dark wall at p: (voxel states with p lit, spin beyond p) from (voxel states of A, which hold the electron)
def trade(make, other, a, b, c):
    """the second way backward after the first, between the voxel's states (b and the others lit, spin up) with the electron beyond b up as well, and the two ways' sizes"""
    S = lambda *x: tuple(sorted(other+x)); come = lambda A, p: leave(make, tuple(q for q in A if q != p), p).conj().transpose(2, 1, 0)      # through the lit wall at p, which goes dark: (states of A without p) from (spin beyond p, states of A)
    def way(x, y): return np.einsum('mvk,ktn,nuo->muvot', leave(make, S(x), y), come(S(b, x), b), leave(make, S(b), x))                    # u beyond x, v beyond y
    w1 = way(a, c); w2 = way(c, a).transpose(0, 2, 1, 3, 4); n = w1.shape[3]; e, v = np.linalg.eigh(T[make].spin(S(b))[2]); start = np.kron(v[:, e > .25], np.array([[1.], [0]]))
    w1, w2 = (w.reshape(-1, 2*n)@start for w in (w1, w2)); return w2.conj().T@w1, np.linalg.norm(w1)**2, np.linalg.norm(w2)**2
def load(make, m):
    """all choices of ports if they were run, else the draws: trade, size, number"""
    f = [json.load(open(os.path.join(OUT, x))) for x in sorted(os.listdir(OUT)) if x.startswith('crowd_exact_%s%d' % (make, m))] or [json.load(open(os.path.join(OUT, x))) for x in sorted(os.listdir(OUT)) if x.startswith('crowd_draw_%s%d' % (make, m))]
    t, s, e, n = (sum(r[k] for r in f) for k in ('top', 'size', 'each', 'n')); return t/s, 64*s/n, n, 'all' if 'part' in f[0] else 'draws'
if __name__ == '__main__' and sys.argv[1] == 'draw':
    make, m, n, seed = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]) if len(sys.argv) > 5 else 0; rng = np.random.default_rng([154, ord(make), m, seed]); each = []; top = size = 0; signs = {}
    for _ in range(n):
        p = [int(q) for q in rng.choice(Z, 3+2*m, replace=False)]; X, n1, n2 = trade(make, tuple(p[3:]), *p[:3]); z = (n1+n2)/2; top += np.trace(X).real; size += z; each.append(np.trace(X).real/z if z > 1e-9 else 0.)
        if make == 'A': e = np.linalg.eigvalsh((X+X.conj().T)/2)*64; k = 'minus %d, plus %d, all %d' % ((abs(e+1) < 1e-9).sum(), (abs(e-1) < 1e-9).sum(), len(e)); signs[k] = signs.get(k, 0)+1
    each = np.array(each); print('make %s, %d other lines, %d draws of ports: trade %+.4f, mean of each %+.4f, spread %.3f; keeps apart in %.0f of 100, shares in %.0f; size against an empty voxel %.3f%s' % (
        make, m, n, top/size, each.mean(), each.std(), 100*(each < -.1).mean(), 100*(each > .1).mean(), 64*size/n, '; states of the voxel: %s' % signs if signs else ''), flush=True)
    save('crowd_draw_%s%d_%d' % (make, m, seed), dict(top=top, size=size, each=each.sum(), n=n, spread=each.std(), signs=signs))
elif __name__ == '__main__' and sys.argv[1] == 'exact':
    make, m, part, parts = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); G = [[port([s[i]*u[p[i]] for i in range(3)]) for u in U] for p in itertools.permutations(range(3)) for s in itertools.product((1, -1), repeat=3)]
    kinds = {}                                                                                           # choices that a turn or a mirror of Kelvin's cell, or the swap of a and c, takes into each other count once
    for a, b, c in itertools.permutations(range(Z), 3):
        if a > c or b != min(g[b] for g in G): continue
        H = [g for g in G if g[b] == b]
        for o in itertools.combinations([q for q in range(Z) if q not in (a, b, c)], 2*m):
            k = min(min((g[a], g[c]), (g[c], g[a]))+tuple(sorted(g[q] for q in o)) for g in H); kinds[(b,)+k] = kinds.get((b,)+k, 0)+2*48//len(H)
    top = size = each = 0; n = 0; ks = sorted(kinds)[part::parts]
    for k in ks: X, n1, n2 = trade(make, k[3:], k[1], k[0], k[2]); w = kinds[k]; x = np.trace(X).real; z = (n1+n2)/2; top += w*x; size += w*z; each += w*x/z if z > 1e-9 else 0; n += w
    print('make %s, %d other lines, part %d: %d kinds of choices, %d choices' % (make, m, part, len(ks), n), flush=True); save('crowd_exact_%s%d_%d' % (make, m, part), dict(top=top, size=size, each=each, n=n, part=part))
elif __name__ == '__main__' and sys.argv[1] == 'why':
    rng = np.random.default_rng(1); worst = 0
    for m in (1, 2, 3):                                                                                    # make A: 64 times the trade against S^2 of the other lines' halves alone, less one
        for _ in range(4 if m < 3 else 1):
            p = [int(q) for q in rng.choice(Z, 3+2*m, replace=False)]; o = tuple(p[3:]); A = tuple(sorted(o+(p[1],))); X = trade('A', o, *p[:3])[0]; V = T['A'].st(A); n = len(A)
            S = sum(np.linalg.matrix_power(sum(np.kron(np.kron(np.eye(2**A.index(q)), s/2), np.eye(2**(n-1-A.index(q)))) for q in o), 2) for s in SIG); e, v = np.linalg.eigh(T['A'].spin(A)[2]); W = V@v[:, e > .25]
            worst = max(worst, abs(64*X-(W.conj().T@S@W-np.eye(W.shape[1]))).max())
    print('make A: the trade is -1 where the other lines halves cancel among themselves and +1 where they make a whole unit, to %.0e' % worst); save('crowd_why', dict(worst=worst))
elif __name__ == '__main__':
    cat = [comb(2*k, k)//(k+1) for k in range(9)]; A = [1-2*cat[m]/cat[m+1] for m in range(6)]; B = [load('B', m) for m in range(4)]; out = dict(A=A, B=B)
    print('other lines 0 to 5, make A by hand:', [round(x, 4) for x in A]); print('other lines 0 to 3, make B: trade, size against an empty voxel, choices:', [(round(t, 3), round(s, 3), n, h) for t, s, n, h in B])
    for q in (.02, .04, .1, .15, .2, .27, .35, .4, .5):                                                    # walls lit independently, an even number of the 11 other ports
        w = [comb(11, 2*m)*q**(2*m)*(1-q)**(11-2*m) for m in range(6)]; a = sum(x*y for x, y in zip(w, A))/sum(w); b = sum(x*s*t for x, (t, s, _, _) in zip(w, B+[B[-1]]*2))/sum(x*s for x, (t, s, _, _) in zip(w, B+[B[-1]]*2)); out['%.2f' % q] = (a, b)
        print('%3.0f of 100 walls lit, %.1f of 14: make A %+.2f, make B %+.2f%s' % (100*q, 14*q, a, b, ' (four and five other lines counted as three)' if q > .3 else ''))
    save('crowd_table', out)
