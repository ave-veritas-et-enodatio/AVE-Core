import json, sys, numpy as np
sys.path.insert(0, '/tmp/calc/cluster')
import importlib.util, io, contextlib
# reuse geometry by importing the cell script's objects without re-running the long part
src = open('/tmp/calc/cluster/cl_cell.py').read().split('# ---------------- M3')[0]
ns_ = {}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(src, 'cl_cell_head', 'exec'), ns_)
vecs, hubs, deg, ns = ns_['vecs'], ns_['hubs'], ns_['deg'], ns_['ns']
D = vecs[:, :2]                      # the twofold lowest level
a = D[hubs[0]].conj(); b = D[hubs[1]].conj()      # components of the two axis spheres in the level
print('overlap of the two axis spheres within the level:', abs(np.vdot(a, b)), ' norms^2', np.vdot(a, a).real, np.vdot(b, b).real)
# state of the level with all its axis weight on sphere A
ua = a/np.linalg.norm(a); psiA = D @ ua
w = np.abs(psiA)**2
print('state A: weight on axis sphere A, B:', w[hubs[0]], w[hubs[1]])
# distance in steps of each sphere from A (graph distance)
ends = ns_['ends']; import collections
adj = collections.defaultdict(list)
for ci, (i, j) in ends.items(): adj[i].append(j); adj[j].append(i)
dist = {hubs[0]: 0}; q = [hubs[0]]
while q:
    x = q.pop(0)
    for y in adj[x]:
        if y not in dist: dist[y] = dist[x]+1; q.append(y)
by = collections.defaultdict(float)
for i in range(ns): by[dist[i]] += w[i]
print('state A weight by steps from A:', {k: round(v, 5) for k, v in sorted(by.items())})
