"""Levin and Wen's test on the switches as they are. Corner i with three seams to j,k,l. Each corner has its own switches (seams, end up, end down), all flips at one corner anticommute, flips at different corners commute.
A step j->i of an end with spin s: flips s and the seam's switch at both corners. Then t_il t_ki t_ij against t_ij t_ki t_il."""
import numpy as np, scipy.sparse as sp, itertools
corner={'i':['up','dn','j','k','l'],'j':['up','dn','i'],'k':['up','dn','i'],'l':['up','dn','i']}
order=[(c,m) for c in 'ijkl' for m in corner[c]]; ix={k:n for n,k in enumerate(order)}; B=len(order); D=1<<B; st=np.arange(D)
def flip(c,m,want=None):
    """flip switch m at corner c, minus for every switch of that corner that is on and stands before it; want 1: only off to on, 0: only on to off"""
    b=ix[c,m]; s=np.ones(D); on=(st>>b)&1
    for q in corner[c]:
        if ix[c,q]<b: s*=1-2*((st>>ix[c,q])&1)
    if want is not None: s=s*(on==1-want)
    return sp.csr_matrix((s,(st^(1<<b),st)),shape=(D,D))
def step(to,fr,s): return flip(to,fr)@flip(to,s,1)@flip(fr,to)@flip(fr,s,0)
T=lambda a,b: step(a,b,'up')+step(a,b,'dn')
g=[flip('i',m) for m in corner['i']]; print("five flips at one corner all count a minus against each other:",all(abs(a@b+b@a).max()<1e-12 for a,b in itertools.combinations(g,2)))
n=sum(((st>>ix[c,s])&1) for c in 'ijkl' for s in ('up','dn')); 
def compare(name,L,R,states):
    P=sp.diags(states.astype(float)); L,R=(L@P).tocsr(),(R@P).tocsr(); f=lambda X: float(np.sqrt(abs(X.multiply(X.conj()).sum()))); print("%-58s |L| %.3f |R| %.3f |L+R| %.3f |L-R| %.3f"%(name,f(L),f(R),f(L+R),f(L-R)))
at=lambda c: ((st>>ix[c,'up'])&1)+((st>>ix[c,'dn'])&1)
two=(n==2)&(at('j')==1)&(at('l')==1)&(at('i')==0)
for s in ('up','dn'): compare("both spins "+s,step('i','l',s)@step('k','i',s)@step('i','j',s),step('i','j',s)@step('k','i',s)@step('i','l',s),two)
L,R=T('i','l')@T('k','i')@T('i','j'),T('i','j')@T('k','i')@T('i','l'); compare("spins free, one end at j and one at l",L,R,two)
# swap the two spins at i and k after R
a=1<<ix['i','up'];b=1<<ix['i','dn'];c=1<<ix['k','up'];d=1<<ix['k','dn']
si,sk=(st&(a|b)),(st&(c|d)); new=st&~(a|b|c|d); new=new|np.where(sk&c,a,0)|np.where(sk&d,b,0)|np.where(si&a,c,0)|np.where(si&b,d,0)
# signs of the switches follow the order at each corner; up and down stand first, one end only, so the swap carries none
SW=sp.csr_matrix((np.ones(D),(new,st)),shape=(D,D)); compare("the same, the two spins put back after R",L,SW@R,two)
z=(n==3)&(at('j')==1)&(at('l')==1)&(at('i')==1); compare("an end already at i, spins free (then i can hold two)",L,R,z); compare("   all states",L,R,np.ones(D,bool))
