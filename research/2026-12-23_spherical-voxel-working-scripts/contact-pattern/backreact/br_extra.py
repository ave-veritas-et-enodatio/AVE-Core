# Extra, not frozen: how the added inertia is shared out by wavelength (L = 10).
import numpy as np, math, json, scipy.sparse as sp
from br_dress import build, bloch_vec, H2RHO, PINV
L=10; B=build(L); N,NL=B['N'],B['NL']; tail,head,R,pos=B['tail'],B['head'],B['R'],B['pos']
K=(R.T@R).toarray(); lam,E=np.linalg.eigh(K); keep=lam>1e-8; lam=lam[keep]; E=E[:,keep]; hw=np.sqrt(lam/32); A2=H2RHO/(2*hw)
Adj=sp.coo_matrix((np.ones(2*NL),(np.r_[tail,head],np.r_[head,tail])),shape=(N,N)).toarray(); al,V=np.linalg.eigh(Adj)
Sh=sp.csr_matrix((np.ones(NL),(head,np.arange(NL))),shape=(N,NL)); St=sp.csr_matrix((np.ones(NL),(tail,np.arange(NL))),shape=(N,NL))
Brec=2*np.pi*PINV.T; ks=[np.zeros(3),Brec[0]/L]
waves=[5,7,10,14,20]; out={'L':L,'hw_max':float(hw.max()),'hw_min':float(hw.min())}
dat={}
for ki,k in enumerate(ks):
    lk,u=bloch_vec(k,B['nb']); psi=np.array([u[i%4]*np.exp(1j*np.dot(k,pos[i])) for i in range(N)])/math.sqrt(L**3)
    W=-1j*(Sh@(E*psi[tail][:,None])-St@(E*psi[head][:,None])); C2=np.abs(V.T@W)**2
    hop=2*np.real(np.conj(psi[head])*psi[tail]); dia_mode=0.5*((E**2).T@hop)*A2      # per wave, t = 1
    for t in (0.005,0.025,1/12):
        den=(-t*al)[:,None]+hw[None,:]+t*lk; para_mode=-(C2/den).sum(axis=0)*A2*t*t
        dat[(ki,t)]=(lk,para_mode+t*dia_mode,para_mode,t*dia_mode)
rows=[]
for t in (0.005,0.025,1/12):
    de=-t*(dat[(1,t)][0]-dat[(0,t)][0]); tot=dat[(1,t)][1]-dat[(0,t)][1]; par=dat[(1,t)][2]-dat[(0,t)][2]; dia=dat[(1,t)][3]-dat[(0,t)][3]
    row={'t':t,'r_total':float(tot.sum()/de)}
    for w in waves:
        m=hw<2*math.pi/w
        row[f'share_longer_than_{w}d']=float(tot[m].sum()/tot.sum()); row[f'waves_longer_than_{w}d']=int(m.sum())
        row[f'share_para_{w}d']=float(par[m].sum()/par.sum()); row[f'share_dia_{w}d']=float(dia[m].sum()/dia.sum())
    rows.append(row)
out['rows']=rows; print(json.dumps(out,indent=1)); json.dump(out,open('br_extra.json','w'),indent=1)
