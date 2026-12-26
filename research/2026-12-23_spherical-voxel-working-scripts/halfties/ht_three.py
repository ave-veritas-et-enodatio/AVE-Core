"""Three lit walls are enough: no way to pull on the halves in a voxel, near, far, firm or soft, makes every trade of two electrons count minus.
Two halves that cancel, [xy], change sign with their places. With three halves on a voxel, x[yz]+y[zx]+z[xy] = 0 whatever the spins (an identity). The three trades through such a voxel are minus the three products of
these, two at a time, seen by the voxel's own state; so they add up to half the sum of the squares, which is never below nought: at least one of them is a plus.
Checked here with every voxel state drawn at random, with several states at once, with a soft voxel (any positive weight on its states), and for makes A and B at all choices of three ports. By hand first, no line fixed.
Turned ties are no way out: with two lit walls the trade is -cos(angle), angle: how far a half is turned that goes round the three pairs. It is -1 for every three ports only if nothing turns, which are plain ties
with other axes at each port, and those fail as above.
Use: ht_three.py"""
from ht_common import *
def go(one, M, A, p, out):
    """one electron leaves through the wall at p (out) or comes in: (new states, spin beyond p, old states). A dark wall lights, a lit one goes dark. M: weight on the voxel's states with three halves"""
    B = tuple(sorted(set(A) ^ {p})); half = lambda S: M if len(S) == 3 else np.eye(1 if len(S) != 1 else 2)
    if out: E = np.einsum('nao,ua->nuo', one(A, p), EPS/np.sqrt(2)) if p not in A else one(B, p).conj().transpose(2, 1, 0)
    else: E = one(A, p) if p not in A else np.einsum('nao,ua->nuo', one(B, p), EPS/np.sqrt(2)).conj().transpose(2, 1, 0)
    return np.tensordot(half(B), E, 1)
def trade(one, M, A, a, b, c):
    """first way: s out through a, t in through b, t out through c. Second: s out through c, t in through b, t out through a. Two like spins, both up (the states of one half are sorted down, up); (overlap, size, size)"""
    f = lambda S, *q: tuple(sorted(set(S) ^ set(q)))
    def way(x, y): return np.einsum('mvk,ktn,nuo->muvot', go(one, M, f(A, x, b), y, True), go(one, M, f(A, x), b, False), go(one, M, A, x, True))
    w1 = way(a, c); w2 = way(c, a).transpose(0, 2, 1, 3, 4)
    v = w1[:, 0, 0, 1, 0], w2[:, 0, 0, 1, 0]; return np.vdot(v[1], v[0]).real, np.vdot(v[0], v[0]).real, np.vdot(v[1], v[1]).real
class Any:
    """a voxel that keeps all eight states of three halves; the weight M says what it makes of them"""
    def __init__(s): s.T = Ties('A'); s.k = {}
    def __call__(s, A, p):
        if (A, p) not in s.k:
            if len(A) < 2: M = s.T.one(A, p)
            else:
                B = tuple(sorted(A+(p,))); V = s.T.st(A).reshape(2, 2, 1); j = B.index(p); M = np.zeros((2, 2, 2, 2, 1), complex)
                for a in (0, 1): M[(slice(None),)*j+(a,)+(slice(None),)*(2-j)+(a,)] = V
                M = M.reshape(8, 2, 1)
            s.k[A, p] = M
        return s.k[A, p]
