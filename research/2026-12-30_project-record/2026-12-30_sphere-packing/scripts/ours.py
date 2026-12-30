"""Every packing number the project uses, counted again from lists of places. No measured number, no comparison with one."""
import numpy as np, itertools
from math import pi, sqrt
def places(name):
    if name == 'cubes': return np.zeros((1, 3)), np.eye(3)
    if name == 'bcc': return np.array([[0, 0, 0], [.5, .5, .5]]), np.eye(3)
    if name == 'fcc': return np.array([[0, 0, 0], [0, .5, .5], [.5, 0, .5], [.5, .5, 0]]), np.eye(3)
    if name == 'diamond':
        f = places('fcc')[0]; return np.concatenate([f, f+0.25]), np.eye(3)
    if name == 'hcp':
        c = sqrt(8/3); return np.array([[0, 0, 0], [.5, sqrt(3)/6, c/2]]), np.array([[1, 0, 0], [.5, sqrt(3)/2, 0], [0, 0, c]])
    if name == 'srs':                               # places 8a of I4(1)32, cube edge 1
        b = np.array([[1, 1, 1], [3, 7, 5], [7, 5, 3], [5, 3, 7]])/8; return np.concatenate([b, (b+0.5) % 1]), np.eye(3)
def allnear(P, cell, reach=2):
    S = np.array(list(itertools.product(range(-reach, reach+1), repeat=3)))@cell; return (P[None]+S[:, None]).reshape(-1, 3)
def count(name):
    P, cell = places(name); Q = allnear(P, cell); V = abs(np.linalg.det(cell)); d = np.sqrt(((Q[None]-P[:, None])**2).sum(2)); d[d < 1e-9] = 9
    m = d.min(); z = (d < m*(1+1e-9)).sum(1); return dict(n=len(P), d=m, V=V, contacts=set(z.tolist()), share=len(P)*pi/6*m**3/V, P=P, Q=Q, cell=cell)
R = {n: count(n) for n in ('srs', 'diamond', 'cubes', 'bcc', 'fcc', 'hcp')}
# srs sits on a quarter of the places of an fcc with the same shortest step, diamond on half of a bcc's
def inside(net, big):
    r, b = R[net], R[big]; s = b['d']/r['d']; X = (r['P']-r['P'][0])*s; Y = allnear(b['P'], b['cell'], 4)
    return max(np.sqrt(((Y-x)**2).sum(1)).min() for x in X), (1/ (b['V']/b['n']))/(r['n']/(r['V']*s**3))
# rings
def rings(name):
    r = R[name]; P, cell = r['P'], r['cell']; m = r['d']; nb = []
    S = np.array(list(itertools.product((-1, 0, 1), repeat=3)))
    for i, p in enumerate(P): nb.append([(j, tuple(s)) for s in S for j, q in enumerate(P) if abs(np.linalg.norm(q+s@cell-p)-m) < 1e-9])
    best = {}
    for a, b in itertools.combinations(range(len(nb[0])), 2):           # shortest ring through each pair of links at place 0
        start, goal = nb[0][a], nb[0][b]; seen = {(0, (0, 0, 0))}; front = [start]; n = 1; num = {start: 1}
        found = None; dist = {start: 0}
        while front and not found and n < 16:
            new = {}
            for x in front:
                if x == goal: found = (n+1, num[x])
            if found: break
            for x in front:
                for j, s in nb[x[0]]:
                    y = (j, (x[1][0]+s[0], x[1][1]+s[1], x[1][2]+s[2]))
                    if y in seen or (y in dist and dist[y] < n): continue
                    new[y] = new.get(y, 0)+num[x]
            for y in new: dist[y] = n
            num = new; front = list(new); n += 1
        best[(a, b)] = found
    return best
if __name__ == '__main__':
    print('net       contacts  share of room        gaps           shortest step / width of a part (cube root of its room)')
    for n, r in R.items(): print(f"{n:9s} {str(r['contacts']):8s} {r['share']:.12f}  {1-r['share']:.12f}  {r['d']/(r['V']/r['n'])**(1/3):.6f}")
    print('closed forms: srs pi sqrt2/24 %.12f, diamond pi sqrt3/16 %.12f, cubes pi/6 %.12f, bcc pi sqrt3/8 %.12f, fcc pi/sqrt18 %.12f' % (pi*sqrt(2)/24, pi*sqrt(3)/16, pi/6, pi*sqrt(3)/8, pi/sqrt(18)))
    for a, b in (('srs', 'fcc'), ('diamond', 'bcc')):
        miss, times = inside(a, b); print(f'{a} places all lie on {b} places: worst miss {miss:.1e}; {b} has {times:.6f} times as many')
    for n in ('srs', 'diamond', 'cubes'):
        r = rings(n); print(n, 'shortest ring through each pair of ports (links round, how many):', sorted(set(r.values())), ' rings through one part (shortest ones):', sum(v[1] for v in r.values() if v[0] == min(x[0] for x in r.values())))
