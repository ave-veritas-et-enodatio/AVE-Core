# Group checks for Grant's question of 2026-12-22 16:55Z. Fixed small matrices only.
import numpy as np, itertools, math, json
out={}
# ---- 1. quaternions as 2x2 matrices
I2=np.eye(2); qi=np.array([[1j,0],[0,-1j]]); qj=np.array([[0,1],[-1,0]],complex); qk=qi@qj
w=(I2+qi+qj+qk)/2
out['i_squared_is_minus1']=bool(np.allclose(qi@qi,-I2)); out['w_cubed_is_minus1']=bool(np.allclose(w@w@w,-I2))
def generate(gens,cap=400):
    els=[I2.astype(complex)]
    frontier=[I2.astype(complex)]
    while frontier and len(els)<cap:
        new=[]
        for e in frontier:
            for g in gens:
                p=e@g
                if not any(np.allclose(p,x,atol=1e-9) for x in els): els.append(p); new.append(p)
        frontier=new
    return els
G=generate([qi,w]); out['order_generated_by_i_and_w']=len(G)
tr=sorted(round(float(np.trace(g).real),6) for g in G)
out['trace_census']={str(t):tr.count(t) for t in sorted(set(tr))}
# Hurwitz units check: components all in {0,+-1} (8) or all +-1/2 (16)
def comps(g): return (g[0,0].real,g[0,0].imag,g[0,1].real,g[0,1].imag)
kinds=[tuple(sorted(abs(round(c,6)) for c in comps(g))) for g in G]
out['hurwitz_census']={str(k):kinds.count(k) for k in set(kinds)}
# other pairs with a^2=b^3: a full turn done twice / thrice: any half-turn and any third-turn in SU(2)
def su2(axis,ang):
    n=np.array(axis,float); n/=np.linalg.norm(n)
    return math.cos(ang/2)*I2-1j*math.sin(ang/2)*(n[0]*np.array([[0,1],[1,0]])+n[1]*np.array([[0,-1j],[1j,0]])+n[2]*np.array([[1,0],[0,-1]]))
a=su2((0.3,0.1,0.9),math.pi); b=su2((0.7,-0.2,0.4),2*math.pi/3)
out['any_half_turn_squared_minus1']=bool(np.allclose(a@a,-I2)); out['any_third_turn_cubed_minus1']=bool(np.allclose(b@b@b,-I2))
out['order_generated_by_generic_axes']=('more than 400' if len(generate([a,b]))>=400 else len(generate([a,b])))
# octahedral and icosahedral double groups also obey a^2=b^3=-1
c4=su2((0,0,1),math.pi/2); out['order_with_fourfold_added']=len(generate([qi,w,c4]))
# ---- 2. the tetrahedron graph (four sites, six contacts) with phase through its faces
#      = the srs net's hop matrix at one wave vector
a_c=4/math.sqrt(2)
base=np.array([[1,1,1],[3,7,5],[5,3,7],[7,5,3]])/8.0*a_c
lat=[np.array(n)*a_c+np.array(c)*a_c for n in itertools.product(range(-2,3),repeat=3) for c in [(0,0,0),(.5,.5,.5)]]
nb={s:[] for s in range(4)}
for s in range(4):
    for s2 in range(4):
        for Lv in lat:
            r=base[s2]+Lv-base[s]
            if abs(np.linalg.norm(r)-1)<1e-9: nb[s].append((s2,r))
assert all(len(v)==3 for v in nb.values())
out['each_site_touches_the_other_three_once']=all(sorted(x[0] for x in nb[s])==[t for t in range(4) if t!=s] for s in range(4))
def M(k):
    m=np.zeros((4,4),complex)
    for s in range(4):
        for s2,r in nb[s]: m[s,s2]+=np.exp(1j*np.dot(k,r))
    return m
pts={'zone centre':np.zeros(3),'H':np.array([2*np.pi/a_c,0,0]),'P':np.array([np.pi/a_c]*3),'minus P':-np.array([np.pi/a_c]*3)}
faces=[(0,1,2),(0,2,3),(0,3,1),(1,3,2)]
# orient the four faces consistently (outward) using the tetrahedron of the four neighbours' images around their centroid is not needed:
# with labels 0..3 the faces (0,1,2),(0,2,3),(0,3,1),(1,3,2) are consistently oriented on the abstract tetrahedron.
fl={}
for name,k in pts.items():
    m=M(k); ev=np.round(np.linalg.eigvalsh(m),6).tolist()
    ph=[round(float(np.angle(m[i,j]*m[j,l]*m[l,i])/(2*np.pi)),6) for (i,j,l) in faces]
    fl[name]=dict(levels=ev,turns_through_each_face=ph,sum_of_turns=round(sum(ph),6))
out['tetrahedron_with_phase']=fl
# abstract check: K4 with a quarter turn per face
def K4(phi):
    m=np.zeros((4,4),complex)
    # gauge: put phases on edges so each consistently oriented face has flux phi
    th={(0,1):0,(1,2):0,(2,0):phi,(0,3):0,(2,3):phi,(3,1):2*phi}
    for (i,j),t in th.items(): m[i,j]=np.exp(1j*t); m[j,i]=np.exp(-1j*t)
    fluxes=[np.angle(m[i,j]*m[j,l]*m[l,i]) for (i,j,l) in faces]
    return m,fluxes
