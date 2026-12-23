# Reading B, extras (NOT frozen tests): the two angles tied to the net's own twist, off the frozen list; where the meeting points sit.
import numpy as np, json, math, itertools
from scipy.optimize import minimize
from sp_b import Hk, H4, levels, KG, grid, Brec, NS, Rv, J, I, PHI_DEG
from sp_b_sea import sea, Usph
from br_dress import build, A_CUBE
out={}
phi0=math.acos(-1/3); phi1=-math.acos(1/3); out['angles_deg']=dict(phi0=math.degrees(phi0),phi1=math.degrees(phi1))
# ---- what the label does once round a ten-ring: product of the ten turnings
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.array([[1,0],[0,-1]],complex)
import sys
from sg_algebra import setup
St=setup(4); rings=St['rings']; tl,hd=St['tail'],St['head']; pos=St['B']['pos']; LB=4
from br_dress import PRIM, PINV
def bondvec(c,s):
    d=pos[hd[c]]-pos[tl[c]]; f=d@PINV/LB; f-=np.round(f); d=(f*LB)@PRIM; return s*d
def turn(n,phi): return math.cos(phi/2)*np.eye(2)+1j*math.sin(phi/2)*(n[0]*sx+n[1]*sy+n[2]*sz)
def ring_holonomy(phi):
    res=[]
    for path in rings:
        W=np.eye(2,dtype=complex); axis0=None
        for c,s in path:
            n=bondvec(c,s); assert abs(np.linalg.norm(n)-1)<1e-9; W=turn(n,phi)@W
        half=float(np.real(np.trace(W))/2); vec=np.array([np.imag(np.trace(W@m))/2 for m in (sx,sy,sz)])
        res.append((round(half,10),round(float(np.linalg.norm(vec)),10)))
    vals={}
    for h in res: vals[h]=vals.get(h,0)+1
    return [dict(cos_half_angle=k[0],sin_half_angle=k[1],rings=v) for k,v in sorted(vals.items())]
out['once_round_a_ring']={nm:ring_holonomy(p) for nm,p in (('phi0',phi0),('phi1',phi1),('zero',0.0),('60deg',math.radians(60)),('180deg',math.pi))}
# normal of the contact plane at the ring's first sphere against the axis of the turn once round, at phi1
# ---- phi0: the levels are the plain levels at wave vectors moved by +P and by -P
P=2*np.pi/A_CUBE*np.array([0.5,0.5,0.5]); e=levels(KG,phi0); u=np.sort(np.concatenate([np.linalg.eigvalsh(H4(KG+P)),np.linalg.eigvalsh(H4(KG-P))],axis=1),axis=1)
out['phi0_levels_against_plain_levels_moved_by_plus_and_minus_P']=float(np.abs(e-u).max())
# ---- phi1 and phi0 by the frozen sea rules, every filling
for nm,p in (('phi1',phi1),('phi0',phi0)):
    e=levels(KG,p); rec=[]
    for n in range(1,8):
        o=sea(p,n,e); o['filling']=n; rec.append(o)
    out[nm+'_sea']=rec
    lo=e[:,0].min(); out[nm+'_lowest_level']=float(lo); out[nm+'_grid_points_at_lowest']=[grid[a].tolist() for a in np.nonzero(e[:,0]<lo+1e-9)[0]]
    out[nm+'_levels_centre']=levels(np.zeros(3),p)[0].tolist(); out[nm+'_levels_H']=levels(2*np.pi/A_CUBE*np.array([1.0,0,0]),p)[0].tolist(); out[nm+'_levels_P']=levels(P,p)[0].tolist()
    out[nm+'_grid_count_levels_within_1e-6_of_zero']=int((np.abs(e)<1e-6).sum())
    out[nm+'_grid_points_where_4th_and_5th_within_1e-6']=[grid[a].tolist() for a in np.nonzero(e[:,4]-e[:,3]<1e-6)[0]][:40]
    out[nm+'_highest_4th_on_grid']=float(e[:,3].max()); out[nm+'_lowest_5th_on_grid']=float(e[:,4].min())
