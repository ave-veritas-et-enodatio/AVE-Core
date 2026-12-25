"""Evenly mixed Kelvin foams in tubes, worked exactly layer by layer: every voxel has one unit on its seams (Q1504) or on its corners (Q1505).
Usage: fo_tubes.py seams|corners <N>. Adds to tubes.json. Voxels stand at whole numbers x, y, z that are all even or all odd; the tube closes by two even vectors in x and y."""
import ctypes
import json
import os
import subprocess
import sys
import tempfile
import time
from itertools import product

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
NEAR = 0.6  # only parts whose price per layer is below this have to have settled
TUBES = {
    "seams": {3: [((2, 2), (-2, 4))], 6: [((4, 0), (0, 6)), ((4, 0), (2, 6))], 9: [((6, 0), (0, 6))], 12: [((6, 0), (0, 8)), ((4, 4), (-4, 8))]},
    "corners": {4: [((4, 0), (0, 4))], 8: [((4, 4), (4, -4))], 10: [((6, 2), (-2, 6))], 12: [((8, 0), (2, 6))]},
}


def library():
    so = os.path.join(tempfile.mkdtemp(), "fo_tubes.so")
    subprocess.run(["gcc", "-O3", "-march=native", "-fopenmp", "-shared", "-fPIC", "-o", so, os.path.join(HERE, "fo_tubes.c")], check=True)
    lib = ctypes.CDLL(so)
    lib.step.argtypes = [np.ctypeslib.ndpointer(np.float64), np.ctypeslib.ndpointer(np.float64), ctypes.c_int, np.ctypeslib.ndpointer(np.uint64), ctypes.c_int]
    return lib


class Tube:
    def __init__(self, vectors):
        (a, b), (c, d) = vectors
        det = a * d - b * c
        self.N = abs(det) // 4

        def key(x, y):
            u, v = (x * d - y * c) % abs(det), (-x * b + y * a) % abs(det)
            return (u, v)

        self.key = key
        self.place = []
        for parity in (0, 1):
            seen = {}
            for y in range(-40 + parity, 41, 2):
                for x in range(-40 + parity, 41, 2):
                    if 0 <= x < 40 and 0 <= y < 40 and key(x, y) not in seen:
                        seen[key(x, y)] = (len(seen), x, y)
            assert len(seen) == self.N
            self.place.append(seen)

    def number(self, x, y, z):
        return self.place[z % 2][self.key(x, y)][0]

    def groups(self, what):
        """For each parity and each voxel of a layer: which others are filled together with it, as bits counted from it."""
        axes = np.eye(3, dtype=int)
        shapes = []
        for i, j in product(range(3), repeat=2):
            if i == j:
                continue
            k = 3 - i - j
            for s, t in product((1, -1), repeat=2):
                if what == "seams" and j < k:
                    shapes.append([0 * axes[0], 2 * axes[i], axes[i] + s * axes[j] + t * axes[k]])
                if what == "corners" and t == 1:
                    b = axes[i] - axes[j] + s * axes[k]
                    shapes.append([0 * axes[0], 2 * axes[i], b, b + 2 * axes[j]])
        out = []
        for parity in (0, 1):
            found = [[] for _ in range(self.N)]
            sets = set()
            for shape in shapes:
                low = min(int(p[2]) for p in shape)
                for start in (0, 1):
                    if (start + low - parity) % 2:
                        continue
                    for n, x, y in self.place[start].values():
                        cells = []
                        for p in shape:
                            z = start + int(p[2])
                            cells.append((int(p[2]) - low, self.number(x + int(p[0]), y + int(p[1]), z)))
                        cells.sort()
                        # the same voxels round the tube another way are another seam, so keep the true places apart
                        true = tuple(sorted((int(p[2]) - low, x + int(p[0]), y + int(p[1])) for p in shape))
                        home = self.home(true, parity)
                        if home in sets:
                            continue
                        sets.add(home)
                        if len(set(cells)) < len(cells):
                            continue
                        first = cells[0][1]
                        assert cells[0][0] == 0
                        found[first].append(sum(1 << (dz * self.N + m - first) for dz, m in cells))
            out.append([np.array(f, np.uint64) for f in found])
        return out

    def home(self, cells, parity):
        """One name for all copies of the same group of voxels."""
        dz, x, y = cells[0]
        n, x0, y0 = self.place[(parity + dz) % 2][self.key(x, y)]
        names = []
        for dz, x, y in cells:
            n, x0, y0 = self.place[(parity + dz) % 2][self.key(x, y)]
            names.append(tuple((c, a - x + x0, b - y + y0) for c, a, b in cells))
        return min(names)


