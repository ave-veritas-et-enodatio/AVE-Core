"""Mine: a lost wave's inertia for several ways of laying Einstein's moving hole on the rows. Uses the author's own shell average (mov_shell.shell), only the fields are swapped.
Rest hole: ds^2=-dT^2+(dX-V dT)^2. Inside (r<R): t = gamma T, z = u t + h Z  (rain time carried along; exact form of the same hole). Far outside it has to turn over into the boosted form; no lost wave is out there.
lean = V_perp/gamma, u + h V_z/gamma ; N = 1/gamma ; g^ij = diag(1,1,h^2)."""
import sys, numpy as np
sys.path.insert(0,'.')
import mov_shell as M
old=M.fields
def carried(hfun):
    def fields(y,u,dim=3,**kw):
        g=1/np.sqrt(1-u*u); h=hfun(u); X=y.copy(); X[:,-1]/=h; r=np.sqrt((X**2).sum(1)); V=-X*(M.lean(r,**kw)/r)[:,None]
        b=V/g; b[:,-1]=u+h*V[:,-1]/g; G=np.zeros((len(y),dim,dim))
        for i in range(dim): G[:,i,i]=1.
        G[:,-1,-1]=h*h; return np.full(len(y),1/(g*g)),b,G
    return fields
def rigid(y,u,dim=3,**kw):
    r=np.sqrt((y**2).sum(1)); V=-y*(M.lean(r,**kw)/r)[:,None]; G=np.zeros((len(y),dim,dim))
    for i in range(dim): G[:,i,i]=1.
    return np.ones(len(y)),V,G
ways={'boosted, slants by sin k':old,'rain time kept, not squeezed':carried(lambda u:1.),'rain time kept, squeezed':carried(lambda u:np.sqrt(1-u*u)),'rigid':rigid}
for name,f in ways.items():
    M.fields=f
    for vm in (1.5,1.2,1.05):
        r=[]
        for s in range(1,4):
            try: x=M.shell(0.05,2**14,3,0,seed=s,vmax=vm); r.append(x[0]/0.05)
            except Exception as e: r.append(np.nan); print(e)
        r=np.array(r); print('%-32s largest lean %.2f: %+.3f +- %.3f'%(name,vm,r.mean(),r.std()/2**.5),flush=True)
