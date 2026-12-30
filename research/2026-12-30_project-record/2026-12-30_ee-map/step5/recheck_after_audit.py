import sys; sys.path[:0]=['/mnt/project-files/ee-map/step5']
import outside_source as O, numpy as np
from scipy.stats import chi2
OUT=((.02760,.00010),(172.60,.27))
for rows in (O.ROWS,[r for r in O.ROWS if r!='wz17']):
    p,e,rho,c,_=O.fit(rows); D=np.array([p[0]-OUT[0][0],p[1]-OUT[1][0]]); V=np.array([[e[0]**2+OUT[0][1]**2,rho*e[0]*e[1]],[rho*e[0]*e[1],e[1]**2+OUT[1][1]**2]]); b=float(D@np.linalg.solve(V,D))
    print(len(rows),'rows: load %.4f +- %.4f, top %.1f +- %.1f, both against the outside: odds %.2f'%(p[0],e[0],p[1],e[1],chi2.sf(b,2)))
# one knob for all three leptons' ties to the Higgs, by the same share: rates over the sum, tau 0.91(9), muon 1.31(29)
w=1/.09**2+1/.29**2; m=(.91/.09**2+1.31/.29**2)/w; s=w**-.5; print('shared tie to the Higgs: rate %.3f +- %.3f, tie at three uncertainties %.2f to %.2f'%(m,s,(m-3*s)**.5,(m+3*s)**.5))
# gallium against the Sun in the same metal, with and without the newer chance to catch
for a,ea,nm in ((.795,.028,'older'),(.82,.030,'newer, six runs')): print(nm,'%.1f apart from 0.980 +- 0.050'%((.980-a)/(ea**2+.05**2)**.5))
print('lattices 7132 +- 61 against older readings 6931 +- 40: %.1f apart'%((7132-6931)/(61**2+40**2)**.5))
