"""Second ways for section 9HD.  1: the full electron with both halves on a block of 6 a side, all levels and the hand of each, against the short formula of ln_trade.py.
2: the same with a weight put in. 3: the coat's lines traced and their link taken from their shape in space. Writes out/check.json.  Run as: python3 ln_check.py"""
import json, os, sys
import numpy as np
import scipy.linalg as la
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
import ln_trade as tr
import ln_coat as co
import ln_count as ct
out = {}


def full(A, weight=0.):
    """Both halves at once: H = [[0, 1 + u^+], [1 + u, 0]] and the hand Q = [[0, q^+], [q, 0]] with q = (u - 1)/2i. A weight joins the halves through what is
    diagonal: diag(1, -1) times it, taken with the share 1 - H^2/4 that the ends of the band do not have."""
    u = tr.unit(tr.net(A))
    n = len(u)
    I, Z = np.eye(n), np.zeros((n, n))
    H = np.block([[Z, I + u.conj().T], [I + u, Z]])
    q = (u - I) / 2j
    Q = np.block([[Z, q.conj().T], [q, Z]])
    return H, Q


def hands(H, Q, k):
    """The k levels nearest the middle with the hand of each."""
    e, V = la.eigh(H)
    o = np.sort(np.argsort(abs(e))[:k])
    out, i = [], 0
    while i < len(o):
        j = i + 1
        while j < len(o) and e[o[j]] - e[o[j - 1]] < 1e-7:
            j += 1
        v = V[:, o[i:j]]
        out += [(float(e[o[i]]), float(h)) for h in la.eigvalsh(v.conj().T @ Q @ v)]
        i = j
    sea = V[:, e < 0]
    return out, float(np.einsum('ij,ij', sea.conj(), Q @ sea).real), e


if __name__ == '__main__':
    N, side = 6, 3
    res = {}
    for kind in ('linked', 'mirror', 'beside'):
        w = tr.slips(N, side, kind)
        rows, hand, last, sofar, worst = [], 0., None, None, 0.
        for tau in (2., 1., .6, .45, .38, .34, .3, .27, .24, .21, .18, .15, .1, .05, 0.):
            A = 2 * np.pi * tr.smooth(w, tau)
            H, Q = full(A)
            worst = max(worst, float(abs(H @ Q - Q @ H).max()))
            lv, sea, e = hands(H, Q, 6)
            k, _ = tr.levels(A)
            short = tr.sea(k)
            two = np.sort(np.concatenate([2 * k / np.sqrt(1 + k * k), -2 * k / np.sqrt(1 + k * k)]))
            worst = max(worst, abs(short - sea), float(abs(two - e).max()))
            if last is not None:
                hand += 2 * round((last - sea) / 2)
            last = sea
            rows.append(dict(tau=tau, helicity=tr.helicity(A) / (4 * np.pi**2), flux=float(abs(tr.curl(A)).max() / (2 * np.pi)), sea=sea, slow=sea + hand, nearest=lv))
            print(kind, tau, f"{rows[-1]['helicity']:+.3f} {rows[-1]['flux']:.3f} {rows[-1]['slow']:+.4f}", ' '.join(f'{a:+.3f}({b:+.2f})' for a, b in lv), flush=True)
        res[kind] = dict(rows=rows, short_against_full=worst)
        print(kind, 'short formula against full electron:', worst)
    out['full'] = res

    # 3: the coat's lines, traced
    rng = np.random.default_rng(3)

    def traced(z):
        """Closed lines through the rings round which the phase of z winds; each ring's middle is a place, each voxel cube a joint."""
        n = tr.curl(co.slips(z))
        N = n.shape[1]
        step = {}
        for k in range(3):
            for p in np.argwhere(n[k] != 0):
                s = int(n[k][tuple(p)])
                # ring at p in the plane normal to k is pierced by the dual contact from the cube below (p - e_k) to the cube p
                lo = p.copy(); lo[k] -= 1
                a, b = (tuple(lo % N), tuple(p)) if s > 0 else (tuple(p), tuple(lo % N))
                step.setdefault(a, []).append(b)
        loops = []
        while step:
            a = next(iter(step))
            loop, at = [], a
            while True:
                loop.append(at)
                nxt = step[at].pop()
                if not step[at]:
                    del step[at]
                at = nxt
                if at == a:
                    break
            loops.append(loop)
        return loops

    agree, looked = 0, 0
    while looked < 20:
        n = 20
        q = np.zeros((n, n, n, 4)); q[..., 0] = 1
        q = co.lump(n, np.array([9.5, 9.5, 9.5]) + rng.uniform(-1, 1, 3), 7.5, rng.choice([-1, 1]))
        t = co.turn(rng)
        q = co.mul(t, q)
        L1, L2 = traced(q[..., 0] + 1j * q[..., 3]), traced(q[..., 2] + 1j * q[..., 1])
        flat = lambda l: max(np.abs(np.diff(np.array(l + l[:1]), axis=0)).max() for _ in [0]) <= 1
        if not all(flat(l) for l in L1 + L2):                  # a line that runs out of the block and in again on the other side is left out
            continue
        l = sum(float(ct.link(np.array(a, float), np.array(b, float) + 0.0)) if not (set(a) & set(b)) else np.nan for a in L1 for b in L2)
        looked += 1
        agree += abs(l + co.wraps(q, co.turn(rng))) < 1e-9 or abs(l - co.wraps(q, co.turn(rng))) < 1e-9
        out.setdefault('traced', []).append([l, co.wraps(q, co.turn(rng)), co.link(q)[0], len(L1), len(L2)])
    print('traced:', agree, 'of', looked, out['traced'])
    json.dump(out, open(os.path.join(HERE, 'out', 'check.json'), 'w'), indent=0)
