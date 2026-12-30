"""mov_count.py in all three directions, small holes; several widths and offsets together to beat the grain of whole levels."""
import sys, time, numpy as np
from mov_count import grid, negs
W=float(sys.argv[1]); us=[float(x) for x in sys.argv[2].split(',')]; no=int(sys.argv[3]); rng=np.random.default_rng(int(W)); offs=rng.uniform(-.5,.5,(no,3))
for u in us:
    t=time.time(); c=[negs(grid(W,u,off=tuple(o),dim=3,L=1.5,t1=1.4,p=6))[1]/2 for o in offs]
    print('space W=%g pace %.2f: levels below 0: %s mean %.2f (%.0fs)'%(W,u,' '.join('%.1f'%x for x in c),np.mean(c),time.time()-t),flush=True)
