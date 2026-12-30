# T4 point 3: three waves meeting on a row, by own sum. k in turns per part (whole turn = 1)
import numpy as np
N=240; n=np.arange(-N//2,N//2)
def F(x,K):   # smooth, exactly nought from K on; flat 1 below K/2
    x=np.abs(x)/K; t=np.clip((x-0.5)/0.5,0,1)
    f=lambda y:np.where(y>0,np.exp(-1/np.maximum(y,1e-12)),0.)
    return f(1-t)/(f(1-t)+f(t))
def lost(K,legs=3):
    w=F(n/N,K) if K else np.ones(N)
    # weight |w1 w2 w3|^2 of triples with sum = 0 and of those with sum = a whole turn
    full=np.convolve(w**2,w**2)
    for _ in range(legs-2): full=np.convolve(full,w**2)
    s=np.arange(len(full))-legs*(N//2)
    z=full[s==0].sum(); u=sum(full[s==j*N].sum() for j in range(-legs,legs+1) if j)
    return u/(z+u)
print("share of meetings that lose a whole turn")
for K in (None,0.5,0.45,0.4,0.35,1/3,0.33,0.25): print("  3 waves, cut at",K and round(K,3),"turn: %.3e"%lost(K),"  4 waves: %.3e"%lost(K,4),"  6 waves: %.3e"%lost(K,6))
# link law in space
M=2**14; k=np.fft.fftfreq(M)
print("fade of the links |f(r)|/f(0): largest in r..1.5r")
for K in (1/3,0.25):
    f=np.abs(np.fft.ifft(F(k,K)));f/=f[0]
    print("  cut",round(K,3),[(r,"%.1e"%f[r:r+r//2].max()) for r in (3,10,20,40,80,160,320,640)])
# fits: exp(-c r) would have constant slope; look at the slope of ln f
f=np.abs(np.fft.ifft(F(k,1/3)));f/=f[0]; env=lambda r:np.log(f[r:r+r//2].max())
print("  slope of ln f per part:",[(r,round((env(2*r)-env(r))/r,4)) for r in (10,20,40,80,160)])
# charge at every place: Ward rule on a row: G(p,q)*2sin(q/2) must equal D(p+q)-D(p); the grip a cut-off meeting has: F(p)F(p+q)G
D=lambda p:2-2*np.cos(2*np.pi*p)
p=n/N; q=0.05; need=D(p+q)-D(p); K=1/3
wrap=lambda x:(x+0.5)%1-0.5
have=F(p,K)*F(wrap(p+q),K)*need
print("q=0.05 turn: charge missing at a place, largest |need-have|/max need: %.2f; waves of a charge sitting on ONE place that lie beyond the cut: %.0f %%"%(np.max(abs(need-have))/np.max(abs(need)),100*np.mean(abs(p)>K)))
print("with charge kept (no cut), share of electron waves a light wave of q turns carries over the edge (whole turn lost): q itself =",np.mean(abs(p+q)>0.5))
# commutator check on real matrices: two particles on a ring, contact force with and without the cut; P = sum of k
Nr=15; kk=np.arange(-(Nr//2),Nr//2+1)/Nr
def comm(K):
    w=F(kk,K) if K else np.ones(Nr); 
    V=np.zeros((Nr*Nr,Nr*Nr)); P=np.array([a+b for a in kk for b in kk])
    for i,(a,b) in enumerate([(a,b) for a in range(Nr) for b in range(Nr)]):
        for j,(c,d) in enumerate([(c,d) for c in range(Nr) for d in range(Nr)]):
            x=kk[a]+kk[b]-kk[c]-kk[d]
            if abs(x-round(x))<1e-9: V[i,j]=w[a]*w[b]*w[c]*w[d]
    C=P[:,None]*V-V*P[None,:]; return np.linalg.norm(C)/np.linalg.norm(V)
print("two particles, |[P,V]|/|V|: no cut %.3f, cut 0.45 %.3f, cut 0.33 %.3f, cut 0.25 turn %.1e"%(comm(None),comm(.45),comm(1/3),comm(.25)))
