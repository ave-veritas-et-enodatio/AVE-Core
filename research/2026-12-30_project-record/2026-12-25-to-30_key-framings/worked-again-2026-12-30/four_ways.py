# My own small run of the one-tile thread's lead: how fast do directions and a state of rest fade on a grid of four like directions?
# Law: sum over links l of (1 - cos(k.l)) = 0 with k4 = i*w. Free wave without weight. Links scaled to length 1.
import itertools, math
def cubic():
    out=[]
    for i in range(4):
        for s in (1,-1):
            v=[0]*4; v[i]=s; out.append(tuple(v))
    return out
def d4():
    out=[]
    for i,j in itertools.combinations(range(4),2):
        for a in (1,-1):
            for b in (1,-1):
                v=[0]*4; v[i]=a; v[j]=b; out.append(tuple(x/math.sqrt(2) for x in v))
    return out
def f(w,k,L):
    # real part of sum (1 - cos(k.l + i w l4)) ; sin*sinh parts cancel in pairs (l4 -> -l4)
    s=0.0
    for l in L:
        a=sum(k[i]*l[i] for i in range(3)); b=w*l[3]
        s+= 1-math.cos(a)*math.cosh(b)
    return s
def beat(k,L):
    K=math.sqrt(sum(x*x for x in k)); lo,hi=0.5*K,1.5*K
    for _ in range(200):
        m=(lo+hi)/2
        if f(m,k,L)>0: lo=m
        else: hi=m
    return (lo+hi)/2
dirs=[(1,0,0),(1,1,0),(1,1,1),(1,2,3),(0,1,2)]
for name,L in (('plain grid, 8 links',cubic()),('densest grid, 24 links',d4())):
    prev=None
    for K in (0.8,0.4,0.2):
        off=[]
        for d in dirs:
            n=math.sqrt(sum(x*x for x in d)); k=[K*x/n for x in d]
            off.append(beat(k,L)/K-1)
        m=max(abs(x) for x in off)
        print(name,'k*link =',K,'pace off by',f'{min(off):.3e} to {max(off):.3e}', '' if prev is None else f'falls with the power {math.log(prev/m,2):.2f}')
        prev=m
