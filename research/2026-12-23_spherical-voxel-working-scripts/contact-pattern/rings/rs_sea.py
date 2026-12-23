# Ring signs other than rest: the half-filled sea, one pattern of each kind.  Where do the 128th and 129th levels meet, and how?
import numpy as np, itertools, json, pickle, math, time
from scipy.optimize import minimize
from br_dress import PRIM, PINV
D=pickle.load(open('rs_list.pkl','rb')); pats=D['pats']; tail,head,pos=D['tail'],D['head'],D['pos']
LV=json.load(open('rs_levels.json')); kinds=[k['patterns'] for k in LV['kinds']]
L=4; N=len(pos); NL=len(tail)
d=pos[head]-pos[tail]; f=d@PINV/L; f-=np.round(f); d=(f*L)@PRIM
Bblock=2*np.pi*PINV.T/L; Brec=2*np.pi*PINV.T
# classes of sphere in the block of 32 (two repeats a side)
def cls(i):
    c=i//4; n=(c//16,(c//4)%4,c%4); return ((n[0]%2)*4+(n[1]%2)*2+(n[2]%2))*4+i%4
ct=np.array([cls(i) for i in tail]); ch=np.array([cls(i) for i in head])
shifts=np.array([(np.array(m)/4)@Brec for m in itertools.product((0,1),repeat=3)])      # the eight wave vectors of the block of 32 that fold onto one of the block of 256
def H32(k,sg):
    H=np.zeros((32,32),complex); ph=-sg*np.exp(1j*(d@k))/8.0
    np.add.at(H,(ct,ch),ph); np.add.at(H,(ch,ct),ph.conj()); return H
def block_levels(k,sg):
    return np.sort(np.concatenate([np.linalg.eigvalsh(H32(k+g,sg)) for g in shifts]))
def delta(k,sg):
    E=block_levels(k,sg); return E[128]-E[127]
E256=np.load('rs_E.npy')
grid6=np.array(list(itertools.product(range(6),repeat=3))); K6=(grid6/6)@Bblock
# directions on a sphere
def fib(n):
    i=np.arange(n)+0.5; ph=np.arccos(1-2*i/n); th=np.pi*(1+5**0.5)*i
    return np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],axis=1)
U=fib(400)
def udir(a): return np.array([math.sin(a[0])*math.cos(a[1]),math.sin(a[0])*math.sin(a[1]),math.cos(a[0])])
out=[]
for kq,m in enumerate(kinds):
    i=m[0]; sg=1.0-2.0*pats[i]['A32'].astype(float); o=dict(kind=kq,pattern=i,patterns_in_kind=len(m)); t0=time.time()
    # the block of 32 reproduces the block of 256 on the grid
    Eg=np.array([block_levels(k,sg) for k in K6]); o['block_32_against_block_256']=float(np.abs(np.sort(Eg.ravel())-np.sort(E256[i].ravel())).max())
    dl=Eg[:,128]-Eg[:,127]
    o['grid_points_where_the_two_meet']=int((dl<1e-6).sum()); o['grid_points']=len(K6)
    o['levels_at_zero_over_the_grid']=int((np.abs(Eg)<1e-6).sum()); o['levels_over_the_grid']=int(Eg.size)
    o['highest_filled_on_grid']=float(Eg[:,127].max()); o['lowest_empty_on_grid']=float(Eg[:,128].min())
    # frozen search: from the twenty grid points where the difference is least
    order=np.argsort(dl,kind='stable')[:20]; found=[]
    for j in order:
        r=minimize(lambda k: delta(k,sg),K6[j],method='Nelder-Mead',options=dict(xatol=1e-9,fatol=1e-12,maxiter=600,initial_simplex=K6[j]+np.vstack([np.zeros(3),0.02*np.eye(3)])))
        found.append((float(r.fun),r.x.tolist(),int(j)))
    o['least_difference_found']=min(x[0] for x in found)
    meet=[x for x in found if x[0]<1e-6]; o['meeting_points_from_the_twenty_starts']=len(meet)
    # sphere tests about each meeting point
    pts=[]
    for val,k0,j in meet:
        k0=np.array(k0); E0=block_levels(k0,sg); nz=int((np.abs(E0)<1e-6).sum()); rec=dict(grid_start=int(j),start_on_grid=grid6[j].tolist(),moved=float(np.linalg.norm(k0-K6[j])),levels_meeting=nz)
        res={}
        for r in (0.01,0.02):
            vals=np.array([block_levels(k0+r*u,sg)[[127,128]] for u in U]); dd=vals[:,1]-vals[:,0]
            # local search for the least over directions, from the five lowest
            best=float(dd.min())
            for q in np.argsort(dd)[:5]:
                a0=np.array([math.acos(U[q,2]),math.atan2(U[q,1],U[q,0])])
                rr=minimize(lambda a: delta(k0+r*udir(a),sg),a0,method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-13,maxiter=300))
                best=min(best,float(rr.fun))
            res[r]=dict(dd=dd,vals=vals,least=best)
        rec['least_difference_over_radius']={str(r):res[r]['least']/r for r in res}
        rec['largest_difference_over_radius']={str(r):float(res[r]['dd'].max()/r) for r in res}
        ratio=res[0.02]['dd']/np.maximum(res[0.01]['dd'],1e-300)
        rec['ratio_of_differences_two_radii']=[float(ratio.min()),float(ratio.max())]
        sp=np.abs(res[0.01]['vals'])/0.01
        rec['speeds_least_and_greatest']=[float(sp.min()),float(sp.max())]
        rec['isolated']=bool(min(res[r]['least']/r for r in res)>=0.02)
        rec['straight']=bool(ratio.min()>=1.9 and ratio.max()<=2.1)
        rec['one_speed']=bool(sp.min()>0 and sp.max()/max(sp.min(),1e-300)<=1.01)
        pts.append(rec)
    o['meeting_points']=pts
    o['isolated_points_only']=bool(len(pts)>0 and all(p['isolated'] for p in pts))
    o['seconds']=time.time()-t0
    out.append(o); print(json.dumps({k:v for k,v in o.items() if k!='meeting_points'})); 
    for p in pts[:6]: print('   ',json.dumps(p))
    json.dump(out,open('rs_sea.json','w'),indent=1)