if __name__ == '__main__':
    one = Any(); rng = np.random.default_rng(154); x, y, z = 0, 4, 9; doublets = Ties('A').st((x, y, z)); out = {}
    spin = [sum(np.kron(np.kron(np.eye(2**j), s/2), np.eye(2**(2-j))) for j in range(3)) for s in SIG]; up = np.linalg.eigh(doublets.conj().T@spin[2]@doublets)[1]; D = doublets@up      # first two columns point down, last two up
    flip = (spin[0]-1j*spin[1]).real; low = flip@D[:, 2:]; low = low/np.linalg.norm(low, axis=0); W = [D[:, 2:], low]      # the same two families, up and down
    def weight(M2): return sum(w@M2@w.conj().T for w in W)
    def three(M):
        """the three trades with three lit walls on the way: s on the voxel by one of the walls, t from beyond another; and the plain one, with never more than two lit"""
        r = [trade(one, M, (p,), q, b, p) for p, q, b in ((y, x, z), (z, y, x), (x, z, y))]; return r, trade(one, M, (z,), x, z, y)
    worst = 0; plus = 0; N = 2000; most = 1
    for k in range(N):
        g = rng.normal(size=(2, 2))+1j*rng.normal(size=(2, 2))*(k % 2); kind = k % 4
        if kind < 2: v = g[:, :1]/np.linalg.norm(g[:, 0]); M2 = v@v.conj().T                               # one level: a single state, real or not
        else: M2 = g@g.conj().T                                                                             # a soft voxel: any positive weight
        r, plain = three(weight(M2)); s = sum(t[0] for t in r); hand = np.trace(M2).real*1.5/2/4; worst = max(worst, abs(s-hand)); plus += any(t[0] > 0 for t in r); most = min(most, s)
        assert abs(plain[0]/plain[1]+1) < 1e-12
    print('any voxel state at all, %d draws: the three trades add up to half the sum of the squares to %.0e, least sum %+.4f; at least one of the three is a plus in %d' % (N, worst, most, plus))
    out['any'] = dict(draws=N, worst=worst, least=most, plus=plus)
    worst = 0; seen = []
    for k in range(N):                                                                                     # any pair states that both ways of the electron's spin see alike: a turn, times the cancelled pair
        q = rng.normal(size=(3, 4)); q /= np.linalg.norm(q, axis=1)[:, None]; K = {}
        for (a, b), (t, *v) in zip(((0, 1), (1, 2), (2, 0)), q): K[a, b] = (t*np.eye(2)+1j*dot(v))@EPS/np.sqrt(2); K[b, a] = K[a, b].T
        m = {ab: EPS/np.sqrt(2)@K[ab].conj().T for ab in K}                                               # the electron stood with its half at the first port and leaves by the second
        s_, t_ = m[1, 0], m[0, 2]@m[0, 1].conj().T; u_, v_ = m[1, 2], m[2, 0]@m[2, 1].conj().T; both = 2*np.trace(s_@u_.conj().T@t_@v_.conj().T).real/(np.linalg.norm(s_)*np.linalg.norm(t_))**2
        G = 8*m[2, 0]@m[1, 2]@m[0, 1]; worst = max(worst, abs(both+np.trace(G@G).real/2)); seen.append(both)
    print('two lit walls, any turned ties, %d draws: the trade is -cos(angle turned on the way round) to %.0e; seen from %+.3f to %+.3f' % (N, worst, min(seen), max(seen))); out['turned'] = dict(worst=worst, least=min(seen), most=max(seen))
    for make in 'AB':
        T = Ties(make); n = [0, 0, 0, 0]; low2 = []
        for q in itertools.combinations(range(Z), 3):
            M = np.eye(T.dim(q)); val = [trade(T.one, M, (p,), a, b, p) for p, a, b in ((q[1], q[0], q[2]), (q[2], q[1], q[0]), (q[0], q[2], q[1]))]; rel = [2*t[0]/(t[1]+t[2]) for t in val]; n[sum(v > 1e-9 for v in rel)] += 1; low2 += rel
        print('make %s, all 364 choices of three ports: %d have none, %d one, %d two, %d three pluses among the three trades; each between %+.3f and %+.3f, mean %+.3f' % (make, *n, min(low2), max(low2), np.mean(low2))); out[make] = dict(pluses=n, least=min(low2), most=max(low2), mean=float(np.mean(low2)))
    save('three', out)
