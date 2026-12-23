# Reading B, stage 2: the frozen sea search for every (angle, filling) with no surface on the grid.
import numpy as np, json, math, time
from scipy.optimize import minimize
from sp_b import Hk, levels, PHI_DEG, PHI, KG, grid
E=np.load('sp_E.npy')
def fib(n):
    i=np.arange(n)+0.5; ph=np.arccos(1-2*i/n); th=np.pi*(1+5**0.5)*i
    return np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],axis=1)
Usph=fib(400)
def udir(a): return np.array([math.sin(a[0])*math.cos(a[1]),math.sin(a[0])*math.sin(a[1]),math.cos(a[0])])
def sea(phi,n,e):
    """frozen rules; e = levels on the grid for this angle; n filled bands"""
    delta=lambda k: (lambda v: v[n]-v[n-1])(levels(k,phi)[0])
    o={}; hi=float(e[:,n-1].max()); lo=float(e[:,n].min()); o['overlap_on_grid']=hi-lo
    if hi-lo>1e-6: o['verdict']='surface'; return o
    dl=e[:,n]-e[:,n-1]; order=np.argsort(dl,kind='stable')[:20]; found=[]
    for j in order:
        r=minimize(delta,KG[j],method='Nelder-Mead',options=dict(xatol=1e-9,fatol=1e-12,maxiter=600,initial_simplex=KG[j]+np.vstack([np.zeros(3),0.02*np.eye(3)])))
        found.append((float(r.fun),r.x.tolist(),int(j)))
    o['least_difference_found']=min(x[0] for x in found); o['least_difference_on_grid']=float(dl.min())
    meet=[x for x in found if x[0]<1e-6]
    if not meet:
        o['verdict']='gap'; o['gap_on_grid']=lo-hi
        o['top_of_filled_at']=grid[int(e[:,n-1].argmax())].tolist(); o['bottom_of_empty_at']=grid[int(e[:,n].argmin())].tolist()
        # refine the two edges by local search (extra)
        r1=minimize(lambda k: -levels(k,phi)[0][n-1],KG[int(e[:,n-1].argmax())],method='Nelder-Mead',options=dict(xatol=1e-9,fatol=1e-13,maxiter=600))
        r2=minimize(lambda k: levels(k,phi)[0][n],KG[int(e[:,n].argmin())],method='Nelder-Mead',options=dict(xatol=1e-9,fatol=1e-13,maxiter=600))
        o['gap_refined']=float(r2.fun+r1.fun); return o
    o['verdict']='meet'; pts=[]
    for val,k0,j in meet:
        k0=np.array(k0); E0=levels(k0,phi)[0]; mid=0.5*(E0[n]+E0[n-1])
        rec=dict(start_on_grid=grid[j].tolist(),moved=float(np.linalg.norm(k0-KG[j])),meeting_level=float(mid),levels_meeting=int((np.abs(E0-mid)<1e-6).sum())); res={}
        for r in (0.01,0.02):
            vals=levels(k0+r*Usph,phi)[:,[n-1,n]]; dd=vals[:,1]-vals[:,0]; best=float(dd.min())
            for q in np.argsort(dd)[:5]:
                a0=np.array([math.acos(Usph[q,2]),math.atan2(Usph[q,1],Usph[q,0])])
                rr=minimize(lambda a: delta(k0+r*udir(a)),a0,method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-13,maxiter=300)); best=min(best,float(rr.fun))
            res[r]=dict(dd=dd,vals=vals,least=best)
        rec['least_difference_over_radius']={str(r):res[r]['least']/r for r in res}
        ratio=res[0.02]['dd']/np.maximum(res[0.01]['dd'],1e-300); rec['ratio_of_differences_two_radii']=[float(ratio.min()),float(ratio.max())]
        sp=np.abs(res[0.01]['vals']-mid)/0.01; rec['speeds_least_and_greatest']=[float(sp.min()),float(sp.max())]
        rec['isolated']=bool(min(res[r]['least']/r for r in res)>=0.02)
        rec['straight']=bool(ratio.min()>=1.9 and ratio.max()<=2.1); rec['one_speed']=bool(sp.min()>0 and sp.max()/max(sp.min(),1e-300)<=1.01)
        pts.append(rec)
    o['meeting_points']=pts; o['isolated_points_only']=bool(all(p['isolated'] for p in pts)); return o
if __name__=='__main__':
    t0=time.time(); out=[]; counts={}
    for i,phi in enumerate(PHI):
        for n in range(1,8):
            o=sea(phi,n,E[i]); o['phi_deg']=float(PHI_DEG[i]); o['filling']=n; counts[o['verdict']]=counts.get(o['verdict'],0)+1
            if o['verdict']!='surface':
                out.append(o); print(json.dumps({k:v for k,v in o.items() if k!='meeting_points'}),flush=True)
                for p in o.get('meeting_points',[])[:3]: print('    ',json.dumps(p),flush=True)
    json.dump(dict(counts=counts,pairs=240*7,not_surface=out,seconds=time.time()-t0),open('sp_b_sea.json','w'),indent=1)
    print(counts,time.time()-t0)
