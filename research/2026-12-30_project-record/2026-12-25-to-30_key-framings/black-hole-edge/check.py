import math
G=6.67430e-11;c=2.99792458e8;hb=1.054571817e-34;eV=1.602176634e-19;Ms=1.98847e30;kB=1.380649e-23
s=3.5e-29;beat=hb*c/s
def R(m): return 2*G*m*Ms/c**2
M=9.62;r=R(M)
print('beat %.0f J, R %.0f m, 2R/c %.4g ms'%(beat,r,2*r/c*1e3))
# ring-down measure mu from the loudest merger, turning hole a=.68: 2(omega-m Omega)/kappa... e^(-2 pi mu)
a=.68;rp=1+math.sqrt(1-a*a);rm=1-math.sqrt(1-a*a);om=.5267;Om=a/(2*rp);kap=(rp-rm)/(2*(rp*rp+a*a))
mu=(om-2*Om)/kap;print('ring-down measure mu ~ %.2f (note uses about .63: one swing ten times the way left)'%mu)
m=.63
print('hot skin e^-2pi mu = %.3f; w needed for .35%%: %.3f'%(math.exp(-2*math.pi*m),-math.log(.0035)/(2*math.pi*m)))
# loose voxels, resistor 377 y_b/y_e
for v in(.5,.7,.886,.889):print('loose voxels, drift %.3f: back %.4f'%(v,((1-v)/(1+v))**2))
g=math.sqrt(.0035);print('ohms %.0f to %.0f, least drift %.3f'%(376.73*(1-g)/(1+g),376.73*(1+g)/(1-g),(1-g)/(1+g)))
# room of a layer one voxel out
print('room one voxel out: %.2f eV for %.2f suns, %.2g eV for 4.3e6 suns'%((s/(2*r))**2*M*Ms*c*c/eV,M,(s/(2*R(4.3e6)))**2*4.3e6*Ms*c*c/eV))
print('rate one voxel out %.2g; light needs %.2g s to cross at that pace; slip at our pace %.3g rad/s'%(s/2/r,2*r/c/(s/2/r),c/s))
print('front one voxel behind the edge: %.1f ms'%(2*r/c*math.log(r/s)*1e3 if 0 else 2*r/c*math.log(2*r/s)*1e3*1.0))
# area law
print('voxel in Planck lengths: %.2f and %.2f'%(math.sqrt(4*math.pi),math.sqrt(8*math.pi)))
# swaps by heat
print('heat one voxel out %.3f beat, swaps over 4 beats %.2g'%(1/2/math.pi,math.exp(-4*2*math.pi)))
# electron and its line
F=9.1093837e-31*c*c/s;print('pull on an electron %.3g N, dead line pulls back %.2g times'%(F,.19*beat/s/F))
# stiffness against shape
mg=1.27e-23*eV/hb;w2=16*math.pi*G*hb/(s**4*c);print('one beat a voxel against shape: %.2g times'%(w2/mg**2))
# friction
print('friction of 4 beats a voxel at full drain: %.2g times c^5/2G'%(4*math.pi*r*r*c/s**3*4*beat/(c**5/2/G)))
# loosening at our galaxy hole
Rg=R(4.3e6);ye=1.95e13;n=4*math.pi*Rg**2/s**2*ye/(2*Rg/c)*1e10*3.15576e7;Ne=ye*s/(2*Rg)
print('loosening may cost %.2g beat'%(4.3e6*Ms*c*c/beat/n/Ne))
# seed
eps=c**4/(8*math.pi*G)*3/r**2*0+M*Ms*c*c/(4/3*math.pi*r**3);print('volume cost under %.2g beat a voxel; seed %.2g R'%(eps*s**3/beat,2*(beat/s**2)/(eps)/r))
Rm=R(6.5e9);e2=6.5e9*Ms*c*c/(4/3*math.pi*Rm**3);print('M87 %.2g'%(e2*s**3/beat))
print('stretch a beat at the edge %.2g; walls let go at %.2g m'%(s/2/r,r*(s/2/r)**(2/3)))
P=3*.685*c**5/2/G;print('one room %.3g W, infall at most %.3g W, short %.2f, 32 rooms %.0f'%(P,c**5/2/G,P/(c**5/2/G),32*P/(c**5/2/G)))
print('inside lasts %.2f us a sun'%(math.pi*G*Ms/c**3*1e6))
print('dead line at %.1f and %.1f times'%(.0969*137.036,.137*137.036))
