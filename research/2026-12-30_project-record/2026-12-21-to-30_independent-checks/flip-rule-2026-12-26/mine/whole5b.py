exec(open('whole5.py').read().split("for x in (3.,6.)")[0])
u=max(U,key=lambda u:sum(tri(u))); print("ring signs",tri(u))
for x in (3.,6.):
    print("x",x,"exclusion lowest",[round(min(big.free(N,s,z,x,.75,e)[0]/N for z in U),4) for e in (1,-1)],"(+-+) all rings of three minus: %.4f"%(big.level(N,s,u,(1,-1,1),x,.75,1,tol=1e-6)[0]/N),flush=True)
print("check by states (---): %.4f, free %.4f"%(big.level(N,s,u,(-1,-1,-1),3.,.75,1,tol=1e-6)[0]/N,big.free(N,s,u,3.,.75)[0]/N))
