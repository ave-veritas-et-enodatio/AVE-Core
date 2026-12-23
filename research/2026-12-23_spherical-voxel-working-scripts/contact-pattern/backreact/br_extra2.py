# Extra, not frozen: the share of added inertia from long waves at L = 10, shell by shell,
# so that the two ways of measuring a wave's length (by frequency, by wave number) can both be read off.
import numpy as np, math, json, itertools, scipy.sparse as sp
from br_dress import build, bloch_vec, H2RHO, PINV
L=10; B=build(L); N,NL=B['N'],B['NL']; tail,head,R,pos=B['tail'],B['head'],B['R'],B['pos']
K=(R.T@R).toarray(); lam,E=np.linalg.eigh(K); keep=lam>1e-8; lam=lam[keep]; E=E[:,keep]; hw=np.sqrt(lam/32); A2=H2RHO/(2*hw)
Adj=sp.coo_matrix((np.ones(2*NL),(np.r_[tail,head],np.r_[head,tail])),shape=(N,N)).toarray(); al,V=np.linalg.eigh(Adj)
Sh=sp.csr_matrix((np.ones(NL),(head,np.arange(NL))),shape=(N,NL)); St=sp.csr_matrix((np.ones(NL),(tail,np.arange(NL))),shape=(N,NL))
Brec=2*np.pi*PINV.T; ks=[np.zeros(3),Brec[0]/L]
# shells of wave number in the block
G=[np.array(m)@Brec for m in itertools.product(range(-2,3),repeat=3)]
kn=[]
for m in itertools.product(range(L),repeat=3):
    if not any(m): continue
    k=np.array(m)@Brec/L; kn.append(min(np.linalg.norm(k-g) for g in G))
kn=np.sort(np.array(kn)); shells=[]
for v in kn:
    if shells and abs(shells[-1][0]-v)<1e-9: shells[-1][1]+=1
    else: shells.append([v,1])
dat={}
for ki,k in enumerate(ks):
    lk,u=bloch_vec(k,B['nb']); psi=np.array([u[i%4]*np.exp(1j*np.dot(k,pos[i])) for i in range(N)])/math.sqrt(L**3)
    W=-1j*(Sh@(E*psi[tail][:,None])-St@(E*psi[head][:,None])); C2=np.abs(V.T@W)**2
    hop=2*np.real(np.conj(psi[head])*psi[tail]); dia_mode=0.5*((E**2).T@hop)*A2
    for t in (0.005,0.025,1/12):
        den=(-t*al)[:,None]+hw[None,:]+t*lk; dat[(ki,t)]=(lk,-(C2/den).sum(axis=0)*A2*t*t+t*dia_mode)
order=np.argsort(hw); out={'L':L,'shells':[]}
for t in (0.005,0.025,1/12):
    tot=(dat[(1,t)][1]-dat[(0,t)][1])[order]; cum=np.cumsum(tot)/tot.sum(); n=0; rows=[]
    for (v,cnt) in shells[:8]:
        n+=2*cnt; rows.append(dict(wave_number=float(v),length_by_wave_number=float(2*math.pi/v),waves_up_to_here=n,top_frequency=float(hw[order][n-1]),length_by_frequency=float(2*math.pi/hw[order][n-1]),share_up_to_here=float(cum[n-1])))
    out['shells'].append(dict(t=t,rows=rows))
json.dump(out,open('br_extra2.json','w'),indent=1)
for s in out['shells']:
    print('t',round(s['t'],4))
    for r in s['rows']: print('   |k|',round(r['wave_number'],4),'len(k)',round(r['length_by_wave_number'],3),'waves',r['waves_up_to_here'],'len(freq) of last',round(r['length_by_frequency'],3),'share',round(r['share_up_to_here'],4))
