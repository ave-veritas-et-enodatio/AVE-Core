"""Fourth set of checks: Volume 9's two nets, with their voxels swelled until they fill space, as sponges.

 diamond : every node is a voxel, neighbors along a bond have opposite signs
 srs pair: Volume 9's srs net (plus) and its mirror image (minus), each node a voxel

 1. walls of one voxel by kind, their areas, how many voxels meet at a corner
 2. signs round every seam, the surface between plus and minus: pieces, holes, does it run on for ever
 3. each side: one piece, and which net
 4. hand of each side (sign of the twist from bond to bond)
 5. light's long waves on both, parts sized by area over gap
"""
import itertools, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import foam_waves as fw

rng = np.random.default_rng(4)
dirs = np.array([[1, 0, 0], [1, 1, 0], [1, 1, 1], [.3, .5, .81]], float)


def components(n, links):
    """pieces of a periodic net; for each piece the lattice steps by which it meets itself again"""
    lab, off = -np.ones(n, int), np.zeros((n, 3), int)
    nb = [[] for _ in range(n)]
    for i, j, s in links:
        nb[i].append((j, np.array(s)))
        nb[j].append((i, -np.array(s)))
    out = []
    for a in range(n):
        if lab[a] >= 0:
            continue
        lab[a], todo, size, loops = len(out), [a], 1, []
        while todo:
            i = todo.pop()
            for j, s in nb[i]:
                o = off[i] + s
                if lab[j] < 0:
                    lab[j], off[j] = lab[a], o
                    todo.append(j)
                    size += 1
                elif np.any(o != off[j]):
                    loops.append(o - off[j])
        r = np.linalg.matrix_rank(np.array(loops)) if loops else 0
        out.append((size, int(r)))
    return out


def report(name, pts, sign, mult):
    """pts in a cube of edge 1, repeated mult times each way"""
    sup = np.array(list(itertools.product(range(mult), repeat=3)))
    p = np.concatenate([pts + s for s in sup]) + 0.0131
    sg = np.tile(sign, len(sup))
    f = fw.Foam(p + 1e-6 * rng.standard_normal(p.shape), [mult] * 3)
    g = f.geometry()
    big = g["wall_area"] > 1e-4
    print(f"\n=== {name}: {f.nb} voxels, Euler {f.nc - f.ns + f.nw - f.nb}, "
          f"fills space: sum of area times gap over 3 = {np.sum(g['wall_area'] * g['dist']) / 3 / mult**3:.6f}")
    # walls of voxel 0 and mean by kind
    like = np.array([sg[a[0]] == sg[b[0]] for a, b in f.edges])
    kinds = {}
    for k in np.where(big)[0]:
        kinds.setdefault((round(g["dist"][k], 4), bool(like[k])), []).append(g["wall_area"][k])
    tot = 2 * sum(sum(v) for v in kinds.values()) / f.nb
    for (d, lk), v in sorted(kinds.items()):
        print(f"   gap {d:.4f}  {'same sign ' if lk else 'other sign'}  walls a voxel {2 * len(v) / f.nb:5.2f}  "
              f"area each {np.mean(v):.4f} (spread {np.ptp(v):.1e})  share of the voxel's skin {2 * sum(v) / f.nb / tot:.3f}")
    # seams
    flips = np.zeros(f.ns, int)
    for r, c, s, sh in f.tri_edge:
        flips[r] += not like[c]
    print(f"   seams by how many of their three walls flip the sign: {dict(zip(*np.unique(flips, return_counts=True)))}")
    # the surface between: faces, edges, corners
    F = int((~like).sum())
    E = int((flips == 2).sum())
    cor = set()
    for t, s, _, _ in f.tet_tri:
        if flips[s] == 2:
            cor.add(t)
    chi = len(cor) - E + F
    # pieces of the surface: walls joined across seams (shifts kept)
    links = []
    by_seam = {}
    for r, c, s, sh in f.tri_edge:
        if not like[c]:
            by_seam.setdefault(r, []).append((c, sh))
    for r, v in by_seam.items():
        (a, sa), (b, sb) = v
        links.append((a, b, tuple(np.array(sb) - np.array(sa))))
    idx = {k: n for n, k in enumerate(np.where(~like)[0])}
    links = [(idx[a], idx[b], s) for a, b, s in links]
    comp = components(len(idx), links)
    print(f"   surface between plus and minus: {len(comp)} piece(s), runs on in {[c[1] for c in comp]} directions, "
          f"Euler number a cube {chi / mult**3:g}")
    for s in (1, -1):
        who = np.where(sg == s)[0]
        ix = {k: n for n, k in enumerate(who)}
        lk = [(ix[e[0][0]], ix[e[1][0]], e[1][1]) for k, e in enumerate(f.edges) if like[k] and big[k] and sg[e[0][0]] == s]
        print(f"   {'plus' if s > 0 else 'minus'} side: pieces (voxels, directions it runs on in) {components(len(who), lk)}")
    # what each set of parts carries
    def circuit(q):  # Volume 9's placement: store at the voxel, coil in each wall's bond
        d0 = f.d(q)[0]
        return d0.conj().T @ d0

    C, inv_l = g["wall_area"] / g["dist"], g["seam_len"] / g["tri_area"]

    def light(q):  # capacitor on each wall (area over gap), coil round each seam
        x = np.sqrt(inv_l)[:, None] * f.d(q)[1] / np.sqrt(C)[None, :]
        return x.conj().T @ x

    a = fw.count_gapless(circuit, dirs, qs=(0.2, 0.1))
    b = fw.count_gapless(light, dirs, qs=(0.2, 0.1))
    v = np.concatenate([r[1] for r in b])
    print(f"   store at each voxel, coil in each wall: long waves {[r[0] for r in a]}")
    print(f"   capacitor on each wall, coil round each seam: long waves {[r[0] for r in b]}, speeds {v.min():.5f} to {v.max():.5f}")
    return f, g