def parts(tube, what, z):
    """To which kept count every state belongs once layer z is full. Returns the names and, for every state, the number of its name."""
    N = tube.N
    states = np.arange(1 << 2 * N, dtype=np.uint32)
    count = lambda mask: np.bitwise_count(states & np.uint32(mask)).astype(np.int32)
    if what == "seams":
        return [(0,), (1,), (2,)], count((1 << 2 * N) - 1) % 3
    mask = [0, 0, 0, 0]
    for up in (1, 2):
        for n, x, y in tube.place[(z + up) % 2].values():
            mask[(x + y + z + up) % 4] |= 1 << ((up - 1) * N + n)
    S = [count(m) for m in mask]
    a, b, c = S[0] - S[2], S[1] - S[3], S[0] + S[2] - S[1] - S[3]
    names, index = np.unique((a + 64) * 1000000 + (b + 64) * 1000 + (c + 128), return_inverse=True)
    return [(int(k // 1000000 - 64), int(k // 1000 % 1000 - 64), int(k % 1000 - 128)) for k in names], index.astype(np.int32).ravel()


def run(what, vectors, seconds=100):
    """Layer after layer until the growth of every part that matters has settled. A part is what runs along the tube and is kept: the count in threes, or the counts of the four kinds."""
    tube, lib = Tube(vectors), library()
    N, bits = tube.N, 2 * tube.N
    groups = tube.groups(what)
    per_voxel = sum(len(g) for p in groups for g in p) / (2 * N)
    began = time.time()
    sorts = [parts(tube, what, z) for z in range(1 if what == "seams" else 4)]
    v = np.ones(1 << bits)
    new = np.empty_like(v)
    history, z, filled = [], 0, np.zeros(4, int)
    while True:
        for j in range(N):
            masks = groups[z % 2][j]
            lib.step(v, new, bits, masks, len(masks))
            v, new = new, v
        names, index = sorts[z % len(sorts)]
        sums = np.bincount(index, weights=v, minlength=len(names))
        if what == "corners":
            for n, x, y in tube.place[z % 2].values():
                filled[(x + y + z) % 4] += 1
            shift = (filled[0] - filled[2], filled[1] - filled[3], filled[0] + filled[2] - filled[1] - filled[3])
            names = [tuple(int(p + q) for p, q in zip(k, shift)) for k in names]
        scale = v.max()
        v /= scale
        history.append((np.log(scale), {k: float(np.log(s)) for k, s in zip(names, sums) if s > 0}))
        z += 1
        if z >= 8 and z % 2 == 0:
            def rate(back):
                """Growth per layer over the last two layers. The logs of sums were taken before the state was made small again."""
                h = history[:len(history) - back]
                return {k: (h[-1][1][k] - h[-3][1][k] + h[-2][0] + h[-3][0]) / 2 for k in h[-1][1] if k in h[-3][1]}
            now, before = rate(0), rate(2)
            top = max(now.values())
            change = max(abs(now[k] - before.get(k, 9)) for k in now if now[k] > top - NEAR)
            if change < 1e-8 or time.time() - began > seconds:
                break
    return {"vectors": vectors, "voxels a layer": N, "groups a voxel": per_voxel, "layers": z, "last change": float(change),
            "ln root per layer": {" ".join(map(str, k)): float(now[k]) for k in sorted(now, key=lambda k: -now[k]) if now[k] > top - NEAR}, "seconds": round(time.time() - began, 1)}


def main():
    what, N = sys.argv[1], int(sys.argv[2])
    path = os.path.join(HERE, "tubes_%s_%d.json" % (what, N))
    out = [run(what, v) for v in TUBES[what][N]]
    json.dump(out, open(path, "w"), indent=1)
    for r in out:
        print({k: (v if not isinstance(v, dict) else dict(list(v.items())[:12])) for k, v in r.items()})


if __name__ == "__main__":
    main()
