# Geometry checks for Grant's questions of 2026-12-22 16:50Z to 16:53Z.
# Static geometry and arithmetic only. Unit: sphere diameter d = 1 (contact = centres 1 apart).
import numpy as np, itertools, math, json
from scipy.spatial import Voronoi
out={}
# ---------- srs net, nearest-neighbour distance 1 ----------
a = 4/math.sqrt(2)            # cubic cell side so that a*sqrt(2)/4 = 1
base = np.array([[1,1,1],[3,7,5],[5,3,7],[7,5,3]])/8.0*a
L=3
sites=[]; 
for n in itertools.product(range(-L,L+1),repeat=3):
    for c in [(0,0,0),(.5,.5,.5)]:
        for b in base:
            sites.append(b+(np.array(n)+np.array(c))*a)
S=np.array(sites)
from scipy.spatial import cKDTree
T=cKDTree(S)
pairs=T.query_pairs(1+1e-6)
adj={i:[] for i in range(len(S))}
for i,j in pairs:
    if abs(np.linalg.norm(S[i]-S[j])-1)<1e-6: adj[i].append(j); adj[j].append(i)
o=int(np.argmin(np.linalg.norm(S-S.mean(0),axis=1)))
assert len(adj[o])==3
out['srs_nn']=1.0; out['srs_cubic_side_in_d']=a
# ten-rings through o
rings=set()
def dfs(path):
    if len(path)==10:
        if path[0] in adj[path[-1]]:
            c=tuple(path); 
            rings.add(frozenset(c))
            ringpaths[frozenset(c)]=list(c)
        return
    for nb in adj[path[-1]]:
        if nb not in path: dfs(path+[nb])
ringpaths={}
dfs([o])
out['ten_rings_through_a_sphere']=len(rings)
# shorter cycles?
def has_cycle(n):
    found=[False]
    def d2(path):
        if found[0]: return
        if len(path)==n:
            if path[0] in adj[path[-1]]: found[0]=True
            return
        for nb in adj[path[-1]]:
            if nb not in path: d2(path+[nb])
    d2([o]); return found[0]
out['shortest_ring']=[n for n in range(3,11) if has_cycle(n)][0]
# rings per contact
nb=adj[o][0]
out['ten_rings_through_a_contact']=sum(1 for r in rings if nb in r and (lambda p:(abs(p.index(o)-p.index(nb)) in (1,9)))(ringpaths[r]))
def stats(P,name):
    P=np.array(P,float); c=P.mean(0); R=P-c; r=np.linalg.norm(R,axis=1)
    D=np.linalg.norm(P[:,None]-P[None],axis=2); iu=np.triu_indices(len(P),1)
    contacts=int(np.sum(np.abs(D[iu]-1)<1e-6)); mind=float(D[iu].min())
    deg=sorted([int(np.sum(np.abs(D[i]-1)<1e-6)) for i in range(len(P))])
    M=R.T@R; ev=np.sort(np.linalg.eigvalsh(M))
    return dict(name=name,n=len(P),contacts=contacts,min_centre_distance=round(mind,4),contacts_per_sphere=deg,
        sum_r2=round(float((r**2).sum()),4),second_moments=[round(float(x),4) for x in ev],
        evenness=round(float(ev[0]/ev[2]),4),r_min=round(float(r.min()),4),r_max=round(float(r.max()),4),
        hole_diameter=round(float(2*r.min()-1),4),enclosing_diameter=round(float(2*r.max()+1),4))
ring=ringpaths[next(iter(rings))]
PR=S[ring]
st=stats(PR,'ring of ten as it sits in the srs net')
# flatness
c=PR.mean(0); u,s,vt=np.linalg.svd(PR-c); st['rms_out_of_plane']=round(float(s[2]/math.sqrt(10)),4); st['normal']=vt[2].tolist()
# bond angles
angs=[]
for k in range(10):
    p0,p1,p2=PR[k-1],PR[k],PR[(k+1)%10]
    angs.append(math.degrees(math.acos(np.dot(p0-p1,p2-p1))))
st['angles_deg']=sorted(set(round(x,3) for x in angs))
clusters=[st]
# all 15 rings congruent?
out['ring_sum_r2_all']=sorted(set(round(float(((S[ringpaths[r]]-S[ringpaths[r]].mean(0))**2).sum()),4) for r in rings))
# ---------- the cell: two hubs joined by three chains of five contacts ----------
import collections
def bfs(src,maxd):
    dist={src:0}; q=collections.deque([src])
    while q:
        x=q.popleft()
        if dist[x]==maxd: continue
        for y in adj[x]:
            if y not in dist: dist[y]=dist[x]+1; q.append(y)
    return dist
