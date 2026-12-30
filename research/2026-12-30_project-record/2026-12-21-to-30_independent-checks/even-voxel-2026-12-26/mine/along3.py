import re,sys
src=open("/home/user/audit29/mine/along.py").read().split("nv=len(vox)")[0]; exec(src)
nv=len(vox); uc=float(sys.argv[2]); mix=len(sys.argv)>4; E=3*(r+uc); sg=[np.tensordot(n,sig,1) for _,_,n in seams]
fix=np.zeros((P,2,P,2),complex); fix[range(P),:,range(P),:]=E*np.eye(2)
for i in range(len(corners)):
    for v in V[i]:
        for w in V[i]:
            if v!=w: fix[place[i,v],:,place[i,w],:]-=uc*np.eye(2)
S,B=[],[]
for e,(a,b,n) in enumerate(seams):
    sh=sorted(set(V[a])&set(V[b])); wa=[v for v in V[a] if v not in sh][0]; wb=[v for v in V[b] if v not in sh][0]
    S.append([(place[a,u],place[b,v]) for u in sh for v in sh]); B.append(([(place[a,u],place[b,u]) for u in sh]*2 if mix else [(place[a,u],place[b,v]) for u in sh for v in sh if u!=v])+[(place[a,wa],place[b,v]) for v in sh]+[(place[a,u],place[b,wb]) for u in sh])
def tab(s):
    q=fix.copy()
    for e in range(len(seams)):
        for i,j in S[e]: q[j,:,i,:]-=s[e]*r/3*np.eye(2); q[i,:,j,:]-=s[e]*r/3*np.eye(2)
        for i,j in B[e]: q[j,:,i,:]+=s[e]*sg[e]/3; q[i,:,j,:]-=s[e]*sg[e]/3
    return q.reshape(2*P,2*P)
def lev(s): return (2*P*E-np.linalg.svd(tab(s),compute_uv=False).sum())/nv
def slope(s):
    U,sv,Vh=np.linalg.svd(tab(s)); W=(U@Vh).conj().reshape(P,2,P,2); g=np.zeros(len(seams))
    for e in range(len(seams)):
        for i,j in S[e]: g[e]-=r/3*np.real(np.trace(W[j,:,i,:])+np.trace(W[i,:,j,:]))
        for i,j in B[e]: g[e]+=np.real((sg[e]*W[j,:,i,:]).sum()-(sg[e]*W[i,:,j,:]).sum())/3
    return g,(2*P*E-sv.sum())/nv
one=np.ones(len(seams)); l1=lev(one); print("uc",uc,"E",E,"lowest sv %.4f"%np.linalg.svd(tab(one),compute_uv=False)[-1],"level %.4f"%l1)
D=[lev(rng.choice([-1.,1.],len(seams)))-l1 for _ in range(4)]; print("chance signs over it %.4f +- %.4f; floor %.4f; one seam over %.3f"%(np.mean(D),np.std(D),np.mean(D)/6,(lev(np.where(np.arange(len(seams))==3,-1.,1.))-l1)*nv))
ends=[]
for st in range(int(sys.argv[3])):
    s=rng.choice([-1.,1.],len(seams)) if st%2 else np.where(rng.random(len(seams))<.15,-1.,1.); g,l=slope(s)
    while True:
        t=np.where(abs(g)<1e-9,s,np.sign(g)); 
        g2,l2=slope(t)
        if not l2<l-1e-10: break
        s,g,l=t,g2,l2
    ends.append((l-l1)*nv)
print("climbs: ends over all plus, whole box",np.round(sorted(ends),2))
