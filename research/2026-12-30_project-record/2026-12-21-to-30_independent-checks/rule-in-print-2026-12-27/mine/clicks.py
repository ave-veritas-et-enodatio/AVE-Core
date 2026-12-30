"""Clicks at one corner as 2x2 matrices. Which pairs of turns obey the braid rule, what group, what the four ports give, where the golden ratio stands."""
import numpy as np, itertools
s=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex); I=np.eye(2)
n=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/3**.5
T=lambda v,deg: np.cos(np.radians(deg)/2)*I-1j*np.sin(np.radians(deg)/2)*np.tensordot(v,s,1)
br=lambda A,B: np.abs(A@B@A-B@A@B).max()<1e-9
eq=lambda A,B: np.abs(A-B).max()<1e-9
Q=[T(v,120) for v in n]; D=lambda A: A.conj().T
print("forward with forward:",{br(Q[a],Q[b]) for a in range(4) for b in range(4) if a!=b}," forward with back:",{br(Q[a],D(Q[b])) for a in range(4) for b in range(4) if a!=b})
def group(g,most=2000):
    G=[I]; k=0
    while k<len(G) and len(G)<most:
        for h in g:
            x=G[k]@h
            if not any(np.abs(x-y).max()<1e-7 for y in G): G.append(x)
        k+=1
    return G
print("group of two clicks:",len(group(Q[:2])),"of four:",len(group(Q)))
A,B=Q[0],Q[1]; x,y=A@B@A,A@B
print("A forward, B forward: (ABA)^2 = -1:",eq(x@x,-I)," (AB)^3 = -1:",eq(y@y@y,-I),"A^3 = -1:",eq(A@A@A,-I),"trace of ABA, AB:",np.round([np.trace(x).real,np.trace(y).real],6))
out=[D(Q[a])@Q[b] for a,b in itertools.permutations(range(4),2)]; print("in by one port, out by another: trace",{round(np.trace(o).real,9) for o in out},"group",len(group(out)))
L={(a,b):D(Q[a])@Q[b] for a,b in itertools.permutations(range(4),2)}
for (p,q) in (((0,1),(2,3)),((0,1),(3,2)),((0,1),(0,2)),((0,1),(1,2)),((0,2),(1,3))):
    X,Y=L[p],L[q]; print("lines",p,q,"commute" if eq(X@Y,Y@X) else "count a minus" if eq(X@Y,-Y@X) else "neither")
# any two equal turns: braid rule exactly when cos^2 + sin^2 cos g = 1/2 (g between the axes, both forward), or the turns are the same
rng=np.random.default_rng(0); bad=0
for _ in range(400):
    phi=rng.uniform(5,355); c,si=np.cos(np.radians(phi/2)),np.sin(np.radians(phi/2)); cg=(c*c-0.5)/si**2
    for z in (cg,rng.uniform(-1,1)):
        if abs(z)>1: continue
        a=T(np.array([0,0,1.]),phi); b=T(np.array([np.sqrt(1-z*z),0,z]),phi); bad+=br(a,b)!=(abs(c*c-si*si*z-.5)<1e-9)
print("rule cos^2(phi/2) - sin^2(phi/2) cos g = 1/2 broken in",bad,"of some 700 tries")
for k in (2,3,4,5,6,8,10,10**6):
    # level k, spin one-half: the two values of a crossing stand as -q : 1 (ratio), q=exp(2 pi i/(k+2)); as a turn: phi = 180 - 360/(k+2)
    phi=180-360/(k+2) if k>1 else 60.; c2=np.cos(np.radians(phi/2))**2; cg=(c2-0.5)/(1-c2); a=T(np.array([0,0,1.]),phi); b=T(np.array([np.sqrt(max(0,1-cg*cg)),0,cg]),phi) if abs(cg)<=1 else None
    print("level",k,"turn %.2f, axes at %.2f degrees (cos %.6f)"%(phi,np.degrees(np.arccos(np.clip(cg,-1,1))),cg),"braid",None if b is None else br(a,b),"group",None if b is None else len(group([a,b],400)))
print("golden: cos g = 2-root5 =",2-5**.5)
print("tetrahedral ports: turn that braids, both forward (cos -1/3): %.2f degrees; one forward, one back (cos 1/3 for the turned axis): %.2f"%tuple(2*np.degrees(np.arccos(((0.5+z)/(1+z))**.5)) for z in (-1/3,1/3)))
# what an end can really do at one corner: forward and back in turn
S=[D(Q[b])@Q[a] for a,b in itertools.permutations(range(4),2)]; print("forward by a then back by b: all half turns",all(eq(x@x,-I) for x in S))
P=lambda w: np.linalg.multi_dot([Q[a] if e>0 else D(Q[a]) for a,e in w])
print("a b- a b- = -1:",eq(P([(0,1),(1,-1)]*2),-I),"; three times (the closed braid of three linked rings):",np.round(np.trace(P([(0,1),(1,-1)]*3)).real,6))
print("three clicks by one port, all forward = one full turn = -1:",eq(P([(0,1)]*3),-I),"; six = home")