dist=bfs(o,5)
def shortest_paths(src,dst,dist):
    # all shortest paths src->dst
    res=[]
    def back(path):
        x=path[-1]
        if x==src: res.append(path[::-1]); return
        for y in adj[x]:
            if y in dist and dist[y]==dist[x]-1: back(path+[y])
    back([dst]); return res
cells=[]
for t,dd in dist.items():
    if dd!=5: continue
    sp=shortest_paths(o,t,dist)
    # three paths leaving by the three different contacts, vertex-disjoint inside
    for trip in itertools.combinations(sp,3):
        inner=[set(p[1:-1]) for p in trip]
        if len(set(p[1] for p in trip))==3 and not (inner[0]&inner[1] or inner[0]&inner[2] or inner[1]&inner[2]):
            cells.append((t,trip))
out['cells_with_this_sphere_as_hub']=len(cells)
cellinfo=[]
for t,trip in cells:
    verts=sorted(set(itertools.chain.from_iterable(trip)))
    P=S[verts]; cen=(S[o]+S[t])/2
    rr=np.linalg.norm(P-cen,axis=1)
    cellinfo.append(dict(n=len(verts),hub_to_hub=round(float(np.linalg.norm(S[o]-S[t])),4),
        centroid_minus_hub_midpoint=round(float(np.linalg.norm(P.mean(0)-cen)),6),
        dist_from_centre=sorted(collections.Counter(np.round(rr,4)).items()),
        centre=cen.tolist(),stats=stats(P,'cell of fourteen')))
out['cells']=[{k:v for k,v in c.items() if k!='centre'} for c in cellinfo]
# ---------- mirror net: do the cell centres form an srs net of the other hand? ----------
# centres for every sphere as hub (use lattice symmetry: compute for the four base sites near centre)
centres=[]
for i in range(len(S)):
    if np.linalg.norm(S[i]-S[o])>2.6*a/ (a/ a) and False: pass
near=[i for i in range(len(S)) if np.all(np.abs(S[i]-S[o])<1.6*a)]
for i in near:
    di=bfs(i,5)
    for t,dd in di.items():
        if dd!=5 or t<i: continue
        sp=shortest_paths(i,t,di)
        ok=False
        for trip in itertools.combinations(sp,3):
            inner=[set(p[1:-1]) for p in trip]
            if len(set(p[1] for p in trip))==3 and not (inner[0]&inner[1] or inner[0]&inner[2] or inner[1]&inner[2]): ok=True;break
        if ok: centres.append((S[i]+S[t])/2)
C=np.unique(np.round(np.array(centres),6),axis=0)
TC=cKDTree(C)
co=int(np.argmin(np.linalg.norm(C-S[o],axis=1)))
dd,ii=TC.query(C[co],k=8)
out['mirror_net_neighbour_distances']=[round(float(x),4) for x in dd[1:8]]
# handedness: signed volume of consecutive bond triples along a ring-free helix: use chirality invariant = sign of triple product along 4-step paths (torsion)
def torsion_signs(pts,adjf,start):
    res=[]
    for b in adjf(start):
        for c in adjf(b):
            if c==start: continue
            for d in adjf(c):
                if d==b: continue
                v1=pts[b]-pts[start]; v2=pts[c]-pts[b]; v3=pts[d]-pts[c]
                res.append(round(float(np.dot(np.cross(v1,v2),v3)),4))
    return sorted(collections.Counter(res).items())
out['torsion_primary']=torsion_signs(S,lambda i:adj[i],o)
cadj=lambda i:[int(j) for j in TC.query_ball_point(C[i],1+1e-4) if j!=i and abs(np.linalg.norm(C[j]-C[i])-1)<1e-4]
out['mirror_coordination']=len(cadj(co))
if len(cadj(co))==3: out['torsion_mirror']=torsion_signs(C,cadj,co)
# nearest distance between the two nets
dmin,_=T.query(C[co],k=6); out['mirror_site_to_primary_spheres']=[round(float(x),4) for x in dmin]
# ---------- what threads a ten-ring ----------
rc=PR.mean(0); dmr,imr=TC.query(rc,k=4)
out['ring_centre_to_mirror_sites']=[round(float(x),4) for x in dmr]
m1,m2=C[imr[0]],C[imr[1]]
out['ring_centre_is_midpoint_of_mirror_contact']=bool(np.linalg.norm((m1+m2)/2-rc)<1e-4 and abs(np.linalg.norm(m1-m2)-1)<1e-4)
out['angle_between_mirror_contact_and_ring_normal_deg']=round(math.degrees(math.acos(abs(np.dot((m1-m2)/np.linalg.norm(m1-m2),vt[2])))),3)
out['ring_centre_to_ring_spheres']=sorted(collections.Counter(np.round(np.linalg.norm(PR-rc,axis=1),4)).items())
out['ring_centre_to_nearest_primary']=[round(float(x),4) for x in T.query(rc,k=12)[0]]
# ---------- Voronoi neighbours of a sphere in the srs net ----------
blk=S[np.all(np.abs(S-S[o])<2.2*a,axis=1)]; oi=int(np.argmin(np.linalg.norm(blk-S[o],axis=1)))
V=Voronoi(blk); nbv=[ (q if p==oi else p) for p,q in V.ridge_points if oi in (p,q)]
out['voronoi_neighbours_srs']=len(nbv); out['voronoi_neighbour_distances']=sorted(collections.Counter(np.round(np.linalg.norm(blk[nbv]-blk[oi],axis=1),4)).items())
# coordination sequence
dseq=bfs(o,5); out['srs_shell_counts']=[sum(1 for v in dseq.values() if v==k) for k in range(1,6)]
# ---------- reference clusters of ten ----------
def flat_ring(n):
    R=0.5/math.sin(math.pi/n); return [(R*math.cos(2*math.pi*k/n),R*math.sin(2*math.pi*k/n),0) for k in range(n)]
