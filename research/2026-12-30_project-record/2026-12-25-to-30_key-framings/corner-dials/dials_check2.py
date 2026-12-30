# In by port a (forward), out by port b (back), as the corner of an even/odd rule asks. Start along the axis of the half turn that this makes.
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'dials_check.py')).read().split('# half unit points')[0].split("z0=")[0])
import collections
axes=[(1,0,0),(0,1,0),(0,0,1)]
def spin(n):   # state that points along n
    x,y,z=n; th=math.acos(z); ph=math.atan2(y,x); return (math.cos(th/2)+0j, cmath.exp(1j*ph)*math.sin(th/2))
def point(s):
    u,v=s; c=(u.conjugate()*v); return (2*c.real,2*c.imag,abs(u)**2-abs(v)**2)
C=collections.Counter(); D=collections.Counter(); E=collections.Counter()
for a,b in permutations(seams,2):
    for s in (1,-1):
        P=mul(rot(b,-s*T),rot(a,s*T))
        for ax in axes:
            for sg in (1,-1):
                n=tuple(sg*q for q in ax); z=spin(n); e=app(P,z); m=point(e)
                along=max(abs(m[i]-n[i]) for i in range(3))<1e-9
                p1=arc(a,s*T,z); p2=arc(b,-s*T,p1[-1]); r=[round(rounds(q,f)) for q in (p1,p2) for f in (W,X)]
                tot=(r[0]+r[2],r[1]+r[3])
                if along:
                    q=arc(ax,math.pi,z); w=(round(rounds(q,W)),round(rounds(q,X)))
                    D[tuple(map(abs,w))]+=1; C[tuple(map(abs,tot))]+=1
                else: E[tuple(map(abs,tot))]+=1
print("half unit starts along the axis of the half turn:")
print("  straight through, rounds (seams, between axes):",dict(D))
print("  click by click, rounds (seams, between axes):  ",dict(C))
print("half unit starts along one of the other two axes, click by click:",dict(E))
