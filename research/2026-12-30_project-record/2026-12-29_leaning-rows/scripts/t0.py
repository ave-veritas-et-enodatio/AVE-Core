import numpy as np, time
from rows2d import *
# check 1: the lone row of the old work: edge 200, gentle, fastest 3.4e-4, by dense levels on rings is a different shape; test first the even grid: rates of an even lean
# check on energy symmetry: without absorber levels come in +-pairs
V,L,g,r=quad(8,0,L=4); M=dense(V,L,0*g); w=np.linalg.eigvals(M); print('sum of levels',abs(w.sum()),' largest growth',w.real.max(),' smallest',w.real.min())
for m in (0,1,2,3):
    t=time.time(); V,L,g,r=quad(8,m,L=6); M=dense(V,L,g); w=np.linalg.eigvals(M); i=np.argsort(-w.real)[:6]; print('R=8 m',m,len(w),np.round(w[i],5),'%.1fs'%(time.time()-t))
V,L,g,r=quad(8,0,L=6)
print(np.sort_complex(near(V,L,g,0.02+0.0j,k=6)))
