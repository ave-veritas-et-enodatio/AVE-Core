# own rank sum: settings, renames that do something, what's left. Own layout, own finite renaming directions
import numpy as np
rng=np.random.default_rng(5)
def H(n):
    o=[]
    for i in range(n):
        for j in range(i,n):
            for z in ((1,) if i==j else (1,1j)):
                m=np.zeros((n,n),complex); m[i,j]=z; m[j,i]=np.conj(z); o.append(1j*m)
    return o
def cx(n): return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
def run(n,kind,theta=False):
    # fields: Q u d L e (N). tables: Yu(Q,u) Yd(Q,d) Ye(L,e) + neutrinos
    fields=['Q','u','d','L','e']+(['N'] if kind!='twin' else [])
    Yu,Yd,Ye=cx(n),cx(n),cx(n); Yn=cx(n)
    if kind=='twin': Yn=Yn+Yn.T
    M=cx(n);M=M+M.T
    iu=np.triu_indices(n)
    def vec(a,b,c,d,m,th):
        v=[a.ravel(),b.ravel(),c.ravel(),d[iu] if kind=='twin' else d.ravel()]+([m[iu]] if kind=='heavy' else [])
        v=np.concatenate(v); v=np.concatenate([v.real,v.imag]); return np.append(v,th) if theta else v
    settings=len(vec(Yu,Yd,Ye,Yn,M,0))+6
    T=[]
    for f in fields:
        for g in H(n):
            O=np.zeros((n,n),complex); q={x:(g if x==f else O) for x in fields}; q.setdefault('N',O)
            dn=q['L'].conj().T@Yn+(Yn@q['L'].conj() if kind=='twin' else Yn@q['N'])
            th=np.trace(2*q['Q']-q['u']-q['d']).imag   # turning quarks' halves shifts color's angle
            T.append(vec(q['Q'].conj().T@Yu+Yu@q['u'],q['Q'].conj().T@Yd+Yd@q['d'],q['L'].conj().T@Ye+Ye@q['e'],dn,q['N'].T@M+M@q['N'],th))
    s=np.linalg.svd(np.array(T),compute_uv=False); r=int((s>1e-9*s[0]).sum()); return settings,len(T),r,settings-r
for n in (1,2,3,4): print('copies',n,'settings, renames tried, renames that do something, left',run(n,'plain'))
print('color angle in',run(3,'plain',True)); print('own twins',run(3,'twin')); print('three heavy partners',run(3,'heavy')); print('heavy + color angle',run(3,'heavy',True)); print('twins + color angle',run(3,'twin',True))
