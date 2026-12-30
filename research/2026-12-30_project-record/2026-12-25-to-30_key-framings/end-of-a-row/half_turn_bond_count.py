"""How many light electrons does a bond give that turns an electron's end by exactly half a turn
at every crossing? Neat foam (Kelvin's: 14 neighbours, 8 across hexagons, 6 across squares).

A half turn about the way of the step d is exp(-i pi s.d/2) = -i s.d (s = Pauli matrices).
Moves only:  H(k) = sum_d t_d (-i s.d) exp(i k.d) = 2 sum_{7 pairs} t_d sin(k.d) s.d   = V(k).s
Every zero of V(k) is one light pair of halves (Weyl point). Its sign (det dV/dk) is its hand.
Then ends of both signs (+ and -), price E, unturned share u of the moves, pairs made across a wall
with a half turn: H = [[E - u*C(k), V.s],[V.s, -(E - u*C(k))]], so weight at a zero = |E - u C|.
"""
import numpy as np, itertools
hexa=[np.array(v)/2. for v in itertools.product((1,-1),repeat=3)]
hexa=[v for v in hexa if v[0]>0]                       # 4 pairs
squa=[np.array(v,float) for v in ((1,0,0),(0,1,0),(0,0,1))]  # 3 pairs
B=2*np.pi*np.array([[0,1,1],[1,0,1],[1,1,0]],float)     # reciprocal lattice of bcc (a=1)
def V(k,th,ts):
    out=np.zeros(3)
    for d in hexa: out+=2*th*np.sin(k@d)*d/np.linalg.norm(d)
    for d in squa: out+=2*ts*np.sin(k@d)*d/np.linalg.norm(d)
    return out
def J(k,th,ts):
    out=np.zeros((3,3))
    for d in hexa: out+=2*th*np.cos(k@d)*np.outer(d/np.linalg.norm(d),d)
    for d in squa: out+=2*ts*np.cos(k@d)*np.outer(d/np.linalg.norm(d),d)
    return out
def C(k,th,ts):
    return sum(2*th*np.cos(k@d) for d in hexa)+sum(2*ts*np.cos(k@d) for d in squa)
def red(k):
    f=np.linalg.solve(B.T,k); f-=np.floor(f+1e-7); f[np.abs(f-1)<1e-6]=0
    return f
def zeros(th,ts,n=12):
    found=[]
    for ijk in itertools.product(range(n),repeat=3):
        k=B.T@((np.array(ijk)+0.31)/n)
        for _ in range(60):
            v=V(k,th,ts); jj=J(k,th,ts)
            if abs(np.linalg.det(jj))<1e-12: break
            st=np.linalg.solve(jj,v); L=np.linalg.norm(st)
            k=k-st*min(1,0.6/max(L,1e-30))
            if np.linalg.norm(V(k,th,ts))<1e-12: break
        if np.linalg.norm(V(k,th,ts))<1e-10:
            f=red(k)
            if not any(np.linalg.norm((f-g+0.5)%1-0.5)<1e-4 for g,_ in found): found.append((f,k))
    return found
if __name__=='__main__':
    import sys
    n=int(sys.argv[1]) if len(sys.argv)>1 else 12
    for th,ts in ((1,.25),(1,1),(1,2)):
        z=zeros(th,ts,n); half=[1 for f,k in z if np.allclose((2*f+1e-6)%1,1e-6,atol=1e-4)]
        hands=[int(np.sign(np.linalg.det(J(k,th,ts)))) for f,k in z]
        levels=sorted(round(C(k,th,ts),3) for f,k in z)
        print(f"walls hex {th}, square {ts}: zeros {len(z)}, of them at the eight fixed waves {len(half)}, hands sum {sum(hands)} ({hands.count(1)}+,{hands.count(-1)}-)")
        print("    what an unturned share of the moves would win back at each (units of its own strength):",levels)
