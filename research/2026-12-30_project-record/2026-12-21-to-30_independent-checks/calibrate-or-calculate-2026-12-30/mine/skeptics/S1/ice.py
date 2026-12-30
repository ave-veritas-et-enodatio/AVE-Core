"""Own sum, written apart from A2's: yes-or-no links on a flat 4x4 net with the two-in-two-out rule.
Rule 1 flips a ring of four links (strength 1). Rule 2 charges u for each ring that can flip (same likenesses, same counts).
Dimensionless output: second step over first step above the lowest state, in the sector the lowest state sits in and over all."""
import itertools, numpy as np
L=4; H=lambda x,y:(x%L)+L*(y%L); W=lambda x,y:L*L+H(x,y); n=2*L*L
rows=[]                                   # build row by row: bits
S=[()]
def ok(s):
    for x in range(L):
        for y in range(L):
            if s[H(x,y)]+s[W(x,y)]-s[H(x-1,y)]-s[W(x,y-1)]!=0: return False
    return True
# vertical rows v[y] (4 bits) and horizontal rows h[y]: at (x,y): h[y][x]-h[y][x-1] = v[y-1][x]-v[y][x]
B=list(itertools.product((0,1),repeat=L)); T={}
for v0 in B:
    for v1 in B:
        for h in B:
            if all(h[x]-h[x-1]==v0[x]-v1[x] for x in range(L)): T.setdefault(v0,[]).append((v1,h))
st=[]
for v3 in B:
    for a,h0 in T[v3]:
        for b,h1 in T[a]:
            for c,h2 in T[b]:
                for d,h3 in T[c]:
                    if d==v3: st.append(h0+h1+h2+h3+a+b+c+d)
ix={s:i for i,s in enumerate(st)}; N=len(st); F=np.zeros((N,N)); K=np.zeros(N)
for s,i in ix.items():
    for x in range(L):
        for y in range(L):
            r=[H(x,y),W(x+1,y),H(x,y+1),W(x,y)]; b=[s[q] for q in r]
            if b in ([1,1,0,0],[0,0,1,1]):
                t=list(s)
                for q in r: t[q]^=1
                F[ix[tuple(t)],i]+=1; K[i]+=1
print('states',N)
for u in (0,.1,.3,-.1):
    e=np.linalg.eigvalsh(-F+u*np.diag(K)); g=e-e[0]; g=np.unique(np.round(g[g>1e-7],8)); print('second rule %5.2f: first step %.5f, second over first %.4f'%(u,g[0],g[1]/g[0]))
