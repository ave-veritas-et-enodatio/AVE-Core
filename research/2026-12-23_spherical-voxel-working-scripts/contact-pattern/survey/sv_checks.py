# Checks for the survey of published results (2026-12-22). Arithmetic and
# eigenvalues of a fixed 4x4 matrix only.
import numpy as np, json, itertools, math
# --- 1. srs (K4 crystal) one-orbital nearest-neighbour hop matrix; cubic cell side a
a = 2.0
base = np.array([[1,1,1],[3,7,5],[5,3,7],[7,5,3]])/8.0*a
bcc = [np.array(v)*a for v in [(0,0,0),(.5,.5,.5)]]
# all sites in a block, to find neighbours
pts=[]
for n in itertools.product(range(-2,3),repeat=3):
    for c in bcc:
        for s,b in enumerate(base):
            pts.append((s, b+c+np.array(n)*a))
d_nn = a*math.sqrt(2)/4
nbrs={s:[] for s in range(4)}
for s,b in enumerate(base):
    for (s2,p) in pts:
        r=p-b
        if abs(np.linalg.norm(r)-d_nn)<1e-9: nbrs[s].append((s2,r))
assert all(len(v)==3 for v in nbrs.values()), {k:len(v) for k,v in nbrs.items()}
def M(k):
    m=np.zeros((4,4),complex)
    for s in range(4):
        for s2,r in nbrs[s]:
            m[s,s2]+=np.exp(1j*np.dot(k,r))
    return m
G=np.zeros(3); H=np.array([2*np.pi/a,0,0]); P=np.array([np.pi/a]*3)
out={}
for name,k in [('Gamma',G),('H',H),('P',P)]:
    out[name]=np.round(np.linalg.eigvalsh(M(k)),9).tolist()
# slopes: |dE/dk| along three directions near P (twofold at +sqrt3) and near Gamma (threefold at -1)
def slopes(k0,level,dirs,q=1e-4):
    res=[]
    for dvec in dirs:
        dvec=np.array(dvec,float); dvec/=np.linalg.norm(dvec)
        e=np.linalg.eigvalsh(M(k0+q*dvec))
        near=sorted(e,key=lambda x:abs(x-level))
        res.append(max(abs(x-level) for x in near[: (2 if abs(level)>1.5 else 3)])/q)
    return res
dirs=[(1,0,0),(1,1,0),(1,1,1),(1,2,3)]
out['slope_P_per_k_a2']=slopes(P,math.sqrt(3),dirs)
out['slope_Gamma_per_k_a2']=slopes(G,-1.0,dirs)
out['d_nn_for_a2']=d_nn
out['slope_P_in_t_d']=[x/d_nn for x in out['slope_P_per_k_a2']]
out['slope_Gamma_in_t_d']=[x/d_nn for x in out['slope_Gamma_per_k_a2']]
out['published_P_slope_a2']=1/(2*math.sqrt(3)); out['published_Gamma_slope_a2']=0.5
# --- 2. slip formula (Rastelli, Pop, Hekking arXiv:1201.0539 Eq. 1) against the exact ring of ten
lock=json.load(open('/mnt/project-files/contact-pattern/cluster/lock.json'))
def nu0(EJ,EC): return 4/math.sqrt(math.pi)*(8*EJ**3*EC)**0.25*math.exp(-math.sqrt(8*EJ/EC))
N=10; rows=[]
for ju in [1/6,0.5,1.0,2.0]:
    U=1.0; J=ju*U
    flux=N*J*(1-math.cos(math.pi/N))
    r={}
    for lab,EC in [('EC=U/4 (two islands move)',U/4),('EC=U (used in the failed expectation)',U),('EC=U/8',U/8)]:
        r[lab]=2*N*nu0(J,EC)/flux
    rows.append((ju,r))
out['slip_ratio_formula']=rows
out['lock_keys']=list(lock.keys())[:12] if isinstance(lock,dict) else str(type(lock))
# --- 3. running of the coupling between grain and electron scale (one loop, standard, from memory)
lam=7.7e14; L=math.log(lam)
out['ln_ratio']=L; out['d_inv_alpha_scalar']=L/(6*math.pi); out['d_inv_alpha_dirac']=2*L/(3*math.pi)
out['landau_ln_scalar']=6*math.pi*137.036
out['closeness']=(1/lam)**2
# --- 4. chain transition in this branch's terms (E_0 = U/8, E_J = J)
out['JU_c_RPH_C0']=4.16/8; out['JU_c_BD']=128/math.pi**2/8; out['JU_c_Korshunov_form']=32/math.pi**2/8
out['alpha_exponent_at_JU']={ju: math.pi*math.sqrt(ju) for ju in [0.5,1,2]}
print(json.dumps(out,indent=1,default=str))
json.dump(out,open('sv_checks.json','w'),indent=1,default=str)
