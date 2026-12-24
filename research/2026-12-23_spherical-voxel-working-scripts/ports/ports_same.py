"""Added after the fixed lines: (a) a sphere-by-sphere match between our net and diamond with the found contacts shut; (b) where the two hands
sit when the fourth port is a little shut.
Usage: ports_same.py <folder holding cp_bloch.py> <path of hands_tests.py> <out json> <ports_shut json>"""
import os, sys
_o = sys.argv[3]; _here = os.path.dirname(os.path.abspath(__file__)); _a = list(sys.argv)
src = open(os.path.join(_here, "ports_dial.py")).read().split('if PART == "dial":')[0]; sys.argv = _a + ["none"]; exec(compile(src, "ports_dial", "exec"), globals()); sys.argv = _a
# our net on its cube of eight spheres
cub = A_CUBE * np.eye(3); fr = []
for s in range(4):
    for R in itertools.product(range(-2, 3), repeat=3):
        f = ((srs.B[s] + np.array(R) @ srs.A) / A_CUBE) % 1.0; f[f > 1 - 1e-9] = 0
        if not any(np.abs(f - g).max() < 1e-6 for g in fr): fr.append(f)
ours = Net(cub, [f * A_CUBE for f in fr]); assert ours.n == 8 and set(ours.coord()) == {3}
def match(net, lost):
    keep = [[(b, T) for (b, T, v) in net.nb[s] if net.edge_of(s, (0, 0, 0), b, T)[0] not in lost] for s in range(8)]; Li = np.linalg.inv(net.A * np.sqrt(3) / 4)     # block steps in units of diamond's cube
    order, seen = [], {0}
    for s in list(range(8)) * 8:
        if s in seen:
            for (b, T, v) in ours.nb[s]:
                if b not in seen: seen.add(b); order.append((s, b, T))
    n_ok = 0; first = None
    for p in itertools.permutations(range(3)):
        for sg in itertools.product((1, -1), repeat=3):
            O = np.zeros((3, 3)); O[range(3), p] = sg                                       # our cube's steps go to diamond's cube steps, turned or mirrored
            tr = lambda T: np.round(np.array(T) @ O @ Li).astype(int)
            def go(i, m):
                nonlocal n_ok, first
                if i == len(order):
                    if len({m[s][0] for s in range(8)}) < 8: return
                    for (a, b, T) in ours.edges:
                        want = tuple(np.array(m[b][1]) + tr(T) - np.array(m[a][1]))
                        if (m[b][0], want) not in keep[m[a][0]]: return
                    n_ok += 1; first = first or dict(turned_or_mirrored=int(round(np.linalg.det(O))), spheres=[int(m[s][0]) for s in range(8)]); return
                s, b, T = order[i]
                for (c, U) in keep[m[s][0]]: m[b] = (c, tuple(np.array(m[s][1]) + np.array(U) - tr(T))); go(i + 1, m); del m[b]
            for w in range(8): go(0, {0: (w, (0, 0, 0))})
    return n_ok, first
rows = []
for e in ex:
    net, lost = block(e); n_, f = match(net, lost); rows.append(dict(removed=e["removed"], matches=n_, first=f)); log("match", rows[-1])
res["match"] = rows
net, lost = block(ex[0]); rows = []
for x in (0.0, 0.02):
    M = twisted(net, lost, x); pts = find_meetings(M, net.G, 4, [np.random.default_rng(i).random(3) @ net.G for i in range(60)], [])
    for f in pts:
        i = point_info(M, net.G, f @ net.G, 4, 16); rows.append(dict(x=x, place=np.round(f, 5).tolist(), level=i["level"], levels_meeting=i["levels_meeting"], alone=i["alone"], turning=float(turning(M, f @ net.G, 4)))); log(rows[-1])
res["meetings"] = rows; json.dump(res, open(_o, "w"), indent=1, default=float); log("written")
