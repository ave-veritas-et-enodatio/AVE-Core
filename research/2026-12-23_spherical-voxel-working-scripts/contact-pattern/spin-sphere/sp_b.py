# A spin on each sphere, reading B: the unit carries two states, turned by phi about each contact it crosses.
# Frozen note: commit 1d65bcb.  Levels of one unit (units t), stage 1: grid, checks B1-B4, overlaps.
import numpy as np, itertools, json, time
from br_dress import PRIM, PINV, BASE, A_CUBE
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.array([[1,0],[0,-1]],complex); I2=np.eye(2,dtype=complex)
nb=[]
for s in range(4):
    for s2 in range(4):
        for T in itertools.product(range(-2,3),repeat=3):
            r=BASE[s2]+np.array(T)@PRIM-BASE[s]
            if abs(np.linalg.norm(r)-1)<1e-9: nb.append((s,s2,r))
assert len(nb)==12
J=np.array([a for a,b,r in nb]); I=np.array([b for a,b,r in nb]); Rv=np.array([r for a,b,r in nb])     # r from sphere J to its neighbour I
NS=np.array([r[0]*sx+r[1]*sy+r[2]*sz for r in Rv])                                                   # r.sigma, 12 x 2 x 2
Brec=2*np.pi*PINV.T
def Hk(K,phi):
    """K: (m,3) wave vectors; returns (m,8,8).  Block (J,I) = - exp(-i phi/2 r.sigma) e^{+i k.r}, r from J to I."""
    K=np.atleast_2d(K); m=len(K); H=np.zeros((m,4,2,4,2),complex)
    U=np.cos(phi/2)*I2[None]-1j*np.sin(phi/2)*NS                  # 12 x 2 x 2
    ph=np.exp(1j*(K@Rv.T))                                        # m x 12
    for q in range(12): H[:,J[q],:,I[q],:]+=-ph[:,q,None,None]*U[q][None]
    return H.reshape(m,8,8)
def H4(K):
    K=np.atleast_2d(K); m=len(K); H=np.zeros((m,4,4),complex); ph=np.exp(1j*(K@Rv.T))
    for q in range(12): H[:,J[q],I[q]]+=-ph[:,q]
    return H
def levels(K,phi): return np.linalg.eigvalsh(Hk(K,phi))
PHI_DEG=np.array([-178.5+1.5*i for i in range(240)]); PHI=np.deg2rad(PHI_DEG)
NG=24; grid=np.array(list(itertools.product(range(NG),repeat=3))); KG=(grid/NG)@Brec
if __name__=='__main__':
    t0=time.time(); out={}
    # hermitian, and the plain levels at the named wave vectors
    Ht=Hk(KG[:50]+0.123,0.7); assert np.abs(Ht-Ht.conj().transpose(0,2,1)).max()<1e-14
    a=A_CUBE; named=dict(centre=np.zeros(3),H=2*np.pi/a*np.array([1.0,0,0]),P=2*np.pi/a*np.array([0.5,0.5,0.5]))
    out['named_points_in_grid_fractions']={k:(v@np.linalg.inv(Brec)).tolist() for k,v in named.items()}
    out['plain_levels_at_named_points']={k:np.linalg.eigvalsh(H4(v))[0].tolist() for k,v in named.items()}
    # the eight wave vectors that are their own reverse
    trim=np.array([(np.array(m)/2)@Brec for m in itertools.product((0,1),repeat=3)])
    E=np.zeros((240,len(KG),8)); per=[]
    b2=0.0; b4a=0.0; b4b=0.0
    for i,phi in enumerate(PHI):
        e=levels(KG,phi); E[i]=e
        et=levels(trim,phi); b2=max(b2,float(np.abs(et[:,1::2]-et[:,0::2]).max()))
        b4a=max(b4a,abs(float(e.mean()))); b4b=max(b4b,abs(float((e**2).mean())-3.0)/3.0)
        rec=dict(phi_deg=float(PHI_DEG[i]))
        lo=e[:,0].min(); at=np.nonzero(e[:,0]<lo+1e-9)[0]
        rec['lowest_level_on_grid']=float(lo); rec['grid_points_at_lowest']=len(at); rec['states_at_lowest_on_grid']=int((e<lo+1e-9).sum()); rec['first_grid_point_at_lowest']=grid[at[0]].tolist()
        for k,v in named.items(): rec['levels_'+k]=levels(v,phi)[0].tolist()
        rec['overlap_by_filling']=[float(e[:,n-1].max()-e[:,n].min()) for n in range(1,8)]          # highest n-th level minus lowest (n+1)-th
        rec['least_difference_by_filling_on_grid']=[float((e[:,n]-e[:,n-1]).min()) for n in range(1,8)]
        per.append(rec)
    out['seconds_levels']=time.time()-t0
    np.save('sp_E.npy',E)
    # B1
    i0=int(np.argmin(np.abs(PHI_DEG))); assert abs(PHI_DEG[i0])<1e-12
    e4=np.linalg.eigvalsh(H4(KG)); out['B1_largest_difference']=float(np.abs(E[i0]-np.repeat(e4,2,axis=1)).max()); out['B1_wave_vectors']=len(KG)
    out['B2_largest_split_at_self_reverse_wave_vectors']=b2; out['B2_wave_vectors']=8; out['B2_angles']=240
    # B3
    rng=np.random.default_rng(11); kr=rng.uniform(-1,1,(20,3))*2*np.pi/a
    R3=np.array([[0,0,1],[1,0,0],[0,1,0]],float); R4=np.array([[1,0,0],[0,0,-1],[0,1,0]],float)
    four=[float(x) for x in rng.choice(PHI_DEG,4,replace=False)]; out['B3_angles_deg']=four; b3={}
    for nm,R in (('third_turn_about_body_diagonal',R3),('quarter_turn_about_cube_edge',R4)):
        b3[nm]=max(float(np.abs(levels(kr,np.deg2rad(p))-levels(kr@R.T,np.deg2rad(p))).max()) for p in four)
    out['B3_largest_difference']=b3
    # a turn that is NOT one of the net's, as a check that the test can fail: a quarter turn about the body diagonal's neighbour (1,1,0)
    ax=np.array([1.0,1.0,0])/np.sqrt(2); Kx=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); Rbad=np.eye(3)+Kx+Kx@Kx
    out['B3_check_a_turn_not_of_the_net']=max(float(np.abs(levels(kr,np.deg2rad(p))-levels(kr@Rbad.T,np.deg2rad(p))).max()) for p in four)
    # mirror: phi and -phi
    out['extra_levels_phi_against_minus_phi_largest_difference']=float(max(np.abs(np.sort(E[i].ravel())-np.sort(E[np.argmin(np.abs(PHI_DEG+PHI_DEG[i]))].ravel())).max() for i in range(0,119,7)))
    out['B4_largest_mean_level']=b4a; out['B4_largest_relative_error_mean_square']=b4b
    out['per_angle']=per
    ov=np.array([r['overlap_by_filling'] for r in per])
    out['least_overlap_by_filling']=[dict(filling=n+1,least_overlap=float(ov[:,n].min()),at_phi_deg=float(PHI_DEG[ov[:,n].argmin()]),angles_without_surface=int((ov[:,n]<=1e-6).sum())) for n in range(7)]
    out['seconds']=time.time()-t0
    json.dump(out,open('sp_b_levels.json','w'),indent=1)
    print(json.dumps({k:v for k,v in out.items() if k!='per_angle'},indent=1))
