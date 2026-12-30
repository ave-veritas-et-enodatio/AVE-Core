# Walls of Kelvin's foam (body-centred net, 8 + 6 neighbours). One kind, r=.85 (walls alike) or by area. Gain a voxel over no flicker, 2(<level>-E).
import numpy as np, itertools
m=48; g=(np.arange(m)+.5)/m*2*np.pi          # cube edge 2: k.d with d=(1,1,1) and (2,0,0)
X,Y,Z=np.meshgrid(g,g,g,indexing='ij')       # covers the zone of the body-centred net twice over, fine for means
def gain(sh,sq,r,th=1.,tq=1.,E=None):
    A=r*(8*sh*th*np.cos(X)*np.cos(Y)*np.cos(Z)+2*sq*tq*(np.cos(2*X)+np.cos(2*Y)+np.cos(2*Z)))
    E=r*(8*th+6*tq) if E is None else E
    b=[0,0,0]
    for s in itertools.product((1,-1),repeat=3):
        ph=np.sin(s[0]*X+s[1]*Y+s[2]*Z)
        for a in range(3): b[a]=b[a]+sh*th*s[a]/np.sqrt(3)*ph
    for a,q in enumerate((X,Y,Z)): b[a]=b[a]+2*sq*tq*np.sin(2*q)
    e=np.sqrt((E-A)**2+sum(x*x for x in b))
    return 2*(e.mean()-E),e.min()
for name,r,th,tq in (('walls alike',.85,1.,1.),('by area',.849,None,None)):
    if th is None:
        # areas: hexagon 3*sqrt3/2 a^2, square a^2, mean over 14
        h=3*np.sqrt(3)/2; q=1.; mean=(8*h+6*q)/14; th,tq=h/mean,q/mean
    for lab,sh,sq in (('all seams right',1,1),('all seams wrong (squares turned over)',1,-1)):
        print(name,'|',lab,'gain',np.round(gain(sh,sq,r,th,tq),4))
