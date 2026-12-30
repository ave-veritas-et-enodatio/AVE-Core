# What can DESI's whole map (2027) say on the drift? Formula and dice. Then the energy side and the turn of light's polarization.
import math, random
random.seed(44)
P=lambda z:0.5*math.erfc(z/math.sqrt(2))
g=47/30.          # galaxies and quasars in the whole map against the first three years: information, if spread alike
print("growth of information taken: %.2f"%g)
for x in (2.7,3.2,3.8):
    f=math.sqrt(g)
    mr,sr=f*x,math.sqrt(g-1); ms,ss=x/f,math.sqrt((g-1)/g)
    print("today %.1f sigma | drift real: %.1f +- %.2f, 5 or more %4.1f %%, 3 to 5 %4.1f %%, under 3 %4.1f %% | steady: %.1f +- %.2f, 5 or more %.3f %%, under 3 %4.1f %%"%(
        x,mr,sr,100*P((5-mr)/sr),100*(P((3-mr)/sr)-P((5-mr)/sr)),100*(1-P((3-mr)/sr)),ms,ss,100*P((5-ms)/ss),100*(1-P((3-ms)/ss))))
# dice for x=3.2: old data give 3.2 with error 1 (information 1), new data independent with information g-1
N=400000; x=3.2; c=[0,0,0]; d=[0,0,0]
for _ in range(N):
    for real,box in ((True,c),(False,d)):
        true = x+random.gauss(0,1) if real else 0.0
        new  = true+random.gauss(0,1/math.sqrt(g-1))
        z=(x+(g-1)*new)/g*math.sqrt(g)
        box[0 if z>=5 else 1 if z>=3 else 2]+=1
print("dice, today 3.2: real %.1f / %.1f / %.1f %%, steady %.3f / %.1f / %.1f %% (5 or more / 3 to 5 / under 3)"%tuple(100*v/N for v in c+d))
# energy: one cubic metre of today's room since redshift 0.5
rho0=5.25e-10
def rho(a,w0,wa): return a**(-3*(1+w0+wa))*math.exp(-3*wa*(1-a))
def book(w0,wa,z=0.5,n=20000):
    a0=1/(1+z); start=rho(a0,w0,wa)*a0**3; W=0
    for i in range(n):
        a=a0+(1-a0)*(i+0.5)/n; W+=-(w0+wa*(1-a))*rho(a,w0,wa)*3*a*a*(1-a0)/n
    return start*rho0,W*rho0,rho0
for name,w0,wa in (("steady",-1,0),("drift, 2025 fit with Pantheon+",-0.838,-0.62),("drift, 2025 fit with DES",-0.752,-0.86)):
    s,W,e=book(w0,wa); print("%-32s there at redshift 0.5: %.2e J, in from the pull: %.2e J, there today: %.2e J, miss %.1e"%(name,s,W,e,s+W-e))
# the turn of polarization
a=1/137.035999; print("1/137 of a radian = %.3f degrees, half of it %.3f"%(math.degrees(a),math.degrees(a)/2))
for b,s in ((0.277,0.057),(0.20,0.20/2.7)): print("turn %.3f +- %.3f: %.1f sigma, error has to shrink by %.2f for 5"%(b,s,b/s,5*s/b))
for s in (0.078,0.055): print("BICEP3 alone at %.3f: %.1f to %.1f sigma"%(s,0.20/s,0.277/s))
# sugar water: every voxel with the same hand, turn per metre = hand * k^2 * width, waves were shorter by (1+z) before
cl=299792458.; H0=67.4e3/3.0857e22; Om,Or=0.315,9.2e-5; OL=1-Om-Or
I=0; n=200000; umax=math.log(1091)
for i in range(n):
    u=(i+0.5)/n*umax; z1=math.exp(u); I+=z1*z1/math.sqrt(Om*z1**3+Or*z1**4+OL)*umax/n   # (1+z)^2 c dt, dt=du/H
way=cl/H0*I
for nu in (90e9,150e9):
    k=2*math.pi*nu/cl
    print("sugar water at %.0f GHz: voxels 1e-31 m with a full hand turn the oldest light by %.1e rad; 0.3 degrees leave a hand of %.0e at most"%(nu/1e9,k*k*1e-31*way,math.radians(0.3)/(k*k*1e-31*way)))
print("between 90 and 150 GHz such a turn grows by %.1f"%((150/90)**2))
print("factors still missing: drift %.2f to %.2f in sharpness (from 3.2 and 2.7), %.1f to %.1f in data"%(5/3.2,5/2.7,(5/3.2)**2,(5/2.7)**2))
