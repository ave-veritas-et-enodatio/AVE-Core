"""Q1865: ties and walls turned together, bit by bit, from plain to half a turn about their own lines. How much of the bare lines' ring energy is left? Use: ht_turn.py size"""
import ht_common as h
from ht_common import *
size = int(sys.argv[1]); left = {}; h.weight = lambda make, a, b: 1/np.sum((U[a]-U[b])**2)          # near first, as in make B
for k in range(21):
    p = k/20*np.pi/2; h.tie = lambda make, a, b: (np.cos(p)*np.eye(2)+1j*np.sin(p)*dot((U[b]-U[a])/np.linalg.norm(U[b]-U[a])))@EPS/np.sqrt(2); h.wall = lambda make, u: (np.cos(p)*np.eye(2)+1j*np.sin(p)*dot(u))@EPS/np.sqrt(2)
    F = Foam(size, 'C').space([(0,)*len(PIECES[size])]).build(steps=False); left['%.2f' % (k/20)] = -lowest(F.H(), 1)[0]/len(F.se)
print('%d voxels, ring energy left by part of the half turn: %s; least %.4f at %s' % (size, {k: round(float(x), 3) for k, x in left.items()}, min(left.values()), min(left, key=left.get))); save('turn_%d' % size, left)
