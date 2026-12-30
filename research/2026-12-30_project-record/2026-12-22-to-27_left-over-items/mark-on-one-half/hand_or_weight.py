"""Foams without order: is the small level at rest a weight, or the hand that a small sample has? Weight m: least level m, reached at rest. Hand x: levels x - v|k|, nought at |k| = x/v."""
import os, sys
os.environ.setdefault("AVE_SCRIPTS", "/home/user/ave-core/research/2026-12-23_spherical-voxel-working-scripts"); os.environ.setdefault("JO_OUT", "/tmp/mark/out")
sys.dont_write_bytecode = True; sys.path.insert(0, os.environ["AVE_SCRIPTS"] + "/joint")
import numpy as np, scipy.linalg as sl, jo_common as jo
te = jo.te
f = te.Foam(*te.evened(12, 1)); P = jo.Places(f); n = P.n; s = np.r_[np.ones(2*n), -np.ones(2*n)]; T = P.table(price=0.); u = np.array([.6, .48, .64])
def low(t, p=5.4):
    H = T.at(t*u) + p*np.diag(s); a, _, b = sl.svd(s[:, None]*H, check_finite=False); return np.sort(abs(np.linalg.eigvalsh(s[:, None]*(np.eye(len(H)) + a@b))))[:4]
print("foam 1, price 5.4, the wide steps, four lowest sizes along one way:")
x = low(0.)[0]; far = low(.3); v = (far[2] + far[0])/2/.3 if far[0] < x*3 else (far[0] + x)/.3
print("  at rest", np.round(low(0.), 5), "; at 0.3 per mean distance", np.round(far, 4))
for t in (x/.55, x/.5, x/.45, x/.4): print(f"  at {t:.4f}", np.round(low(t), 5))
