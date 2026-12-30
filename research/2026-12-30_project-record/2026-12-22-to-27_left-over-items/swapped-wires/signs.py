"""Which signs do the nets with a gyrator in every crossing have, and how many light ends come at a balance? Film backwards twice, line turned round twice, mirror against both."""
import sys
sys.path.insert(0,'/tmp/work/swap'); sys.argv=['x']
import numpy as np, gyro as gy
from gyro import lp, co, table, pl, net, n
jo=lp.jo; E=np.array([[0,-1],[1,0]]); one=np.eye(n)
M=co.mirror(net.x,net.z); kk=[np.array([.3,-.2,.5]),np.array([1.1,.4,-.7])]
for trade,name in (((1,0),"walls trade"),((0,1),"seams trade"),((1,1),"every step trades")):
    for sign in (1,-1):
        fs=[net.fold(table(pl,p,sign,trade,1.,.6,1.3)) for p in (0.,2.2)]
        res=[]
        for eh in (1,-1):                                                     # film: holes with the same or the other sign
            U=np.kron(np.diag([1,eh]),np.kron(E,one)); miss=max(np.abs(U@f.at(-k).conj()@U.T-f.at(k)).max() for f in fs for k in kk)
            if miss<1e-9: res.append(("film",eh,U,(U@U.conj())[0,0]))
        for s2 in (1,-1):
            for b1 in (1,-1):
                for b2 in (1,-1):                                             # turned round: plus in wire 1,2 to minus in wire 1,2
                  for wire in (0,1):
                    w=np.eye(2) if wire==0 else np.array([[0,1],[1,0]])
                    a=np.kron(w@np.diag([1,s2]),one); b=np.kron(w@np.diag([b1,b2]),one); X=np.block([[np.zeros((2*n,2*n)),a],[b,np.zeros((2*n,2*n))]])
                    miss=max(np.abs(X@f.at(-k).conj()@X.T+f.at(k)).max() for f in fs for k in kk)
                    if miss<1e-9: res.append(("round",(s2,b1,b2,wire),X,np.unique(np.round((X@X.conj()).diagonal(),6))))
        mm=max(np.abs(M@f.at(-k)@M.conj().T-f.at(k)).max() for f in fs for k in kk)
        films=[r for r in res if r[0]=="film"]; rounds=[r for r in res if r[0]=="round"]
        print(name,"| like signs" if sign>0 else "| extra minus","| mirror kept, miss %.1e"%mm,"| film twice",[(r[1],r[3]) for r in films])
        for r in rounds:
            X=r[2]; S=films[0][2]@X.conj() if films else None
            ms=None
            if S is not None:
                A=M@S@M.conj().T; ms="plus" if np.abs(A-S).max()<1e-9 else "minus" if np.abs(A+S).max()<1e-9 else "neither"
            print("     line turned round",r[1],"twice counts",r[3],"| mirror and (film with turned round):",ms)
