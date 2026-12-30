# own check: rule of skeptic T2 on centered cubes: where does a wall wave exist (|M|<1) with small |d|? grid over the zone, two sublattices
import numpy as np
c,s=np.cos,np.sin
n=161; q=np.linspace(-2*np.pi,2*np.pi,n)  # covers the zone of centered cubes several times
X,Y,Z=np.meshgrid(q,q,q,indexing='ij')
d=[s(X)*(c(Y)+c(Z))/2,s(Y)*(c(Z)+c(X))/2,s(Z)*(c(X)+c(Y))/2]
g=x_=2.;eta=.06
F=g*(c(X)*c(Y)+c(Y)*c(Z)+c(Z)*c(X))/3+x_*(2*c(X/2)*c(Y/2)*c(Z/2)-(c(X)+c(Y)+c(Z))/3)
M=.56+(g+x_)-F+eta*s(X/2)*s(Y/2)*s(Z/2)+.03*(1-c(X/2)*c(Y/2)*c(Z/2))
D=np.sqrt(sum(a*a for a in d)); wall=abs(M)<1
u=np.stack([X,Y,Z],-1)
def dist(k0):  # distance to nearest copy k0 + G, G=2pi(h,k,l), h+k+l even
    best=np.full(X.shape,1e9)
    for h in range(-3,4):
        for k in range(-3,4):
            for l in range(-3,4):
                if (h+k+l)%2: continue
                G=2*np.pi*np.array([h,k,l]); best=np.minimum(best,np.linalg.norm(u-k0-G,axis=-1))
    return best
P=np.pi*np.ones(3); ds=[dist(0*P),dist(P),dist(-P)]; dm=np.minimum.reduce(ds)
for r in (0.3,0.6,1.0): print('wall waves farther than',r,'from all three copies: least |d| =',D[wall&(dm>r)].min() if (wall&(dm>r)).any() else 'none')
print('share of zone with wall waves',wall.mean()); print('least gap inside: min over k of sqrt(d^2+(|M|-1)^2)=%.3f'%np.sqrt(D**2+(abs(M)-1)**2).min())
print('largest reach of wall region from a copy: %.2f'%dm[wall].max(),' M at copies',[float(M[np.unravel_index(np.argmin(x),x.shape)].round(3)) for x in ds])
