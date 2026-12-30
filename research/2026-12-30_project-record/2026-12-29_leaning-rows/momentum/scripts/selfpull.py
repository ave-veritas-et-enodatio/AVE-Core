"""What would lost waves do to the lean themselves, if the maker followed Einstein's law for them, too?  Round hole, rows' form with lean v(r) inward and clock rate N(r):
ds^2 = -N^2 dT^2 + (dr + N v dT)^2 + r^2 dOmega.  Exact algebra (sympy), G = c = 1."""
import sympy as sp
T,r,th,ph=sp.symbols('T r theta phi',positive=True); N=sp.Function('N')(r); v=sp.Function('v')(r); x=[T,r,th,ph]
g=sp.Matrix([[-N**2+N**2*v**2,N*v,0,0],[N*v,1,0,0],[0,0,r**2,0],[0,0,0,r**2*sp.sin(th)**2]]); gi=sp.simplify(g.inv())
Ga=[[[sum(gi[a,d]*(sp.diff(g[d,b],x[c])+sp.diff(g[d,c],x[b])-sp.diff(g[b,c],x[d])) for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
def Ric(b,c): return sp.simplify(sum(sp.diff(Ga[a][b][c],x[a])-sp.diff(Ga[a][b][a],x[c])+sum(Ga[a][a][d]*Ga[d][b][c]-Ga[a][c][d]*Ga[d][b][a] for d in range(4)) for a in range(4)))
R=sp.Matrix(4,4,lambda i,j:Ric(i,j)); Rs=sp.simplify(sum(gi[i,j]*R[i,j] for i in range(4) for j in range(4))); G=sp.simplify(R-g*Rs/2)
n=sp.Matrix([1/N,-v,0,0])                         # who falls with the rain: dr/dT = -N v
er=sp.Matrix([0,1,0,0]); kil=sp.Matrix([1/N,0,0,0])
q=lambda a,b: sp.simplify((a.T*G*b)[0])
rho=q(n,n); j=-q(n,er)                              # 8 pi x local energy, 8 pi x local momentum outward
e=q(n,kil)                                          # 8 pi x energy as the whole hole counts it (beat K), per volume
m=r*v**2/2
print('norm of the falling watcher:',sp.simplify((n.T*g*n)[0]))
print('energy as the hole counts it x r^2/2 =',sp.simplify(e*r**2/2),'   m\' =',sp.simplify(sp.diff(m,r)),'   same:',sp.simplify(e*r**2/2-sp.diff(m,r))==0)
print('it is rho - v j:',sp.simplify(e-(rho-v*j))==0)
print('N\'/N from the momentum: r j/(2 v) =',sp.simplify(j*r/(2*v)))
