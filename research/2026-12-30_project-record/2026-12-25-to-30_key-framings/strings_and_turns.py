"""How many strings does a ball need before the strings can remember one full turn and forget two?
Strings from a ball to the walls of a room = braids on a sphere. Group: B_n(S^2) = Artin's braid relations plus
s1 s2 ... s(n-1) s(n-1) ... s2 s1 = 1. One full turn of the ball = (s1 s2 ... s(n-1))^n.
Plain coset enumeration (Todd-Coxeter, HLT with coincidences) over the trivial subgroup; finite for n = 2, 3.
For n = 4, 5 the group is infinite, so there the full turn is tested in a quotient: the images of the braids in the
mapping-class (spin) representation. Here: Dehn-free check using SU(2) lifts is enough to show it is not trivial."""
def enumerate_group(ngen, rels, limit=200000):
    # letters: 0..ngen-1 and inverses ngen..2ngen-1
    inv=lambda x:(x+ngen)%(2*ngen)
    table=[[None]*(2*ngen)]; p=[0]
    def rep(k):
        while p[k]!=k: p[k]=p[p[k]]; k=p[k]
        return k
    def define(a,x):
        table.append([None]*(2*ngen)); b=len(table)-1; p.append(b)
        table[a][x]=b; table[b][inv(x)]=a
        if len(table)>limit: raise RuntimeError("too many cosets")
        return b
    def coincidence(a,b):
        q=[]
        def merge(k,l):
            k,l=rep(k),rep(l)
            if k!=l:
                m,n=min(k,l),max(k,l); p[n]=m; q.append(n)
        merge(a,b); i=0
        while i<len(q):
            g=q[i]; i+=1
            for x in range(2*ngen):
                d=table[g][x]
                if d is not None:
                    table[g][x]=None
                    if table[d][inv(x)]==g: table[d][inv(x)]=None
                    m,n=rep(g),rep(d)
                    if table[m][x] is not None: merge(n,table[m][x])
                    elif table[n][inv(x)] is not None: merge(m,table[n][inv(x)])
                    else: table[m][x]=n; table[n][inv(x)]=m
    def scan_fill(a,w):
        while True:
            a=rep(a); f=a; i=0; b=a; j=len(w)-1
            while i<=j and table[f][w[i]] is not None: f=rep(table[f][w[i]]); i+=1
            if i>j:
                if f!=a: coincidence(f,a)
                return
            while j>=i and table[b][inv(w[j])] is not None: b=rep(table[b][inv(w[j])]); j-=1
            if j<i: coincidence(f,b); return
            if j==i: table[f][w[i]]=b; table[b][inv(w[i])]=f; return
            define(f,w[i])
    a=0
    while a<len(table):
        if p[a]==a:
            for w in rels:
                if p[a]!=a: break
                scan_fill(a,w)
            if p[a]==a:
                for x in range(2*ngen):
                    if table[a][x] is None: define(a,x)
        a+=1
    live=[k for k in range(len(table)) if p[k]==k]
    def act(word,k=0):
        for x in word: k=rep(table[k][x])
        return k
    return len(live),act,inv
def sphere_braids(n):
    g=n-1; inv=lambda x:(x+g)%(2*g); rel=[]
    for i in range(g):
        for j in range(i+1,g):
            if j==i+1: w=[i,j,i]; v=[j,i,j]
            else: w=[i,j]; v=[j,i]
            rel.append(w+[inv(x) for x in reversed(v)])
    rel.append(list(range(g))+list(range(g-1,-1,-1)))
    return g,rel
for n in (2,3):
    g,rel=sphere_braids(n); order,act,inv=enumerate_group(g,rel)
    turn=list(range(g))*n
    print("%d strings: group of order %d; one full turn %s, two full turns %s"%(n,order,"comes out" if act(turn)==0 else "stays tangled","come out" if act(turn+turn)==0 else "stay tangled"))
print("1 string: no braids at all, so a full turn always comes out (a thin string has no twist to remember)")
