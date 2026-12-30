"""S3. The makers that can be put on a bench, in numbers. Closed formulas and small matrices only."""
import numpy as np
print('A. Rows pumped in step: both carriers of a still line wave together, eps=1+a cos(gz-Wt), mu=1+a cos(gz-Wt+phase). u = W/(g c)')
print('   by averaging: lean = -(a^2/2) cos(phase) u/(1-u^2)   (checked here on 13 side waves)')
def floquet(a,u,ph,w=1e-3,g=1.0,N=6):
    # E=sum E_n exp(i(k+n g)z - i(w+n W)t); (k+ng)E=(w+nW)B, (k+ng)H=(w+nW)D, D=eps E, B=mu H
    n=np.arange(-N,N+1); W=u*g; m=len(n); I=np.eye(m); up=np.eye(m,k=-1)   # factor exp(i(gz-Wt)) raises n
    eps=I+a/2*(up+up.T); mu=I+a/2*(np.exp(1j*ph)*up+np.exp(-1j*ph)*up.T); O=np.diag(w+n*W); K=np.diag(n*g)
    # k E = O mu H - K E ; k H = O eps E - K H
    M=np.block([[-K,O@mu],[O@eps,-K]]); k=np.linalg.eigvals(M); 
    f=k[np.argmin(abs(k-w))]; b=k[np.argmin(abs(k+w))]; return f.real/w,b.real/w
for a,u,ph in ((0.1,0.5,0),(0.1,0.5,np.pi),(0.1,0.5,np.pi/2),(0.1,2.0,0),(0.02,0.3,0)):
    f,b=floquet(a,u,ph); lean=(1/f-1/abs(b))/2; print('   depth %.2f, u=%.1f, phase %.2f: pace with the pump %.6f, against %.6f, lean %+.3e, formula %+.3e'%(a,u,ph,1/f,1/abs(b),lean,-(a*a/2)*np.cos(ph)*u/(1-u*u)))
for nm,L in (("the Earth's 370 km/s, at the ground",3.43e-12),("the Earth's turning, at the ground",7.15e-16),('one part in ten',0.1)):
    print('   depth for a lean of %.2e (%s) at u=1/2: %.1e'%(L,nm,np.sqrt(3*L)))
print()
print('B. A wind that is pushed: stream of a second stuff, density rho, between still rows; light on the rows feels wind w as +w.P')
print('   energy rho w^2/2 + w.P -> lowest at w = -P/rho: against the motion. (Same rule as S1.)')
print()
print('C. Frozen arrows: a link with an arrow crossed with a magnet leans. Its own energy has a floor only for lean below light\'s pace:')
for v in (0.5,1.0,1.5): print('   lean %.1f: lowest share of the link energy %+.2f'%(v,np.linalg.eigvalsh([[1,v],[v,1]])[0]))
print()
print('D. Taking momentum in and matching the slowing')
print('   if the whole lean is off Einstein\'s by the share e: alpha_1 = 8e, alpha_2 = e in the usual test numbers.')
print('   |alpha_1| < some 4e-5 -> e < 5e-6; |alpha_2| < 1.6e-9 -> e < 1.6e-9')
