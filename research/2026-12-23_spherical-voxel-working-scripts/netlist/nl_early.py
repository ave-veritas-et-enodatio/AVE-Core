"""Q978: nodes of a net that can shift in place and in time, all four directions alike.  Do the books close?
Mirror test: the answer of a shift at one moment to its mirror image at another; a shift in time turns round in the mirror, a shift in place does not.
Only moments apart by at least one beat are used, since a shift in time has a contact part at nought that says nothing."""
import itertools
import numpy as np
E4 = np.eye(4); eight = np.concatenate([E4, -E4]); full = np.concatenate([eight, np.array(list(itertools.product((.5, -.5), repeat=4)))])   # direction 0 is the beat

def answers(net, along, k, Nw=512):
    """C[t][m, n] at fixed wave number k, t in steps of the net's layers"""
    period = 2*np.pi if net is eight else 4*np.pi; step = 2*np.pi/period; w = np.arange(Nw)*period/Nw + period/Nw/2; p = np.c_[w, np.tile(k, (Nw, 1))]; c = 1 - np.cos(p @ net.T)
    if along: u = net/np.linalg.norm(net, axis=1)[:, None]; D = np.einsum('wq,qm,qn->wmn', c, u, u)
    else: D = c.sum(1)[:, None, None]*np.eye(4)
    C = np.linalg.inv(D); n = np.arange(0, 9); return np.einsum('wt,wmn->tmn', np.exp(1j*np.outer(w, n*step)), C)/Nw, step

def mirror(C, step, parts, first):
    """smallest over largest value of the mirrored table for the given parts, moments first, first+1, ..."""
    s = np.array([-1., 1, 1, 1]); T = [t for t in range(first, 5)]; B = parts; M = np.block([[(s[:, None]*C[a+b])[:, :] for b in T] for a in T]); P = np.kron(np.eye(len(T)), B); M = P.T @ M @ P; M = (M + M.conj().T)/2; e = np.linalg.eigvalsh(M); return e[0]/np.abs(e).max()

if __name__ == '__main__':
    g = np.array([.3, .9, 1.6, 2.3, 3.0]); K = [np.array(q) for q in itertools.product(g, repeat=3)] + [np.array([.05, 0, 0]), np.array([.03, .04, .02])]
    print("share of wave numbers at which the books do not close, of", len(K))
    for name, net, along in (("8 neighbors, simple springs", eight, False), ("24 neighbors, simple springs", full, False), ("24 neighbors, springs along the wires", full, True)):
        r = dict(early=[], across=[], length=[], places=[], all=[]); sign = []
        for k in K:
            C, step = answers(net, along, k, 512 if np.linalg.norm(k) > .3 else 16384); u = k/np.linalg.norm(k); f = 1; A = np.linalg.svd(u[None])[2][1:]
            r['early'].append(mirror(C, step, np.array([[1., 0, 0, 0]]).T, f)); r['length'].append(mirror(C, step, np.r_[0, u][:, None], f)); r['across'].append(mirror(C, step, np.c_[np.zeros(2), A].T, f)); r['places'].append(mirror(C, step, np.vstack([np.zeros(3), np.eye(3)]), f)); r['all'].append(mirror(C, step, np.eye(4), f))
            lag = np.arange(1, 9) if net is eight else np.arange(2, 9); sign.append(bool((C[lag, 0, 0].real > 0).all()))
        bad = lambda v: f"{100*np.mean(np.array(v) < -1e-9):.0f}% (worst {min(v):+.2g})"
        print(f"   {name:40s} early and late {bad(r['early'])}; places, sideways {bad(r['across'])}; places, lengthwise {bad(r['length'])}; all places together {bad(r['places'])}\n{'':44s}early and late: the answer after one beat or more has the wrong sign everywhere: {all(sign)}")
    # second way, long waves in closed form for a round medium: lengthwise places turn over at k t = 2/alpha - 1, alpha = 2/3 for springs along wires
    k = np.array([.02, .013, .01]); kk = np.linalg.norm(k); u = k/kk; Nw = 8192*4
    p = 4*np.pi; ww = np.arange(Nw)*p/Nw + p/Nw/2; P = np.c_[ww, np.tile(k, (Nw, 1))]; c = 1 - np.cos(P @ full.T); un = full/np.linalg.norm(full, axis=1)[:, None]; Cw = np.linalg.inv(np.einsum('wq,qm,qn->wmn', c, un, un)); t = np.arange(0, 401)/2.
    L = np.einsum('wt,w->t', np.exp(1j*np.outer(ww, t)), np.einsum('m,wmn,n->w', np.r_[0, u], Cw, np.r_[0, u])).real/Nw; z = t[np.flatnonzero(L < 0)[0]]*kk; print(f"\nlong lengthwise waves of places, springs along the wires: the answer turns over at k t = {z:.2f}; by hand 2/alpha - 1 = 2 for a round medium")
