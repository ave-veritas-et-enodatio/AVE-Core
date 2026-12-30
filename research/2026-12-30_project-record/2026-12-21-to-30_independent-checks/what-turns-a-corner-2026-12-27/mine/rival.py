"""rivals without a half unit. One corner, four seams pulled alike with h=1; a kind's own four signs eta_a anticommute (minus for unlike ends).
(1) each lit seam 'before' the crossed one counts a phase alpha (time runs one way for 0<alpha<180). (2) real strengths u + v*(sign of the lit seams before)."""
import numpy as np, itertools
X=np.array([[0,1],[1,0]],complex); Z=np.diag([1.,-1]).astype(complex); Y=1j*X@Z; I=np.eye(2); up=np.array([[0,0],[1,0]],complex)
def kron(*a):
    r=np.eye(1)
    for z in a: r=np.kron(r,z)
    return r
g=[kron(X,I),kron(Y,I),kron(Z,X),kron(Z,Y)]
def site(o,a): return kron(*[o if b==a else I for b in range(4)])
def win(ops): 
    H=sum(np.kron(o,1j*g4) if False else np.kron(o,g4) for o,g4 in zip(ops,g)); return np.linalg.eigvalsh(H)[-1]
def one(alpha,cyc=False):
    r=[]
    for a in range(4):
        ph=np.eye(16,dtype=complex)
        for b in range(a): ph=ph@site(np.diag([1,np.exp(1j*alpha)]),b)
        o=site(up,a)@ph; r.append(o+o.conj().T)
    return r
def two(u,v):
    r=[]
    for a in range(4):
        s=np.eye(16)
        for b in range(a): s=s@site(Z,b)
        r.append(site(X,a)@(u*np.eye(16)+v*s))
    return r
print("(1)",[ (d,round(win(one(np.radians(d))),4)) for d in (0,1,5,20,45,60,90,120,150,170,180)])
print("(2) u=cos,v=sin",[ (d,round(win(two(np.cos(np.radians(d)),np.sin(np.radians(d)))),4)) for d in (0,1,5,20,45,60,90)], "largest single strength u+v")
print("(2) u=1-s,v=s  ",[ (s,round(win(two(1-s,s)),4)) for s in (0,.01,.1,.3,.5,.7,1)])
