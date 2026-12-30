import sys,time
from trail_energy import *
five=[(0,0,0),(1,1,1),(2,0,0),(1,1,-1),(1,-1,1)]; p=1/137.036
for swap,R in ((True,6),(True,8),(False,8),(False,10)):
    t=time.time(); e0=None; row=[]
    for w in ([0],[0,1],[0,1,2],[0,1,2,3],[4,0,1,2,3]):
        E,F,nw,ns,g=count(five,w,swap,p,R)
        if e0 is None: e0=E
        else: row.append('%d: %.1f, %.1f'%(len(w)-1,HOP*(E-e0),HOP*F))
    print('swap' if swap else 'keep','range',R,'|',', '.join(row),'| %.0f s'%(time.time()-t),flush=True)
