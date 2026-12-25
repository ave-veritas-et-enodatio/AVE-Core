"""Q1690 for walls that act once a beat: the wrong-hand share of the light halves at one moment, from the beat-by-beat rule (slices.py).  One winding, waves at rest."""
import time
import numpy as np
from slices import half_beat, space
t = time.time(); top = 6; n = len(space(top))
for name, sh in (('acts once a beat (smoothest)', ('smooth', 0.)), ('at rest (its steady part)', ('smooth', -1.))):
    for who, x in (('electron', .0657), ('muon', .389), ('tau', .996)):
        U = half_beat(sh, x, 2, np.zeros(3), top, 16, 1.); L, s, R = np.linalg.svd(U); out = []
        for V in (R.conj().T, L):                                  # moment 0 (a corner voxel beats), moment 1/2 (a middle voxel beats)
            Z = V[:, np.argsort(np.abs(np.log(s)))[:4]]; e = np.linalg.eigvalsh(Z[2*n:].conj().T @ Z[2*n:]); out.append(e)
        print(f"{name}, {who}, swing {x}: wrong-hand share {out[0][0]:.3e} and {out[1][0]:.3e} at the two moments (1 in {1/out[0][0]:.0f}); the four waves at rest lie at {np.sort(np.abs(2*np.log(s)))[:4].max():.0e} beats   [{time.time()-t:.0f} s]", flush=True)