for nm,phi in [('quarter turn per face',math.pi/2),('no phase',0.0),('half turn per face',math.pi)]:
    m,f=K4(phi); out['K4 '+nm]=dict(levels=np.round(np.linalg.eigvalsh(m),6).tolist(),face_turns=[round(float(x/(2*np.pi)),4) for x in f])
# ---- 3. how the net's own turns act on the pair of waves at P
def find_ops():
    ops=[]
    rots=[]
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1,-1),repeat=3):
            R=np.zeros((3,3))
            for i in range(3): R[i,perm[i]]=signs[i]
            if abs(np.linalg.det(R)-1)<1e-9: rots.append(R)
    allsites=[b+Lv for Lv in lat for b in base]
    A=np.array(allsites)
    from scipy.spatial import cKDTree
    T=cKDTree(A)
    core=[b+Lv for Lv in lat[:0]]+[b for b in base]+[b+np.array([.5,.5,.5])*a_c for b in base]
    for R in rots:
        for j in range(4):
            for Lv in [np.zeros(3),np.array([.5,.5,.5])*a_c]:
                t=base[j]+Lv-R@base[0]
                ok=all(T.query(R@p+t)[0]<1e-8 for p in core)
                if ok:
                    # reduce t modulo the lattice: keep first found per R
                    if not any(np.allclose(R,o[0]) for o in ops): ops.append((R,t))
    return ops
ops=find_ops(); out['proper_turns_of_the_net']=len(ops)
kP=pts['P']
def sub_of(x):
    for s in range(4):
        v=(x-base[s])/a_c
        for c in [(0,0,0),(.5,.5,.5)]:
            u=v-np.array(c)
            if np.allclose(u,np.round(u),atol=1e-8): return s
    raise ValueError
def D(R,t,k):
    Rk=R@k
    Gv=(Rk-k)/(2*np.pi/a_c)
    if not (np.allclose(Gv,np.round(Gv),atol=1e-8) and int(round(Gv.sum()))%2==0): return None
    Dm=np.zeros((4,4),complex)
    Rinv=R.T
    for sp in range(4):
        y=Rinv@(base[sp]-t); s=sub_of(y)
        Dm[sp,s]=np.exp(1j*np.dot(k,y-base[sp]))
    return Dm
m=M(kP); ev,evec=np.linalg.eigh(m)
little=[]
for R,t in ops:
    Dm=D(R,t,kP)
    if Dm is None: continue
    assert np.allclose(Dm@m,m@Dm,atol=1e-8), 'not a symmetry'
    little.append((R,t,Dm))
out['turns_that_keep_P']=len(little)
def axis_angle(R):
    ang=math.degrees(math.acos(max(-1,min(1,(np.trace(R)-1)/2)))); return round(ang)
out['turn_angles_keeping_P']=sorted(axis_angle(R) for R,t,Dm in little)
res={}
for lab,sel in [('upper pair',ev>1),('lower pair',ev<-1)]:
    V=evec[:,sel]
    U=[(R,V.conj().T@Dm@V) for R,t,Dm in little]
    # normalise to determinant one
    Un=[(R,u/np.sqrt(np.linalg.det(u))) for R,u in U]
    halves=[(R,u) for R,u in Un if axis_angle(R)==180]; thirds=[(R,u) for R,u in Un if axis_angle(R)==120]
    r=halves[0][1]; r2=halves[1][1]; s=thirds[0][1]
    if np.trace(s).real<0: s=-s
    comm=r@r2@np.linalg.inv(r)@np.linalg.inv(r2)
    Gp=generate([r,s])
    trc=sorted(round(float(np.trace(g).real),6) for g in Gp)
    res[lab]=dict(half_turn_squared=round(float((r@r)[0,0].real),6),third_turn_cubed=round(float((s@s@s)[0,0].real),6),
        two_half_turns_in_either_order=round(float(comm[0,0].real),6),order_generated=len(Gp),
        trace_census={str(t):trc.count(t) for t in sorted(set(trc))})
out['pair_at_P']=res
# same at the zone centre's threefold level: half-turns commute
mG=M(pts['zone centre']); evG,vG=np.linalg.eigh(mG); V=vG[:,evG<0]
UG=[]
for R,t in ops:
    Dm=D(R,t,pts['zone centre'])
    if Dm is not None and axis_angle(R)==180 and np.allclose(np.abs(R),np.eye(3)): UG.append(V.conj().T@Dm@V)
c=UG[0]@UG[1]@np.linalg.inv(UG[0])@np.linalg.inv(UG[1]); out['zone_centre_half_turns_commutator_is_identity']=bool(np.allclose(c,np.eye(3),atol=1e-8))
json.dump(out,open('ten_group.json','w'),indent=1,default=str)
print(json.dumps(out,indent=1,default=str))
