"""What does a stretch at the same volume cost light's noise on neat rows?  Exact sums over all waves the rows can carry, nothing stepped in time.  Units hbar = c = s = 1.
E0(g) = sum over waves of half their beat (two kinds of light wave), per part.  Stretch along the rows: lengths e^{h/2}, e^{-h/2}, 1.  Slantwise: the same turned by 45 degrees.
Stiffness = second derivative of E0 with respect to h (energy = stiffness h^2/2 ... quoted as in the first note by the factor found for nearest neighbors)."""
import numpy as np
def zone(n=72):
    k=(np.arange(n)+.5)*2*np.pi/n-np.pi; return np.stack(np.meshgrid(k,k,k,indexing='ij'),-1).reshape(-1,3)
def metric(h,slant):                                                      # g^{-1/2}: how a stretch shortens the turn per length
    d=np.diag([np.exp(-h/2),np.exp(h/2),1.0])
    if slant: c=np.sqrt(.5); R=np.array([[c,-c,0],[c,c,0],[0,0,1]]); d=R@d@R.T
    return d
def smooth(x): x=np.clip(x,0,1); return x**4*(35-84*x+70*x*x-20*x**3)
def flat(q,a=1.2,b=2.4,top=1.9):                                          # beat = length of the turn up to a, the same for all waves beyond b
    w=smooth((q-a)/(b-a)); return q*(1-w)+top*w
def near(k,e): g=e@e; s=2*np.sin(k/2); S=np.sin(k); q=((s*s)*np.diag(g)).sum(1)+sum(g[i,j]*S[:,i]*S[:,j] for i in range(3) for j in range(3) if i!=j); return np.sqrt(np.maximum(q,0))
def round_flat(k,e): return flat(np.sqrt(((k@e)**2).sum(1)))
def uneven_flat(k,e):                                                     # short waves outrun light, unevenly along the rows, and all beat alike near the zone's edge.  Everything read in stretched lengths
    q=k@e; r=np.sqrt((q**2).sum(1)); lead=np.sqrt((q**2*(1+(q/1.3)**6)).sum(1)); w=smooth((r-1.6)/(2.9-1.6)); return lead*(1-w)+2.6*w
def rows_flat(k,e):                                                       # the same flat top, but tied to the rows and not to the stretched length
    q=np.sqrt(((k@e)**2).sum(1)); r=np.sqrt((k**2).sum(1)); w=smooth((r-1.2)/(2.4-1.2)); return q*(1-w)+1.9*w
def stiff(f,slant,k,h=0.04):
    E=[f(k,metric(x,slant)).mean() for x in (-h,0,h)]; return (E[0]-2*E[1]+E[2])/h/h          # two waves x half a beat
if __name__=='__main__':
    for nm,f in (('nearest neighbors',near),('flat top tied to the rows',rows_flat),('flat top read in stretched length, round',round_flat),('the same, uneven, short waves outrun light',uneven_flat)):
        for n in (48,72,96):
            k=zone(n); print('%-46s grid %3d: along the rows %+.2e, slantwise %+.2e hbar c/s^4'%(nm,n,stiff(f,0,k),stiff(f,1,k)),flush=True)
    # how exactly does the rule have to hold?  top beat that still feels a share d of the stretch, in the rows' own way
    k=zone(96)
    for d in (1e-1,1e-2,1e-3):
        def leak(k,e,d=d): return round_flat(k,e)+d*(near(k,e)-near(k,np.eye(3)))
        print('if a share %.0e of the rows\' own way is left: %+.2e hbar c/s^4, that is %.2f times the share'%(d,stiff(leak,0,k),stiff(leak,0,k)/d))
    # larger stretches, not just small ones
    for h in (0.02,0.1,0.2): e0=round_flat(k,np.eye(3)).mean(); print('stretch by %.0f percent: noise changes by %+.1e of itself, nearest neighbors by %+.1e'%(100*h,round_flat(k,metric(h,0)).mean()/e0-1,near(k,metric(h,0)).mean()/near(k,np.eye(3)).mean()-1))
    # how long are the links?  strength of light's own links (beat squared) with distance along a row
    kk=(np.arange(256)+.5)*2*np.pi/256-np.pi; K=np.stack([kk,0*kk,0*kk],1)
    n=64; q=(np.arange(n))*2*np.pi/n-np.pi; Q=np.stack(np.meshgrid(q,q,q,indexing='ij'),-1).reshape(-1,3); w2=round_flat(Q,np.eye(3))**2
    for r in (1,2,4,8,12,16,20,24): print('  link to the %2dth neighbor along a row: %.1e'%(r,abs((w2*np.cos(Q[:,0]*r)).mean())))
