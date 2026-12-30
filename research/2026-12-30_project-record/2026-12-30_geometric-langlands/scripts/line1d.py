"""Round trip in one dimension: electrons with exclusion on a ring, against a plain coil-and-capacitor line.
Energies in units of h v / length. Counts are whole numbers, compared level by level (levels in quarters)."""
from collections import defaultdict
TOP=20                      # highest level compared, in units of h v / length
Q=4*TOP                     # work in quarters
def mul(A,B):
    C=defaultdict(int)
    for (n1,j1,e1),a in A.items():
        for (n2,j2,e2),b in B.items():
            if e1+e2<=Q: C[(n1+n2,j1+j2,e1+e2)]+=a*b
    return C
# electrons: right movers and left movers, levels at 1/2, 3/2, ... each holding one or none (particles and holes)
F={(0,0,0):1}
for n in range(1,TOP+2):
    e=4*n-2
    if e>Q: break
    for (dn,dj) in ((1,1),(-1,-1),(1,-1),(-1,1)):   # right particle, right hole, left particle, left hole
        F=mul(F,{(0,0,0):1,(dn,dj,e):1})
# line: whole charge N, whole current count J, plus any number of quanta in every wave (right and left)
W={0:1}
for n in range(1,TOP+1):
    for _ in range(2):
        new=defaultdict(int)
        for e,a in W.items():
            k=0
            while e+4*n*k<=Q: new[e+4*n*k]+=a; k+=1
        W=new
def line(rule,scale=1.0):
    B=defaultdict(int)
    for N in range(-10,11):
        for J in range(-10,11):
            if not rule(N,J): continue
            e0=N*N*scale+J*J/scale           # (N^2/z + z J^2)/4 in quarters ; scale=1 is the line at h/2e^2
            for e,a in W.items():
                if e0+e<=Q: B[(N,J,round(e0+e,9))]+=a
    return B
def same(A,B):
    keys=set(A)|set(B); return sum(A.get(k,0)!=B.get(k,0) for k in keys),len(keys)
F={k:v for k,v in F.items() if v}
print("electrons: %d kinds of state (charge, current, energy) up to level %d, %d states"%(len(F),TOP,sum(F.values())))
for name,rule in (("charge and current counts both even or both odd",lambda N,J:(N-J)%2==0),("no such rule",lambda N,J:True),("opposite rule",lambda N,J:(N-J)%2==1)):
    B=line(rule); bad,tot=same(F,B)
    print(f"line at 12,906 ohm, {name}: {sum(B.values())} states, {bad} of {tot} entries differ")
B=line(lambda N,J:(N-J)%2==0,scale=1.05)
def bylevel(A):
    H=defaultdict(int)
    for (n,j,e),a in A.items(): H[(n,j,round(e,6))]+=a
    return H
bad,tot=same(bylevel(F),bylevel(B)); print(f"same rule, line 5 per cent off 12,906 ohm: {bad} of {tot} entries differ")
h=6.62607015e-34; e=1.602176634e-19
print("h/2e^2 = %.3f ohm"%(h/(2*e*e)))
