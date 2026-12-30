# lowest level of one part with energy x^2/2 + l x^4 + c x^6, when the range allowed for the swing is widened
import numpy as np
def low(l,c,L,N=400):
    x=np.linspace(-L,L,N);h=x[1]-x[0]
    return np.linalg.eigvalsh(np.diag(1/h**2+.5*x**2+l*x**4+c*x**6)-np.diag(np.full(N-1,.5/h**2),1)-np.diag(np.full(N-1,.5/h**2),-1))[0]
for l,c in((-.0127,0),(-.0127,.0002),(.0127,0)): print('steepness',l,'clamp',c,['%.2f'%low(l,c,L) for L in (6,10,15,20)])
