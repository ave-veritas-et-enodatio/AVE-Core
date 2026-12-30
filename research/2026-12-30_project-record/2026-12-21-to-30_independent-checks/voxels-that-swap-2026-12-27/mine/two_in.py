"""An electron and a positron in one new place of n corners whose inner steps are t (inner price = what they give back), between corners a = -1 for each sort; at one corner c. Lowest level of the two together, above twice the lowest of one."""
import numpy as np, itertools
def place(n): return list(itertools.combinations(range(n),2))
for n in (2,3,4):
    for a in (-1,):
        for c in (-1,1):
            S=place(n); D=n*n; H=np.zeros((D,D))
            # row order: corner 0 electron, corner 0 positron, corner 1 electron ... ; crossing signs from an ordered string of odd ends (a) with an extra sign for same-corner order if c != a
            pos=lambda i,k:2*i+k
            def amp(i,j,l,who):       # who=0: electron i->j, positron at l
                lo,hi=sorted((pos(i,who),pos(j,who))); s=-1 if lo<pos(l,1-who)<hi else 1
                return s
            for l in range(n):
                for (i,j) in S:
                    for (u,v) in ((i,j),(j,i)):
                        for who in (0,1):
                            s=amp(u,v,l,who)*(1 if not (c!=a) else (-1 if (l==u) ^ (l==v) and who==0 else 1)*1)
                            r=(u*n+l,v*n+l) if who==0 else (l*n+u,l*n+v); H[r[1],r[0]]-=s
            assert np.abs(H-H.T).max()==0; w=np.linalg.eigvalsh(H); print("corners",n,"sign at one corner",c,"lowest %.4f"%w[0],"twice one %.1f"%(-2*(n-1)),"extra %.4f steps, states %d"%(w[0]+2*(n-1),(w<w[0]+1e-9).sum()))
