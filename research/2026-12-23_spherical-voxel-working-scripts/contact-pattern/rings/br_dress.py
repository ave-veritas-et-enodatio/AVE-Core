# Back reaction of the medium's two light waves on one moving unit, second order in the charge.
# Frozen in research/2026-12-22_contact-pattern-medium-back-reaction-of-light-on-the-moving-unit_prereg.md
# Eigenvalues and sums for fixed matrices only. Units: hbar c/d = 1, d = 1.
import numpy as np, itertools, math, json, sys, time
import scipy.sparse as sp
ALPHA=7.2973525693e-3; G2=4*math.pi*ALPHA
KAPPA=1/(math.sqrt(32)*G2); H2RHO=G2/math.sqrt(32)        # kappa, hbar^2/rho
A_CUBE=2*math.sqrt(2)
PRIM=0.5*A_CUBE*np.array([[-1,1,1],[1,-1,1],[1,1,-1]],float)
PINV=np.linalg.inv(PRIM)
BASE=np.array([[1,1,1],[3,7,5],[5,3,7],[7,5,3]])/8.0*A_CUBE
def build(L):
    # neighbours of the four basis spheres: (s2, T) with T in body-centred coordinates
    nb=[]
    for s in range(4):
        lst=[]
        for s2 in range(4):
            for T in itertools.product(range(-2,3),repeat=3):
                r=BASE[s2]+np.array(T)@PRIM-BASE[s]
                if abs(np.linalg.norm(r)-1)<1e-9: lst.append((s2,T,r))
        assert len(lst)==3; nb.append(lst)
    edges=[]; seen=set()
    for s in range(4):
        for (s2,T,r) in nb[s]:
            if (s2,s,tuple(-x for x in T)) in seen: continue
            seen.add((s,s2,T)); edges.append((s,s2,T,r))
    assert len(edges)==6
    def sid(n,s): return ((n[0]%L)*L*L+(n[1]%L)*L+(n[2]%L))*4+s
    cells=list(itertools.product(range(L),repeat=3))
    N=4*L**3; NL=6*L**3
    pos=np.zeros((N,3)); 
    for n in cells:
        for s in range(4): pos[sid(n,s)]=BASE[s]+np.array(n)@PRIM
    tail=np.zeros(NL,int); head=np.zeros(NL,int); lid={}
    for ci,n in enumerate(cells):
        for e,(s,s2,T,r) in enumerate(edges):
            l=ci*6+e; tail[l]=sid(n,s); head[l]=sid(tuple(n[i]+T[i] for i in range(3)),s2); lid[(tail[l],head[l])]=l
    # ten-rings: found from the four spheres of repeat 0, then moved to every repeat
    adj={i:[] for i in range(N)}
    for l in range(NL): adj[tail[l]].append(head[l]); adj[head[l]].append(tail[l])
    rings=set(); store={}
    def dfs(path):
        if len(path)==10:
            if path[0] in adj[path[-1]]:
                key=frozenset(path)
                if key not in store: store[key]=list(path)
            return
        for x in adj[path[-1]]:
            if x not in path: dfs(path+[x])
    for s in range(4): dfs([sid((0,0,0),s)])
    def cell_of(i): 
        c=i//4; return (c//(L*L),(c//L)%L,c%L,i%4)
    allr={}
    for key,path in store.items():
        for n in cells:
            p2=[]
            for i in path:
                c=cell_of(i); p2.append(sid((c[0]+n[0],c[1]+n[1],c[2]+n[2]),c[3]))
            k2=frozenset(p2)
            if k2 not in allr: allr[k2]=p2
    assert len(allr)==6*L**3,(len(allr),6*L**3)
    rows=[];cols=[];vals=[]
    for ri,(k,p) in enumerate(allr.items()):
        for j in range(10):
            a,b=p[j],p[(j+1)%10]
            if (a,b) in lid: rows.append(ri);cols.append(lid[(a,b)]);vals.append(1.0)
            else: rows.append(ri);cols.append(lid[(b,a)]);vals.append(-1.0)
    R=sp.csr_matrix((vals,(rows,cols)),shape=(len(allr),NL))
    return dict(L=L,N=N,NL=NL,pos=pos,tail=tail,head=head,R=R,nb=nb)
def bloch_vec(k,nb):
    m=np.zeros((4,4),complex)
    for s in range(4):
        for (s2,T,r) in nb[s]: m[s,s2]+=np.exp(1j*np.dot(k,r))
    ev,evec=np.linalg.eigh(m); return ev[-1],evec[:,-1]
