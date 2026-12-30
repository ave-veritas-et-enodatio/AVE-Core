# Series and parallel reduction of the four-dimensional grid (Migdal-Kadanoff, factor 2):
# series: four cells tiled in a plane -> each Fourier (character) ratio to the power 4
# parallel: four planes moved onto one -> weight function to the power 4
# A flow of the first ratio to zero means "held" (strong coupling).
import numpy as np
from numpy.polynomial.legendre import leggauss
def u1(beta,steps):
    M=4096; th=2*np.pi*np.arange(M)/M
    f=np.exp(beta*(np.cos(th)-1)); out=[]
    for s in range(steps):
        c=np.fft.rfft(f).real/M; c=c/c[0]; out.append(c[1])
        c=np.clip(c,0,None)**4
        f=np.fft.irfft(c*M,M); f=np.clip(f,0,None); f=(f/f.max())**4
    return out
def su2(beta,steps,J=400):
    # class functions of the half angle t in (0,pi), Haar weight (2/pi) sin^2 t, characters sin(n t)/sin t
    x,w=leggauss(1600); t=(x+1)*np.pi/2; w=w*np.pi/2*(2/np.pi)*np.sin(t)**2
    n=np.arange(1,J+1); chi=np.sin(np.outer(n,t))/np.sin(t)
    f=np.exp(beta*(np.cos(t)-1)); out=[]
    for s in range(steps):
        c=(chi*(w*f)).sum(1)/n; c=c/c[0]; out.append(c[1])
        c=np.clip(c,0,None)**4
        f=(chi*(n*n*c/n)[:,None]).sum(0); f=np.clip(f,0,None); f=(f/f.max())**4
    return out
for b in (0.9,1.2,1.6,2.0,2.5):
    r=u1(b,4000); k=next((i for i,v in enumerate(r) if v<0.1),None)
    print('light U(1)  beta',b,'first ratio at steps 0,10,100,1000:',[round(r[i],4) for i in (0,10,100,1000)],'held after steps:',k)
for b in (2.0,2.4,3.0,4.0,6.0):
    r=su2(b,200); k=next((i for i,v in enumerate(r) if v<0.1),None)
    print('color SU(2) beta',b,'first ratio at steps 0,5,20:',[round(r[i],4) for i in (0,5,20)],'held after steps:',k)
