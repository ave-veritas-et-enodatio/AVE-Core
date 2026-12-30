from whole import *
np.set_printoptions(precision=2,suppress=True,linewidth=200)
for nm in ('eight','five','diamond2'):
    rng=np.random.default_rng(1); f=nets(nm); NC=f.NC; q=start(NC,rng,0); seen={}
    for t in range(60 if NC<10 else 30):
        r=relax(f,q,rng.normal(size=len(f.seams))*rng.choice([.05,.3,1]),400,1e-12); key=round(r[0]/NC,4); 
        if key not in seen: seen[key]=[0,np.sort(np.abs(r[1]))[::-1],r[1]]
        seen[key][0]+=1
    print(nm)
    for k in sorted(seen)[:7]: print("  level",k,"found",seen[k][0],"times; seams",seen[k][1][:16])
    for k in sorted(seen)[:3]:
        out=[]
        for kk in (.03,.1,.2,.3,.45,.6,.8):
            q=start(NC,rng,.03); r=follow(f,q,seen[k][2],k=kk,rate=.4,steps=700,tol=1e-8); out.append("k%.2f: %.3f lit %.2f"%(kk,r[0]/NC,(np.abs(r[3])>.5).mean()))
        print("   from",k,out,flush=True)
