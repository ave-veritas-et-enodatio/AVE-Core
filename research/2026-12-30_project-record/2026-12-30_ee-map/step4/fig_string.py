"""Field lines for the figure: two charges 9 apart, a plain capacitor (exact) and one with a threshold (from h1_color.py's grid). Each line bounds another tenth of the field. Written 2026-12-30."""
import numpy as np, json, contourpy
d = np.load('/tmp/s4/string.npz'); dz, dr, rc, h = d['dz'], d['dr'], d['rc'], float(d['h']); nr, nz = dz.shape; R = 9.; Q = 4*np.pi; zc = (np.arange(nz)+.5)*h
cum = np.concatenate([[0], np.cumsum(np.abs(dz[:, 0])*2*np.pi*rc*h)])/Q; edges = np.arange(nr+1)*h
def at(A, r, z):       # bilinear on cell centers
    i = np.clip((r-rc[0])/h, 0, nr-1.001); j = np.clip((z-zc[0])/h, 0, nz-1.001); a, b = int(i), int(j); u, v = i-a, j-b
    return A[a, b]*(1-u)*(1-v)+A[a+1, b]*u*(1-v)+A[a, b+1]*(1-u)*v+A[a+1, b+1]*u*v
def thin(p, tol=.02):       # Douglas-Peucker
    if len(p) < 3: return p
    a, b = p[0], p[-1]; ab = b-a; n = np.hypot(*ab)+1e-12; dist = np.abs(ab[0]*(p[:, 1]-a[1])-ab[1]*(p[:, 0]-a[0]))/n; i = dist.argmax()
    return np.vstack([thin(p[:i+1], tol)[:-1], thin(p[i:], tol)]) if dist[i] > tol else np.array([a, b])
rows = []; S = lambda p: 'M'+' '.join('%.2f,%.2f' % (u, v) for u, v in p)
for f in np.arange(.05, 1, .1):
    r0 = np.interp(f, cum, edges); r, z, path = r0, 0., [(0., r0)]; sg = np.sign(at(dz, r0, 0.))
    for _ in range(4000):
        k1 = np.array([at(dr, r, z), at(dz, r, z)])*sg; n = np.hypot(*k1)
        if n < 1e-6 or r > 6: break
        k1 /= n; m = np.array([at(dr, r+k1[0]*.01, z+k1[1]*.01), at(dz, r+k1[0]*.01, z+k1[1]*.01)])*sg; m /= np.hypot(*m)+1e-12; r, z = r+.02*m[0], z+.02*m[1]; path.append((z, r))
        if np.hypot(r, z-R/2) < .75: break
    p = np.array(path); full = np.vstack([np.column_stack([-p[::-1, 0], p[::-1, 1]]), p[1:]]); full = np.vstack([[-R/2, 0], full, [R/2, 0]]); rows.append(dict(panel='threshold', tenth=round(100*f), d=S(thin(full))))
zz = np.linspace(-9, 9, 721); rr = np.linspace(0, 8, 321); A, B = np.meshgrid(zz, rr); P = 1-((A+R/2)/np.sqrt(B*B+(A+R/2)**2+1e-12)-(A-R/2)/np.sqrt(B*B+(A-R/2)**2+1e-12))/2
g = contourpy.contour_generator(zz, rr, P)
for f in np.arange(.05, 1, .1):
    for ln in g.lines(f):
        ok = (np.abs(ln[:, 0]) <= 7.6) & (ln[:, 1] <= 4.3); parts = [q for q in np.split(ln, np.where(np.diff(ok.astype(int)) != 0)[0]+1)]
        for q in parts:
            if len(q) > 5 and abs(q[len(q)//2, 0]) <= 7.6 and q[len(q)//2, 1] <= 4.3: rows.append(dict(panel='plain', tenth=round(100*f), d=S(thin(q))))
json.dump(rows, open('/tmp/s4/string_lines.json', 'w')); print(len(rows), 'lines', sum(len(q['d']) for q in rows), 'characters')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
for q in rows:
    a = ax[0 if q['panel'] == 'plain' else 1]; p = np.array([[float(u) for u in s.split(',')] for s in q['d'][1:].split()]); a.plot(p[:, 0], p[:, 1], 'b', lw=1); a.plot(p[:, 0], -p[:, 1], 'b', lw=1)
for a in ax: a.set_aspect('equal'); a.set_xlim(-8, 8); a.set_ylim(-5, 5)
plt.savefig('/tmp/s4/string_preview.png', dpi=70)
