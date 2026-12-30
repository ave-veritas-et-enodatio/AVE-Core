# part 5 and what one wrong corner costs, no cost for being wound up (T=0): lowest level by how many corners are right
from nk import *
def run(name,p,combos,x,tp,**kw):
    r={}
    for lab,h in combos: r[lab]=p.sorts([h]).low(0,x,tp=tp,tol=1e-5,**kw)[0][0]
    n=p.NC; print("%s x %g t' %+.2f: "%(name,x,tp)+"  ".join("%s %.4f"%z for z in r.items()),"| one right among wrong %+.4f, one wrong among right %+.4f"%(r['one right']-r['wrong'],r['one wrong']-r['right']),flush=True)
def lab(n): return [('right',2**n-1),('one wrong',2**n-2),('one right',1),('wrong',0)]
w=sys.argv[1]
if w=='two':
    p=PK(2,[(0,1,a,a) for a in range(4)],[tet,-tet])
    for x in (3.,6.,12.,24.):
        for tp in (.75,-.75): run('two corners, all ends',p,[('right',3),('one wrong',2),('one right',1),('wrong',0)],x,tp)
if w=='five':
    for own in (True,False):
        N,S,t,C=five(own); p=PK(N,S,t,carr=C,quarter=True,mx=int(sys.argv[2]))
        for x in (3.,6.,12.):
            for tp in (.75,-.75): run('five corners, %s, at most %s ends'%('own directions' if own else 'one frame',sys.argv[2]),p,lab(5),x,tp)
if w=='box':
    p=PK(*ports(2,(0,0,1,1)),mx=99)
    for x in (3.,6.,12.):
        for tp in (.75,-.75): run('four corners, all ends',p,lab(4),x,tp)
if w=='eight':
    p=PK(*ports(4,(0,1,2,3)),mx=4)
    for x in [float(z) for z in (sys.argv[2].split(',') if len(sys.argv)>2 else ('3','6','12'))]:
        for tp in (.75,-.75): run('eight corners, walls of four, at most 4 ends',p,lab(8),x,tp)
