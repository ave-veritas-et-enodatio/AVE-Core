import numpy as np
exec(open('/mnt/project-files/key-framings/double-end/sorts_all_prices.py').read().split('if __name__')[0])
G=np.zeros(3); Hp=2*np.pi*np.array([0,0,1.])
for name,k in (("wave alike in every cell",G),("wave that turns over from one half of the net to the other",Hp)):
    for S,cut,p in ((.3,.5,.5),(1.,.0,.0946),(.1,1.,.5)):
        w=np.abs(np.linalg.eigvalsh(table(k,0.,S,cut,p)))
        dk=1e-3*np.array([.3,.5,.81])/np.linalg.norm([.3,.5,.81]); v=np.sort(np.abs(np.linalg.eigvalsh(table(k+dk,0.,S,cut,p))))[:8]/1e-3
        print("%-60s strength %.1f cut %.1f plain %.2f: levels at nought %d, their speeds %s, next level %.3f"%(name,S,cut,p,(w<1e-9).sum(),sorted(set(np.round(v,3))),np.sort(w)[8]))
# and with pairs that reach a little farther, or that can sit on one corner
for f in (.03,.1): 
    print("reach across a small wall %.2f of the pair: least weight there %.3f of the pair"%(f,min(np.min(abs(np.linalg.eigvalsh(table(G,m,1.,.5,.5,farpair=f)))) for m in np.arange(-.6,.6001,.002))))
# large walls only, one voxel a cell: where do both parts of a pair vanish together, and at which prices?
def wall(k,mu,s=.5**.5,t=.5**.5):
    L=np.array(list(itertools.product((.5,-.5),repeat=3))); W=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1.]])
    hop=np.cos(L@k).sum()+np.cos(W@k).sum(); pl=s*np.cos(L@k).sum(); d=t*(np.sin(L@k)[:,None]*L/np.linalg.norm(L[0])).sum(0)
    return np.sqrt((mu-hop)**2+pl**2+d@d)
for kz in (0,.3*np.pi,.5*np.pi,np.pi): 
    k=np.array([np.pi,np.pi,kz]); mu=2*(np.cos(np.pi)*2+np.cos(kz)); print("large walls, wave (half, half, %.2f): at nought at price %.2f: %.1e"%(kz/(2*np.pi),mu,wall(k,mu)))
rng=np.random.default_rng(5); best=min((wall(2*np.pi*rng.random(3)*2,mu),mu) for mu in np.arange(-1.9,15,.1) for _ in range(300)); print("large walls, prices above -2: least of 50,000 tries %.3f at %.1f; at rest at price 14: %.3f"%(best[0],best[1],wall(np.zeros(3),14.)))
