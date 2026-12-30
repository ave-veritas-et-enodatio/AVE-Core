import sys,numpy as np
for f in sys.argv[1:]:
    head=open(f).readline().strip()
    g=np.array([list(map(float,l.split()[1:])) for l in open(f) if l.startswith('g ')])
    S=np.array([list(map(float,l.split()[1:])) for l in open(f) if l.startswith('S ')])
    r,gp,gs,c=g.T
    # reach: fit |r*gs| envelope: peaks of |r gs| between r=0.8 and 4.5
    y=np.abs(r*gs); pk=[i for i in range(1,len(r)-1) if y[i]>=y[i-1] and y[i]>=y[i+1] and 0.8<r[i]<4.6 and y[i]>0.004]
    xi=None
    if len(pk)>=3:
        p=np.polyfit(r[pk],np.log(y[pk]),1); xi=-1/p[0]
    m=np.argmax(S[:,2]*(S[:,0]>1)); mp=np.argmax(S[:,1]*(S[:,0]>1))
    print(f, "reach of the pattern (fall to 1/e): %s spacings"%(None if xi is None else round(xi,2)),
          "| sharpest sign peak %.1f at q=%.2f | sharpest place peak %.1f at q=%.2f"%(S[m,2],S[m,0],S[mp,1],S[mp,0]))
    print("   share opposite minus alike at r =", " ".join("%.1f:%+.3f"%(a,-b) for a,b in zip(r[8:46:3],c[8:46:3])))
