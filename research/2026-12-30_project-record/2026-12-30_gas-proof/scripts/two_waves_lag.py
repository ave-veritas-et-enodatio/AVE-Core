"""Cross-check of two_waves.py on Kelvin's cells, 2026-12-30, 18:10 UTC. The thread "Review the sphere packing proofs" has the share of pace squared
that a short wave loses, exact and by another road (its light_exact.py): 5/384 to 7/384 and 19/1152 of (2 pi A / wave)^2, A = edge of the cube.
Does my own code for foams give the same?"""
import runpy, io, os, contextlib, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
buf=io.StringIO()
with contextlib.redirect_stdout(buf): g=runpy.run_path(HERE+'/two_waves.py')
foam,values,waves=g['foam'],g['values'],g['waves']
nm,f=g['nets'][0][0],g['nets'][0][1]; n=f['n']; print(nm,n,'cells; cube edge A = (2/n)^(1/3) =',(2/n)**(1/3))
A=(2/n)**(1/3); C,G=values(f)
for name,u in (('along an edge',(1,0,0)),('face diagonal',(1,1,0)),('space diagonal',(1,1,1)),('odd direction',(.3,.7,.2))):
    e=np.array(u,float); e/=np.linalg.norm(e)
    for kA in (.1,.05):
        p=waves(f,C,G,e*kA/A)[n:n+2]; r=p/(kA/A)
        print('  %-15s kA=%.2f  1 - pitch/(ck) over (kA)^2: %.6f %.6f | 1 - (pitch/ck)^2 over (kA)^2: %.6f %.6f'%(name,kA,*((1-r)/kA**2),*((1-r**2)/kA**2)))
print('5/384=%.6f 7/384=%.6f 19/1152=%.6f 1/72=%.6f'%(5/384,7/384,19/1152,1/72))
want = {(1,0,0): (5/384, 5/384), (1,1,0): (5/384, 7/384), (1,1,1): (19/1152, 19/1152)}
for u, w in want.items():
    e = np.array(u, float); e /= np.linalg.norm(e); r = waves(f, C, G, e*.05/A)[n:n+2]/(.05/A); got = sorted((1 - r**2)/.05**2)
    assert np.allclose(got, w, rtol=2e-4), (u, got)
print('PASS: the three exact fractions come out, to 2 parts in 10,000')