# ---- phi1: how the four levels leave the centre
def speeds_at(k0,p,idx,r=0.01):
    v=levels(k0+r*Usph,p)[:,idx]; mid=levels(k0,p)[0][idx].mean(); return (v-mid)/r
for nm,k0 in (('centre',np.zeros(3)),('H',2*np.pi/A_CUBE*np.array([1.0,0,0]))):
    E0=levels(k0,phi1)[0]; j=int(np.argmin(np.abs(E0))); four=[q for q in range(8) if abs(E0[q]-E0[j])<1e-9]; out['phi1_'+nm+'_levels_at_zero']=len(four)
    for r in (0.01,0.02,0.005):
        sp=speeds_at(k0,phi1,four,r); out['phi1_%s_speeds_radius_%s'%(nm,r)]=[[float(sp[:,q].min()),float(sp[:,q].max())] for q in range(len(four))]
# ---- finer look at phi1, half filling: is the 4th level above zero anywhere?  local searches from the 40 highest grid points, and a random sample
e=levels(KG,phi1); top=np.argsort(-e[:,3])[:40]; best=-9
for a in top:
    r=minimize(lambda k: -levels(k,phi1)[0][3],KG[a]+1e-3,method='Nelder-Mead',options=dict(xatol=1e-10,fatol=1e-14,maxiter=800)); best=max(best,-r.fun)
out['phi1_highest_4th_by_search']=float(best)
rng=np.random.default_rng(5); Kr=rng.uniform(0,1,(200000,3))@Brec; er=np.concatenate([levels(Kr[i:i+20000],phi1) for i in range(0,200000,20000)])
out['phi1_random_200000_highest_4th']=float(er[:,3].max()); out['phi1_random_200000_lowest_5th']=float(er[:,4].min()); out['phi1_random_200000_least_difference']=float((er[:,4]-er[:,3]).min())
# share of states within w of zero at phi1 (how the count grows with w)
al=er.ravel(); out['phi1_share_within_w_of_zero']={str(w):float((np.abs(al)<w).mean()) for w in (0.4,0.2,0.1,0.05,0.025)}
# ---- the meeting points near phi0: where they sit and at what level, at 120 degrees
p=math.radians(120.0); e=levels(KG,p); dl=e[:,4]-e[:,3]; pts=[]
for a in np.argsort(dl)[:200]:
    r=minimize(lambda k: (lambda v: v[4]-v[3])(levels(k,p)[0]),KG[a],method='Nelder-Mead',options=dict(xatol=1e-10,fatol=1e-13,maxiter=800,initial_simplex=KG[a]+np.vstack([np.zeros(3),0.02*np.eye(3)])))
    if r.fun<1e-8:
        f=(r.x@np.linalg.inv(Brec))%1.0; f[f>1-1e-6]=0; lv=levels(r.x,p)[0]; pts.append((tuple(np.round(f,5)),round(float(0.5*(lv[3]+lv[4])),7)))
uniq=sorted(set(pts)); out['at_120deg_distinct_meeting_points']=len(uniq); out['at_120deg_meeting_points']=[dict(fractions=list(u[0]),cartesian_over_2pi_a=(np.array(u[0])@Brec*A_CUBE/(2*np.pi)).round(5).tolist(),level=u[1]) for u in uniq]
# true overlap at half filling for the 29 angles: meeting levels of opposite sign
json.dump(out,open('sp_b_extra.json','w'),indent=1)
def show(o,ind=0):
    for k,v in o.items():
        if k.endswith('_sea'):
            for r in v: print(' ',k,{kk:vv for kk,vv in r.items() if kk!='meeting_points'}); [print('      ',json.dumps(pp)[:330]) for pp in r.get('meeting_points',[])[:4]]
        else: print(k,json.dumps(v)[:900])
show(out)
