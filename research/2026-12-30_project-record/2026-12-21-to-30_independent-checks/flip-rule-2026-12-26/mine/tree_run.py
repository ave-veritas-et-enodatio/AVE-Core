from ttn2 import *
x,t=float(sys.argv[1]),float(sys.argv[2]); D=int(sys.argv[3]); eta=int(sys.argv[4]); room=int(sys.argv[5]); ways=sys.argv[6:]
for w in ways:
    way=tuple(-1 if ch=="-" else 1 for ch in w.replace("m","-").replace("p","+")); t0=time.time(); T=Tree(way,x,t,eta,room,D=5); T.run(((.3,20),(.1,15))); e5=T.energy(); T.D=D; T.run(((.1,8),(.03,15),(.01,12),(.003,10)))
    ex=tree_free(x,t,eta) if way==(-1,-1,-1) and not room else float("nan")
    print("tree x %g t %g eta %+d room %d way %s D %d: %.5f (D 5 rough %.4f) exact %.5f  cut %.1e  %.0f s"%(x,t,eta,room,w,D,T.energy(),e5,ex,T.cut,time.time()-t0),flush=True)
