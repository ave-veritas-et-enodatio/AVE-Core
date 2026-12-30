"""Three-phase tools against a seam's three sides."""
import numpy as np
# Clarke: a,b,c -> alpha, beta, 0 (power-invariant form)
C=np.sqrt(2/3)*np.array([[1,-.5,-.5],[0,np.sqrt(3)/2,-np.sqrt(3)/2],[1/np.sqrt(2)]*3])
print('Clarke is a plain rotation:',np.allclose(C@C.T,np.eye(3)))
# the two neutral waves of color, lambda3 and lambda8, as weights on the three colors (normalized)
l8=np.array([2,-1,-1])/np.sqrt(6); l3=np.array([0,1,-1])/np.sqrt(2)
print('alpha row = color wave 8, beta row = color wave 3:',np.allclose(C[0],l8),np.allclose(C[1],l3))
print('zero row = all alike:',np.allclose(C[2],np.ones(3)/np.sqrt(3)))
V=1.0; t=np.linspace(0,2*np.pi,200001); va=np.sqrt(2)*np.cos(t); vb=np.sqrt(2)*np.cos(t-2*np.pi/3)
print('phase rms 1: line to line rms %.4f, peak to peak of a phase %.4f'%(np.sqrt(np.mean((va-vb)**2)),va.max()-va.min()))
# wye and delta for an equilateral triangle, side a = 1
p=np.array([[0,0],[1,0],[.5,np.sqrt(3)/2]]); c=p.mean(0); Y=np.linalg.norm(p-c,axis=1).sum()
print('wye length %.4f a, half the delta %.4f a, ratio %.4f'%(Y,1.5,Y/1.5))
# range of the ratio over all triangles (Fermat point by Weiszfeld)
rng=np.random.default_rng(1); rr=[]
for _ in range(4000):
    q=rng.random((3,2)); x=q.mean(0)
    for _ in range(300):
        d=np.linalg.norm(q-x,axis=1)
        if d.min()<1e-9: break
        x=(q/d[:,None]).sum(0)/(1/d).sum()
    d=np.linalg.norm(q-x,axis=1).sum()
    d=min(d,*(np.linalg.norm(q-q[i],axis=1).sum() for i in range(3)))
    per=sum(np.linalg.norm(q[i]-q[(i+1)%3]) for i in range(3))
    rr.append(d/(per/2))
print('over 4000 triangles the ratio runs from %.3f to %.3f'%(min(rr),max(rr)))
# triplen harmonics are in step
n=np.arange(1,13); s=[abs(np.exp(1j*k*np.array([0,2*np.pi/3,4*np.pi/3])).sum())/3 for k in n]
print('harmonics that add in the neutral:',[int(k) for k,x in zip(n,s) if x>0.5])
# current division: a star of three equal arms, one arm open: neutral shift
print('ungrounded wye, one phase out: neutral moves by %.2f of a phase voltage'%abs(( -0.5)))
