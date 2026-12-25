"""Drives fp_six.c. Usage: fp_six.py <voxels> <flow, as 1,0,0,0> <weights, as 0.6,0.7>. Appends to six_<voxels>_1_<flow>.json. Nodes are allowed throughout.
The cell for six voxels has the sides (6,2) and (6,-6). Like the one for five it closes on itself only after six contacts, as the net's own rings do."""
import json, os, subprocess, sys
import numpy as np
import fp_layers as L

HERE = os.path.dirname(os.path.abspath(__file__))
L.SIDES[5], L.SIDES[6] = ((6, 2), (-2, 6)), ((6, 2), (6, -6))
n, flow, weights = int(sys.argv[1]), sys.argv[2], sys.argv[3]
run = "/tmp/fp_six"
if not os.path.exists(run) or os.path.getmtime(run) < os.path.getmtime(os.path.join(HERE, "fp_six.c")):
    subprocess.run(["gcc", "-O3", "-march=native", "-fopenmp", "-o", run, os.path.join(HERE, "fp_six.c"), "-lm"], check=True)
orders, offset = [], np.array((0, 0))
for k in range(4):
    o, offset = L.carry(n, k, offset)
    orders += o
name = os.path.join(HERE, "six_%d_1_%s.json" % (n, flow.replace(",", "_")))
done = json.load(open(name)) if os.path.exists(name) else {"voxels in a layer": n, "nodes": True, "flow": [int(f) for f in flow.split(",")], "factor": {}}
p = subprocess.Popen([run, str(n), *flow.split(","), weights, ",".join(map(str, orders))], stdout=subprocess.PIPE, text=True)
for line in p.stdout:
    x, lam = line.split()
    done["factor"][x] = float(lam)
    json.dump(done, open(name, "w"), indent=1)
    print(n, flow, x, lam, flush=True)
assert p.wait() == 0
