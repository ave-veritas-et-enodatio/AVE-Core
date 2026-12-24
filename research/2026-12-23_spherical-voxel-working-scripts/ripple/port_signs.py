"""Added after: which ports are narrowed on which voxel when the four ports share the ripple alike.
Usage: port_signs.py <folder holding cp_bloch.py> <hands_tests.py> <link_tests.py> <linkage_tests.py> <out json> <points a side> <folder of align_defs.py and neutral_tests.py>"""
import os, sys, json, itertools, numpy as np
OUTX = sys.argv[5]; NX = int(sys.argv[6]); _s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "size_tests.py")).read(); exec(compile(_s[:_s.index("D = dict(a=")], os.path.join(os.path.dirname(os.path.abspath(__file__)), "size_tests.py"), "exec"), globals())
r = {}
code = np.zeros((n0, 4), int); mate = np.zeros((n0, 4), int)
for j in range(nb):
    c = dirs.index(lab[j]); sg_ = int(X[c, j])
    for s, o in ((ends[j, 0], ends[j, 1]), (ends[j, 1], ends[j, 0])): code[s, c] = sg_; mate[s, c] = o
r["port_signs_on_each_voxel"] = code.tolist(); r["all_sixteen_once"] = len({tuple(c) for c in code}) == 16
w = int(np.where((code == -1).all(1))[0][0]); r["voxel_with_all_four_narrowed"] = w; r["narrowed_ports_on_its_four_neighbors"] = [int((code[o] == -1).sum()) for o in mate[w]]; r["what_a_step_along_a_port_flips"] = [sorted({tuple((code[s] * code[mate[s, c]]).tolist()) for s in range(n0)}) for c in range(4)]
json.dump(r, open(OUTX, "w"), indent=1, default=int); print(json.dumps(r, default=int))
