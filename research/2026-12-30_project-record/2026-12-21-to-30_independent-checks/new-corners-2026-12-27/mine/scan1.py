from nc import *; import time
b=Piece(*ports(2,(0,0,1,1)),Q=0,mx=int(sys.argv[2])); x=float(sys.argv[1])
print("box of four corners, price",x,"at most",sys.argv[2],"ends; by F (bit=1 right):",flush=True)
E0={}
for F in (15,14,12,10,3,5,8,0): E0[F]=b.low(0,x,F=F)[0][0]; print("  T=0 sorts",format(F,'04b'),"%.5f  above all right %.5f"%(E0[F],E0[F]-E0[15]),flush=True)
for law in ('cos','sq'):
    v=None
    for T in (.05,.1,.2,.4,.7,1.,1.5,2.,3.,5.,8.):
        w,u=b.low(T,x,law,k=1,v0=v); v=u[:,0]; s=b.share(v); print("  %s T %.2f  E %.5f  over all right %.5f  plain share %s mean %.4f"%(law,T,w[0],w[0]-E0[15],s.round(3),s.mean()),flush=True)
