"""The short proof in numbers. (1) Shift by one part = turn factor exp(i k): goes round once as k runs over a whole turn. exp(i p(k)) with p smooth and back to itself after a whole turn: goes round nought times, for one wave per part or for any finite number f (determinant).
(2) Additive and smooth and back to itself = nought: the best local momentum with links that reach n parts, how far off is it in the worst place, and up to which turn per part is it true to 1 percent and to 1e-9?"""
import numpy as np
k=np.linspace(-np.pi,np.pi,20001)
wind=lambda z: np.unwrap(np.angle(z))[-1]-np.unwrap(np.angle(z))[0]
print('shift by one part goes round %.0f time(s)'%(wind(np.exp(1j*k))/(2*np.pi)))
rng=np.random.default_rng(1)
for f in (1,2,3):
    W=[]
    for _ in range(200):
        P=np.zeros((len(k[::20]),f,f),complex)
        for n in range(0,5):
            A=rng.normal(size=(f,f))+1j*rng.normal(size=(f,f)); P+=np.exp(1j*n*k[::20])[:,None,None]*A; P+=np.exp(-1j*n*k[::20])[:,None,None]*A.conj().T
        w,U=np.linalg.eigh(P); D=np.exp(1j*w.sum(1)); W.append(wind(D)/(2*np.pi))
    print('%d wave(s) per part, 200 random local generators: go round %.0f to %.0f times; the shift goes round %d'%(f,min(W),max(W),f))
from meet import coef
x=np.linspace(1e-4,np.pi,40000)
for n in (1,2,4,8):
    a=coef(n); F=sum(a[d-1]*np.sin(d*x) for d in range(1,n+1)); err=np.abs(F/x-1); print('links reach %2d: true to 1 percent up to %.2f, to 1e-9 up to %.2g turn per part; at half a turn (k = pi) it is %.2g instead of 3.14'%(n,x[np.argmax(err>.01)],x[np.argmax(err>1e-9)],F[-1]))
