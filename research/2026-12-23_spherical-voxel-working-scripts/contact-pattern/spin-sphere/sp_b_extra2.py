# Reading B, more extras (NOT frozen tests): the geometric meaning of the two special angles; refined lowest levels; table figures.
import numpy as np, json, math
from scipy.optimize import minimize
from sp_b import levels, KG, grid, Brec, PHI_DEG, Rv, J, I
from br_dress import BASE, PRIM, A_CUBE
out={}
# the plane of the three contacts at each of the four kinds of sphere, and the turn about a contact that carries one plane into the next
def rot(n,w):
    K=np.array([[0,-n[2],n[1]],[n[2],0,-n[0]],[-n[1],n[0],0]]); return np.eye(3)+math.sin(w)*K+(1-math.cos(w))*K@K
normal={}
for s in range(4):
    r=Rv[J==s]; assert abs(np.linalg.det(r))<1e-9; m=np.cross(r[0],r[1]); normal[s]=m/np.linalg.norm(m)
    out.setdefault('angle_between_contacts_deg',[]).append(round(math.degrees(math.acos(r[0]@r[1])),6))
res={}
for q in range(12):
    s,s2,n=J[q],I[q],Rv[q]
    for w in (70.528779365509308,-70.528779365509308,109.47122063449069,-109.47122063449069):
        v=rot(n,math.radians(w))@normal[s]; res.setdefault(w,[]).append(round(abs(float(v@normal[s2])),9))
out['plane_carried_into_next_plane_by_turn_about_contact_deg']={str(w):[min(v),max(v)] for w,v in res.items()}   # 1.0 means yes
out['angle_between_neighbouring_planes_deg']=sorted(set(round(math.degrees(math.acos(min(1,abs(float(normal[J[q]]@normal[I[q]]))))),6) for q in range(12)))
# convention: the hop matrix exp(+i phi/2 n.sigma) turns a spin's direction by -phi about n (n = direction of travel)
# so phi1 = -70.53 is a turn of the spin by +70.53 about the direction of travel, and phi0 = +109.47 a turn by -109.47
# refined lowest level of a lone unit at selected angles
o=json.load(open('sp_b_levels.json')); per=o['per_angle']; tab=[]
for deg in (-150,-120,-90,-70.5,-60,-30,0,30,60,90,109.5,120,150,180):
    i=int(np.argmin(np.abs(PHI_DEG-deg))); r=per[i]; phi=math.radians(deg); e=levels(KG,phi); best=1e9
    for a in np.argsort(e[:,0])[:12]:
        rr=minimize(lambda k: levels(k,phi)[0][0],KG[a],method='Nelder-Mead',options=dict(xatol=1e-9,fatol=1e-13,maxiter=600,initial_simplex=KG[a]+np.vstack([np.zeros(3),0.02*np.eye(3)])))
        if rr.fun<best: best=float(rr.fun); kb=rr.x
    lv=levels(kb,phi)[0]
    tab.append(dict(phi_deg=deg,lowest_on_grid=r['lowest_level_on_grid'],grid_points=r['grid_points_at_lowest'],states_on_grid=r['states_at_lowest_on_grid'],first_grid_point=r['first_grid_point_at_lowest'],lowest_by_search=best,
                    states_at_that_wave_vector=int((lv<best+1e-8).sum()),centre=[round(x,5) for x in r['levels_centre']],H=[round(x,5) for x in r['levels_H']],P=[round(x,5) for x in r['levels_P']],overlap=[round(x,5) for x in r['overlap_by_filling']]))
out['table']=tab
# lowest level over all angles: is it ever below -3 ?
out['lowest_level_over_all_angles_on_grid']=min(r['lowest_level_on_grid'] for r in per)
out['angles_with_lowest_at_centre_only']=[r['phi_deg'] for r in per if r['grid_points_at_lowest']==1]
# the 29 angles: meeting levels and what follows
S=json.load(open('sp_b_sea.json')); rows=[]
for x in S['not_surface']:
    p=x['meeting_points']; eps=max(abs(q['meeting_level']) for q in p)
    rows.append(dict(phi_deg=x['phi_deg'],overlap_on_grid=x['overlap_on_grid'],points=len(p),isolated=sum(q['isolated'] for q in p),straight=sum(q['straight'] for q in p),one_speed=sum(q['one_speed'] for q in p),
        levels_meeting=sorted(set(q['levels_meeting'] for q in p)),meeting_level=eps,points_at_plus=sum(1 for q in p if q['meeting_level']>1e-9),points_at_minus=sum(1 for q in p if q['meeting_level']<-1e-9),
        filled_above_empty_by=2*eps,least_slope=min(min(q['least_difference_over_radius'].values()) for q in p),slowest=min(q['speeds_least_and_greatest'][0] for q in p),fastest=max(q['speeds_least_and_greatest'][1] for q in p),
        ratio=[min(q['ratio_of_differences_two_radii'][0] for q in p),max(q['ratio_of_differences_two_radii'][1] for q in p)]))
out['half_filling_rows']=rows
# direct check, one angle: highest 4th and lowest 5th by search from the meeting points (123 degrees)
phi=math.radians(123.0); x=[y for y in S['not_surface'] if abs(y['phi_deg']-123.0)<1e-9][0]
e=levels(KG,phi); hi=-9; lo=9
rng=np.random.default_rng(2); Kr=rng.uniform(0,1,(200000,3))@Brec; er=np.concatenate([levels(Kr[i:i+20000],phi) for i in range(0,200000,20000)])
out['at_123deg_random_200000']=dict(highest_4th=float(er[:,3].max()),lowest_5th=float(er[:,4].min()),share_of_wave_vectors_with_4th_above_zero=float((er[:,3]>0).mean()),share_with_5th_below_zero=float((er[:,4]<0).mean()))
out['at_123deg_grid']=dict(highest_4th=float(e[:,3].max()),lowest_5th=float(e[:,4].min()))
json.dump(out,open('sp_b_extra2.json','w'),indent=1)
for k,v in out.items():
    if k in('table','half_filling_rows'):
        for r in v: print(json.dumps(r))
    else: print(k,json.dumps(v))
