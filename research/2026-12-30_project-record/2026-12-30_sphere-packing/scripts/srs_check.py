import numpy as np
from netnumbers import net, held
n, links, cell, r = net('srs')
for Ns in ((10,20,40),(16,32,64)):
    v=[held(n,links,np.ones(len(links)),cell,N)[0] for N in Ns]
    A=np.array([[1,1/N,1/N**3] for N in Ns]); print(Ns, v, np.linalg.solve(A,v)[0])