def run(L,ts=(0.005,0.025,1/12)):
    t0=time.time(); B=build(L); N,NL=B['N'],B['NL']; tail,head,R,pos=B['tail'],B['head'],B['R'],B['pos']
    out=dict(L=L,spheres=N,contacts=NL)
    # --- light
    K=(R.T@R).toarray(); lam,E=np.linalg.eigh(K)
    keep=lam>1e-8; out['waves_kept']=int(keep.sum()); out['waves_expected']=2*L**3-2
    lam=lam[keep]; E=E[:,keep]; hw=np.sqrt(lam/32.0); A2=H2RHO/(2*hw)
    # V1 jitter of a ring sum
    Rd=R[:1].toarray()[0]; phi2=float(np.sum(A2*(Rd@E)**2)); out['rms_ring_sum_turns']=math.sqrt(phi2)/(2*math.pi)
    # V3 light speed
    Brec=2*np.pi*PINV.T    # rows of (2 pi) inverse-transpose: reciprocal vectors
    qmin=min(np.linalg.norm(np.array(m)@Brec.T) for m in itertools.product((-1,0,1),repeat=3) if any(m))/L
    out['q_min']=qmin; out['hw_min']=float(hw.min()); out['speed_ratio']=float(hw.min()/qmin)
    a2c=(E**2)@A2      # zero-point square of each contact's angle
    out['mean_square_contact_angle']=float(a2c.mean()); out['spread_of_it']=float(a2c.std())
    long=hw<2*math.pi/10
    out['long_waves']=int(long.sum())
    # --- the unit
    Adj=sp.coo_matrix((np.ones(2*NL),(np.r_[tail,head],np.r_[head,tail])),shape=(N,N)).toarray()
    al,V=np.linalg.eigh(Adj)
    # V2 still field
    nz=al<3-1e-8; G00=float(np.sum(V[0,nz]**2/(3-al[nz]))); out['G00']=G00; out['still_energy_block']=H2RHO/2*G00
    Sh=sp.csr_matrix((np.ones(NL),(head,np.arange(NL))),shape=(N,NL)); St=sp.csr_matrix((np.ones(NL),(tail,np.arange(NL))),shape=(N,NL))
    ks=[np.zeros(3)]+[Brec[i]/L for i in range(3)]
    res={}
    for ki,k in enumerate(ks):
        lk,u=bloch_vec(k,B['nb'])
        psi=np.array([u[i%4]*np.exp(1j*np.dot(k,pos[i])) for i in range(N)])/math.sqrt(L**3)
        assert np.allclose(Adj@psi,lk*psi,atol=1e-8),'not an eigenstate'
        W=-1j*(Sh@(E*psi[tail][:,None])-St@(E*psi[head][:,None]))     # for t = 1
        C=V.T@W; C2=np.abs(C)**2
        hop=2*np.real(np.conj(psi[head])*psi[tail])                  # <T_c + T_c^dagger>
        dia1=0.5*float(np.sum(a2c*hop)); dia1_long=0.5*float(np.sum(((E[:,long]**2)@A2[long])*hop))
        for t in ts:
            den=(-t*al)[:,None]+hw[None,:]+t*lk
            assert den.min()>0
            terms=(C2/den).sum(axis=0)*A2*t*t
            para=-float(terms.sum()); para_long=-float(terms[long].sum())
            res[(ki,t)]=dict(lam=float(lk),eps=-t*float(lk),para=para,dia=t*dia1,para_long=para_long,dia_long=t*dia1_long)
        del W,C,C2
    rows=[]
    for t in ts:
        r0=res[(0,t)]; row=dict(t=t,dE_rest=r0['para']+r0['dia'],dE_rest_para=r0['para'],dE_rest_dia=r0['dia'])
        rs=[];rp=[];rd=[];rl=[]
        for ki in (1,2,3):
            rk=res[(ki,t)]; de=rk['eps']-r0['eps']
            rs.append(((rk['para']+rk['dia'])-(r0['para']+r0['dia']))/de)
            rp.append((rk['para']-r0['para'])/de); rd.append((rk['dia']-r0['dia'])/de)
            rl.append(((rk['para_long']+rk['dia_long'])-(r0['para_long']+r0['dia_long']))/de)
        r=float(np.mean(rs)); row.update(r=r,r_spread=float(np.ptp(rs)),r_para=float(np.mean(rp)),r_dia=float(np.mean(rd)),r_long=float(np.mean(rl)))
        row['dm_over_m']=-r/(1+r); row['long_share']=row['r_long']/r if r!=0 else None
        rows.append(row)
    out['rows']=rows; out['k_small']=float(np.linalg.norm(ks[1])); out['seconds']=time.time()-t0
    return out
if __name__=='__main__':
    Ls=[int(x) for x in sys.argv[1:]] or [6]
    allout=[]
    for L in Ls:
        o=run(L); allout.append(o); print(json.dumps(o,indent=1),flush=True)
        json.dump(allout,open(f'br_L{"_".join(map(str,Ls))}.json','w'),indent=1)