clusters.append(stats(flat_ring(10),'flat ring of ten'))
R5=0.5/math.sin(math.pi/5)
clusters.append(stats([(R5*math.cos(2*math.pi*k/5),R5*math.sin(2*math.pi*k/5),z) for k in range(5) for z in (-.5,.5)],'two stacked rings of five (pentagonal prism)'))
h=math.sqrt(1-(2*R5*math.sin(math.pi/10))**2)
clusters.append(stats([(R5*math.cos(2*math.pi*k/5+s*math.pi/5),R5*math.sin(2*math.pi*k/5+s*math.pi/5),(s-.5)*h) for k in range(5) for s in (0,1)],'two staggered rings of five (pentagonal antiprism)'))
# tetrahedral stack 1+3+6 from fcc
tet=[]
for i,j,k in itertools.product(range(3),repeat=3):
    if i+j+k<=2: tet.append(i*np.array([1,1,0])/math.sqrt(2)+j*np.array([1,0,1])/math.sqrt(2)+k*np.array([0,1,1])/math.sqrt(2))
clusters.append(stats(tet,'tetrahedral stack 1+3+6'))
# gyroelongated square bipyramid
r4=1/math.sqrt(2); hh=math.sqrt(1-(2*r4*math.sin(math.pi/8))**2)
gy=[(r4*math.cos(math.pi/2*k+s*math.pi/4),r4*math.sin(math.pi/2*k+s*math.pi/4),(s-.5)*hh) for k in range(4) for s in (0,1)]+[(0,0,hh/2+r4),(0,0,-hh/2-r4)]
clusters.append(stats(gy,'capped square antiprism pair (gyroelongated square bipyramid)'))
# hexagon layer of seven plus a triangle of three (one sphere touched by nine)
hexl=[(0,0,0)]+[(math.cos(math.pi/3*k),math.sin(math.pi/3*k),0) for k in range(6)]
zc=math.sqrt(2/3); tri=[(math.cos(math.pi/3*k+math.pi/6)/math.sqrt(3),math.sin(math.pi/3*k+math.pi/6)/math.sqrt(3),zc) for k in (0,2,4)]
c73=stats(hexl+tri,'layer of seven plus three on top (nine round one)'); clusters.append(c73)
# centre + nine spread as evenly as nine can be (not touching each other): contacts 9
# twelve round one, close packing
fcc12=[np.array(v)/math.sqrt(2) for v in itertools.product((-1,0,1),repeat=3) if sum(abs(x) for x in v)==2]
clusters.append(stats([(0,0,0)]+fcc12,'twelve round one, close packing (thirteen)'))
# hole sizes
out['hole_three_touching']=round(2/math.sqrt(3)-1,4); out['hole_four_tetra']=round(math.sqrt(6)/2-1,4); out['hole_six_octa']=round(math.sqrt(2)-1,4)
out['icosahedron_circumradius_per_edge']=round(math.sin(2*math.pi/5),4)
# four held spheres touching a centre at tetrahedral angles: window
s=math.sqrt(8/3); out['tetra_neighbour_spacing']=round(s,4); out['tetra_window_circumradius']=round(s/math.sqrt(3),4)
# kissing geometry: nine points, best separation (Tammes N=9) 70.5288 deg (from memory); twelve: 63.435
out['clusters']=clusters
json.dump(out,open('ten_geom.json','w'),indent=1,default=str)
for k,v in out.items():
    if k not in('clusters','cells'): print(k,':',v)
print('--- cells'); 
for c in out['cells']: print({k:v for k,v in c.items() if k!='stats'}); print(c['stats'])
print('--- clusters')
for c in clusters: print(c)
