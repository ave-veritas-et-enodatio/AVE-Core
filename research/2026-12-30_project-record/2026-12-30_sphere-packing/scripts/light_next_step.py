"""At 2 to 1: (a) 300 random directions, (b) where light's directions show again: the term after the next, (c) T9's push half with the wrong ratio."""
import sys, copy, io, contextlib, numpy as np
sys.path.insert(0, 'bench'); import nets_copy as nets
with contextlib.redirect_stdout(io.StringIO()): from light_on_kelvin import w2
rng = np.random.default_rng(5); U = rng.normal(size=(300, 3)); U /= np.linalg.norm(U, axis=1)[:, None]; U = np.vstack([U, np.eye(3), np.ones((1, 3))/3**.5, [[2**-.5, 2**-.5, 0]]])
for r in (2., 3.):
    C = np.array([r]*4+[1.]*3); x = np.array([1, 2, 4, 8, 16, 24])*.02; A = []
    for u in U: f = np.array([w2(np.sqrt(q)*u, C)/q for q in x]); A.append([np.polyfit(x, f[:, j], 5)[::-1][:3] for j in (0, 1)])
    A = np.array(A); c2 = A[..., 0]; lag = -A[..., 1]/c2; nxt = A[..., 2]/c2; sp = lambda q: (q.max()-q.min())/abs(q.mean())
    print(f'ratio {r:.0f}: pace^2 {c2.mean():.9f} spread {sp(c2):.1e}; lag {lag.mean():.6f}, spread over directions and polarizations {sp(lag):.1e}; term after that {nxt.mean():.3e}, spread {sp(nxt):.2f}')
with contextlib.redirect_stdout(io.StringIO()): from lag_on_bench import six
net = nets.kelvin(); n = copy.deepcopy(net); n.C = np.where(six, 2., 1.); n.C = n.C/(np.trace(nets.field_strength(n))/3)
for name, m in (('as it is', net), ('2 to 1 in place of 3 to 1', n)): p = nets.push(m, reach=24, far=8); print(name, '- T9 push: strength %.4f, power %.4f (limits 1e-2)' % (p['strength'], p['power']))
