# Try to break point T3: does a far meter that reads all the energy inside freeze the inside, when the tie is weak and the medium has noise?
# Exactly solvable toy: a clock with two levels (gap eps) whose ENERGY pulls on a line of coupled springs (a local medium). hbar = 1.
# H = E*n + sum_k w_k a+a + E*n*sum_k g_k (a_k + a_k+)/sqrt(2 w_k), n = 0/1. Closed form: the clock's pointer <sx(t)>.
import numpy as np
N=400; m=0.02                       # sites and a small floor frequency so that the uniform mode stays finite
j=np.arange(N); 
D=np.zeros((N,N)); 
for i in range(N):
    D[i,i]=2+m*m; D[i,(i+1)%N]=-1; D[i,(i-1)%N]=-1
w2,V=np.linalg.eigh(D); w=np.sqrt(w2)
eps=0.05                             # clock's gap, slow against the medium
for g in [0.01,0.1,1.0,10.0,100.0]:
    s=g*eps*V[0,:]                   # force on mode k when the upper level is filled, clock sits at site 0
    q=s/w2                           # static shift of mode k
    nk=0.5*w*q**2                    # mean number of quanta in the shift
    far=(V@q)[N//4]                  # static displacement a quarter of the way round: the far meter's reading
    noise=np.sqrt(np.sum(V[N//4,:]**2/(2*w)))
    # start dressed (each level with its own settled medium): the pointer turns at the shifted gap, its size is the overlap
    overlap=np.exp(-0.5*np.sum(nk)*1.0)
    shift=0.5*np.sum(s**2/w2)
    print('tie %6.2f: far meter reads %.2e, its own noise %.2f, pointer size %.4f, beat %.5f instead of %.5f'%(g,far,noise,overlap,eps-shift,eps))
hbar=1.054571817e-34; G=6.67430e-11; c=2.99792458e8; e=1.602176634e-19
EP=(hbar*c**5/G)**.5; print('Planck energy %.3e J; 1 eV is %.1e of it, squared %.1e; 1 kJ squared %.1e'%(EP,e/EP,(e/EP)**2,(1e3/EP)**2))
