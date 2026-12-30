# Light's force and the share per stage, first order. Lone copy at the centre: m=-2.5 (share +0.5) and m=-3.5 (share -0.5).
exec(open('/home/user/audit61/sk/V1/loop.py').read())
def A2(n=60):
    g=(np.arange(n)+.5)/n*2*np.pi-np.pi; X=np.stack(np.meshgrid(g,g,g,indexing='ij'),-1); Q=np.sqrt((4*np.sin(X/2)**2).sum(-1)); return (1/(2*Q)).mean()
a2=A2(); z=np.zeros(3)
def level(H): return np.sort(abs(np.linalg.eigvalsh(H)))[0]
gr=1.973269804e-7/1e-31; me=0.51099895e6; tgt=me/gr
print('tie wanted, weight over a part\'s energy: %.3e'%tgt)
for m in (-2.5,-3.5):
    prev=None; rows=[]
    for N in (4,6,8,10,12,14,16):
        n=12 if N<=10 else 10
        S=sigma(z,m,N,n,[z])[0]
        for i in range(N): S[4*i:4*i+4,4*i:4*i+4]+= -e2*a2/2*3*G[4]      # tadpole on the three cosines
        H0=slab(z,m,N); l0=level(H0); l1=level(H0+S)
        # part of Sigma that ties stage i to stage i+d straight, G0 part, taken from the middle
        rows.append((N,l0,l1,abs(l1-l0)))
        if N==16:
            mid=lambda d:np.mean([np.trace(S[4*i:4*i+4,4*(i+d):4*(i+d)+4]@G[4]).real/4 for i in range(4,N-4-d)]) if d<6 else np.nan
            print('m=%.1f G0 part of light\'s own ties, by stages apart:'%m,['%.2e'%mid(d) for d in range(6)])
            end=[np.linalg.norm(S[0:4,4*d:4*d+4]) for d in range(N)]; print('   end to stage d:',['%.1e'%x for x in end])
    print('m=%.1f'%m); 
    for i,r_ in enumerate(rows):
        s='' if i==0 else ' share bare %.4f, with light %.4f'%((r_[1]/rows[i-1][1])**.5,(r_[2]/rows[i-1][2])**.5)
        print('  N=%d level bare %.3e with light %.3e'%r_[:3]+s,flush=True)
L=-np.log(tgt)
for w in (.5,.53,.54,.55,.47,.46): print('share %.2f: %.1f stages for the electron'%(w,(L+np.log(1-w*w))/-np.log(w)))
