# Two ways an antiferromagnet leaves a remainder, tried on the four-port balanced mix (level M(r) = swing x pattern):
#  offset: every voxel's level moves by delta along the same axis (plus a bit stronger, minus a bit weaker)
#  lean (canting): every voxel's level turns by a small angle toward the second axis, so delta sits at right angles to the swing
# Weight of the electron = lowest level at rest.
import numpy as np, sys
sys.path.insert(0,'/home/user/work'); import offset_weight as o
G,M,S=o.build(22.); N=len(G); I=np.eye(2); E=np.eye(N)
def low(ad,along,across):
    T=np.kron(ad/o.d*M+(along+1j*across)/o.d*E,I); H=np.block([[S,T],[T.conj().T,-S]])
    w=np.linalg.eigvalsh(H); return np.sort(np.abs(w))[:4].mean()*o.d
dl=1e-3
for ad in (0.25,1.,3.,10.):
    print(f'swing {ad:5.2f}: offset {dl} along gives weight {low(ad,dl,0):.6e} (share {low(ad,dl,0)/dl:.4f});  across (lean) gives {low(ad,0,dl):.6e} (share {low(ad,0,dl)/dl:.6f});  both {low(ad,dl,dl):.6e}, root of squares {np.hypot(low(ad,dl,0),low(ad,0,dl)):.6e}')
