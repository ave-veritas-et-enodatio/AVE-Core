# Extra, not frozen: check of the two couplings against each other. A contact pattern that is a pure
# difference of a sphere function f changes nothing physical, so with its frequency set to zero the
# sent-and-taken-back term and the jitter term must cancel exactly at second order.
import numpy as np, math, json, scipy.sparse as sp
from br_dress import build, bloch_vec, PINV
out=[]
for L in (4,6):
    B=build(L); N,NL=B['N'],B['NL']; tail,head,pos=B['tail'],B['head'],B['pos']
    Adj=sp.coo_matrix((np.ones(2*NL),(np.r_[tail,head],np.r_[head,tail])),shape=(N,N)).toarray(); al,V=np.linalg.eigh(Adj)
    Brec=2*np.pi*PINV.T
    for qm in ((1,0,0),(1,1,0),(2,1,0)):
        q=np.array(qm)@Brec/L; f=np.cos(pos@q)+0.3*np.sin(pos@q); eps=f[head]-f[tail]
        t=0.05; psi=np.ones(N)/math.sqrt(N); lk=3.0
        W=-1j*(np.bincount(head,weights=eps*psi[tail],minlength=N)-np.bincount(tail,weights=eps*psi[head],minlength=N))
        C2=np.abs(V.T@W)**2; den=t*(lk-al); ok=den>1e-9
        para=-t*t*float(np.sum(C2[ok]/den[ok])); left=float(np.sum(C2[~ok]))
        dia=t*0.5*float(np.sum(eps**2*2*psi[head]*psi[tail]))
        out.append(dict(L=L,q=list(qm),para=para,dia=dia,sum=para+dia,weight_on_excluded_state=left))
for o in out: print(o)
json.dump(out,open('br_gauge.json','w'),indent=1)