def twist(pos, bonds, box=1.0):
    """sign and size of the smallest turn between the two bond planes seen along a bond"""
    n = len(pos)
    nb = [[] for _ in range(n)]
    for i, j, s in bonds:
        nb[i].append((j, np.array(s)))
        nb[j].append((i, -np.array(s)))
    angs = []
    for i, j, s in bonds:
        a = pos[j] + np.array(s) - pos[i]
        for (k, sk) in nb[i]:
            if k == j and np.all(sk == np.array(s)):
                continue
            for (l, sl) in nb[j]:
                if l == i and np.all(sl == -np.array(s)):
                    continue
                u, w = pos[k] + sk - pos[i], pos[l] + sl - pos[j]
                n1, n2 = np.cross(u, a), np.cross(w, a)
                angs.append(np.degrees(np.arctan2(np.dot(np.cross(n1, n2), a) / np.linalg.norm(a), np.dot(n1, n2))))
    return sorted(set(np.round(angs, 2)))


if __name__ == "__main__":
    pos, bonds, _ = fw.net("diamond")
    report("diamond net, neighbors along a bond opposite", pos, np.array([1] * 4 + [-1] * 4), 2)
    srs, sb, _ = fw.net("srs")
    mir = (-srs) % 1
    allp = np.concatenate([srs, mir])
    d = min(np.linalg.norm((a - b + .5) % 1 - .5) for a in srs for b in mir)
    print("\nsrs and its mirror image: nearest distance between the two nets", round(d, 4), "against", round(np.sqrt(2) / 4, 4), "along a bond")
    report("srs net (plus) and its mirror image (minus)", allp, np.array([1] * 8 + [-1] * 8), 1)
    report("the same, two cubes each way", allp, np.array([1] * 8 + [-1] * 8), 2)

    def bonds_of(p, dist):
        out = []
        for i in range(len(p)):
            for j in range(i + 1, len(p)):
                for s in itertools.product((-1, 0, 1), repeat=3):
                    if abs(np.linalg.norm(p[j] + s - p[i]) - dist) < 1e-9:
                        out.append((i, j, s))
        return out
    for nm, p in (("srs", srs), ("its mirror image", mir)):
        b = bonds_of(p, np.sqrt(2) / 4)
        print(f"{nm}: bonds {len(b)}, bond-to-bond turn {twist(p, b)} degrees")
    b = bonds_of(pos, np.sqrt(3) / 4)
    print(f"diamond: turn {twist(pos, b)} degrees")
