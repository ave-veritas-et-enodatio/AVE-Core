"""The shortest reason, and it holds for lines with a direction too: an electron passes a dark voxel, in at wall q and out at wall p, in two ways. First way: it goes in, then out. Second way: the voxel sends an electron out
through p first and keeps the positron, and the electron that comes in at q ends that. If ends exclude, the second way counts with the opposite sign from ends that share.
With ordinary halves a crossing brings its two halves and looks at nothing else. With one wall lit there is nothing in the voxel to pull on, so the order of the two crossings can not matter: the sign is that of ends that
share, for any ties at walls (steps and pairs may have ties of their own) and any pull in the voxel. Checked with ties drawn at random against ends that share and ends that exclude, set up by hand.
And no choice of ties for the pairs hides it: it would take turns A_p with A_p A_q^+ = -1 for every two of the walls, and with three walls the first equals the third.
One way out, and it is too small: walls that let only one of the positron's two states through, each another one, v_p. It takes v_p^+ v_q = -w_p^+ w_q for all p, q that differ. Then V^+V + W^+W has entries on its diagonal
only, and each of the two has rank two at the most, so there are four such walls at the most. For four walls (one spin state along each of four even directions) it can be done.
Use: ht_dark.py"""
from ht_common import *
turn = lambda q: q[0]*np.eye(2)+1j*dot(q[1:])                                                               # a turn of a half unit, from four numbers of length one
def halves(Hp, Hq, Xp, Xq, K):
    """spin beyond p from spin beyond q. H: how a step hands on the half at a wall, X: how a pair is made there, K: the voxel's one state with halves at q (first) and p"""
    W = lambda M: M@EPS/np.sqrt(2)                                                                         # the two halves of a crossing, first index inside the voxel, second beyond (a step out, or a pair)
    into = lambda M: M                                                                                      # a step in: the half at q has the spin that came, turned by the wall
    first = np.einsum('qp,pu,qs->us', K.conj(), W(Hp), into(Hq))
    pair = np.einsum('qp,pu->uq', K.conj(), W(Xp)); second = pair@into(Xq); return first, second           # the pair at p is made first; its half waits in the voxel until the one at q comes: the same sum, in the other order
def ends(Hp, Hq, Xp, Xq, exclude):
    """the same two ways for ends set up by hand: eight places (beyond p, beyond q, electron on the voxel, positron on the voxel; two spins each). Steps e+(beyond p) H e(voxel), pairs e+(beyond p) X eps p+(voxel)"""
    n = 8; a = []
    for j in range(n):
        m = np.eye(1)
        for k in range(n): m = np.kron(m, np.array([[0, 1.], [0, 0]]) if k == j else (np.diag([1., -1]) if exclude and k < j else np.eye(2)))
        a.append(sp.csr_matrix(m))
    P, Q, E, B = a[:2], a[2:4], a[4:6], a[6:8]; s2 = range(2)
    if not exclude: pass                                                                                    # ends that share: at most one of a kind is ever at a place here, so ordinary counting is enough
    step = lambda F, M: sum(M[i, j]*F[i].T@E[j] for i in s2 for j in s2)
    make = lambda F, M: sum((M@EPS)[i, j]*F[i].T@B[j].T for i in s2 for j in s2)                          # a pair: electron beyond, positron on the voxel
    no = np.zeros(2**n); no[0] = 1; out = [np.zeros((2, 2), complex) for _ in s2]
    for s in s2:
        start = Q[s].T@no; first = step(P, Hp)@(step(Q, Hq).conj().T@start); second = make(Q, Xq).conj().T@(make(P, Xp)@start)
        for u in s2: end = P[u].T@no; out[0][u, s] = end@first; out[1][u, s] = end@second
    return out
def one_state(n=4):
    """four walls that let one spin state each through, along four even directions, and the four states that give the opposite sign for every two of them; how far off that is, and the rank that n walls would need"""
    d = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])/np.sqrt(3); V = np.array([np.linalg.eigh(dot(x))[1][:, 1] for x in d]).T/np.sqrt(2)
    u, _, vh = np.linalg.svd(V); W = vh[2:]; both = V.conj().T@V+W.conj().T@W; return abs(both-np.diag(np.diag(both))).max(), abs(V.conj().T@V-np.diag(np.diag(V.conj().T@V))).max()
if __name__ == '__main__':
    rng = np.random.default_rng(1540); worst = 0; signs = {True: [], False: []}; same = 0
    for _ in range(500):
        q = rng.normal(size=(5, 4)); q /= np.linalg.norm(q, axis=1)[:, None]; Hp, Hq, Xp, Xq, V = (turn(x) for x in q); K = (V@EPS/np.sqrt(2)); f, s = halves(Hp, Hq, Hp, Hq, K); same = max(same, abs(f-s).max())
        for ex in (True, False):
            f, s = ends(Hp, Hq, Xp, Xq, ex); worst = max(worst, abs(f-Hp@Hq.conj().T).max(), abs(s-(-1 if ex else 1)*Xp@Xq.conj().T).max())
    print('ordinary halves, any ties, 500 draws: the two orders of crossing a dark voxel differ by %.0e at most' % same)
    print('ends set up by hand: the way with the pair counts Xp Xq+ if they share and minus that if they exclude, to %.0e' % worst)
    off, size = one_state(); print('four walls that let one spin state through each: ends that share can take the sign of ends that exclude, to %.0e of %.2f; five or more walls can not (rank)' % (off, size))
    save('dark', dict(same=same, worst=worst, one_state=off))
