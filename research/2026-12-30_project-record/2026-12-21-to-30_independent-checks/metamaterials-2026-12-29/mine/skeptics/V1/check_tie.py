src=open('/home/user/audit61/sk/V1/lighttie2.py').read().split("if __name__")[0]; exec(src)
N=8
L=np.zeros((32,2),complex); R=L.copy()
for i in range(8): L[4*i:4*i+4]=cL*(-.5)**i*.75**.5; R[4*(7-i):4*(8-i)]=cR*(-.5)**i*.75**.5
for n in (14,20,28): print('matrix program n=%d'%n,(np.trace(L.conj().T@sigma(np.zeros(3),-2.5,8,n,[np.zeros(3)])[0]@R@U0.conj().T)/2).real,flush=True)
for ng,nv in ((12,16),(18,24),(24,32)): print('stage by stage',ng,nv,ties(-2.5,[8],(0,np.pi),ng=ng,nv=nv,center=(0,0,0),mult=1)[0].real,flush=True)
# faces only, at full depth, finer, M there -1.51
Ns=[60,66]; r1=ties(-2.51,Ns,(0,1.4),ng=11,nv=20,mwall=-2.531); l=np.log(abs(r1.real)); s=(l[1]-l[0])/6; print('M -1.51:',r1.real,'electron at N=%.1f'%(60+(np.log(tgt)-l[0])/s))
