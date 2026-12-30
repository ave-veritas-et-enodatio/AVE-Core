# WORK - ports (Part B), blind reader
start 2026-12-28 00:53 UTC. Read only QUESTION.md (SURVEY.md not opened: only A7 needs it).
Units: voxel volume 1, width w=1, c=1, hbar=1, eps=mu=1. N = 11.65 beats.
## circuit setup (foam.py)
voxel=node; wall f on link i-j: C=A/l; seam e: loop of 3 links, 1/L = K = seam length/area of dual triangle; modes of C^-1 D^T K D; noise = half sum of w.
Kelvin = power diagram of bcc (dof x,w per voxel). walls: 4 hex A=.515524 l=1.091124 ; 3 sq A=.198425 l=1.259921 ; seam .445449; area/voxel 2.657370; sum A l=3 exactly.
noise per voxel: box16 11.7772, 54 11.8110, 128 11.8166, infinite (k mesh 14^3) 11.8192. Sheet says 11.65 (1.4% less). I use own 11.82 as N.
small-k: w/k-1 = -(0.0103..0.0145) k^2 depending on way and polarization (100: .01033; 110: .01447/.01033; 111: .01309)
strewn power foam (3% of width): eps tensor-1 = 1e-16.
Hessian: noise alone holds Kelvin's shape at kept volumes (least eig 1.67,0.745,0.297 for 16,54,128: falls as box^-2=long sound).
Springy wall: c A (l-l0)^2 : stable c<=~10, buckles c>=20 (numbers N). general c2 between -.33 and 1.36 (c0=0).
## B1 (box 16,54,128,250 done; numbers from box 250, power foam: walls stay flat and square to the link) 1% of film a=1 on one wall
own hex: k=3: dA -.408 dl +.198 dC -.606 % ; k=300: -.361 +.194 -.555 ; trapped a=1: -.417 +.145 -.561 ; a=7 -.117 +.050 -.168 ; vapor a=1 -.438 +.146 -.583
own sq : k=3: -.480 +.100 -.580 ; k=300 -.450 +.101 -.550; trapped a=1 -.498 +.076 -.574 ; a=7 -.216 +.036 -.252
neighbors dC: hex -.01..-.08, sq -.03..-.16 (% for the 1% pull); see stab5.log
Springy c A(l-l0)^2, e'(1)=0, see spring.py. stable only c<~10 (Kelvin has two spans, 1.091 & 1.260)
If noise is only v^-1/3 per voxel (no circuit): power foam a=1: hex dC -1.53, sq -3.04 (box 54); a=1 law 1/a. So the circuit's noise stiffens.
free walls, mean noise: a=1 hex dC -1.51 (lev1, 54) -1.60 (lev2, 16), sq -3.66/-3.40; tilt <=.12 deg
free walls + circuit noise, box16 lev1: noise acts as NEGATIVE tension: hex -.2956, sq -1.2082 (film units). C counts true area: crumples below a=1.208. C counts projected area: Kelvin holds down to a=.169.
 favorite size (no film) with free walls: unstable (30 or 187 negative of ...). 
 free a=1.5: hex dC -.574 sq -.668 (power: about -.45, -.49 at box54); a=7: -.179 -.302 ; tilt .015-.1 deg
## B5 unrelaxed cut through Kelvin (skin.py). cost per w^2 in N. open = ports and seams that lose a voxel are dropped; ground = outside one conductor (C=A/(l/2), part loops)
(100): open -.3704, ground +.3559, skin area 1.549 per square, film +.2915 a  -> a_c 1.271
(110): open -.3382, ground +.3500, skin 1.272, film +.2394 a -> 1.413
(111): open -.4153, ground +.4251, skin 1.558, film +.2931 a -> 1.417
## B3 (shape.py) strewn power foams: static eps, 1/mu = 1 to 1e-15 each, though volumes 0.72-1.40. sum l x A = V I and sum L x A* = V I.
one port alone (C only) +1%: eps along it +0.00561/voxels in box (hex; A l=.5625), .00250 (sq; A l=.25)
nodes moved off (tilt theta, C=A/l'): mean eps-1 = -0.2 <theta^2>  (1 deg -> -7e-5; 5 deg -> -1.6e-3)
## B4 (step.py): split of standing pair. ladder: r = 0.1250 (kw)^2 * step (exact 1/8). Kelvin (100), pitch step: r = 0.1113 (kw)^2 * step (24 layers; .1088,.1104,.1109,.1113)
500 nm: kw=1.2566e-24, (kw)^2=1.579e-48 -> r amplitude 0.111*1.58e-48*.01 = 1.76e-51 ; power 3.1e-102
## skinrelax (100) fixed topology, walls: relaxed a=1 -.145, 1.25 -.065, 1.5 -.006, 2 +.132, 3 +.358 (stops where a seam closes)
## neighbors (tab.py box128), nonlinear settling (nonlin.py box16): 1% hex k=3 -.4233 +.1923 -.6144 (linear -.4243 +.1926 -.6170) ok; +10% pull -5.92, -10% +6.44
opposite walls (next in line) dC +.20 (k=3), sq-sq cross +.18..+.20. all walls at once, box held: no change (1e-17)
flat skin (110) start: noise part -.3407, film +.2278 a -> a_c 1.496
## lone voxel (no ports, no noise) vs foam: trapped law foam wins for a>1.93 (round) / 1.71 (Kelvin shaped); vapor 2.27/2.04
## B2 table printed: k=3 dC -.0645 k=10 -.0213 k=300 -.0007; trapped -.33/a %; vapor a=1 -.396
## bent/tilted: relaxed bent Kelvin (lev2) eps-1=+.00106 if port counts true area, 0 if projected.
free walls, one wall +1% : eps shift*voxels (mean noise a=1) hex (-.0039,+.0019,+.0019) sq (-.0049,.0024,.0024): first order, traceless -> light uneven with direction
circuit noise, free walls, 1% on one wall: eps shift*voxels a=1 hex (-.0026,+.0013,+.0013), a=7 (-.0005,+.00025x2). Random Voronoi 30 points: sum A l n n/V -1 = 7e-16.
skin check with a real box (skincheck.py): open (100) -.3704 (k mesh -.3704). OK
flat relaxed skin (110), trapped law: a=1 -.180, 1.5 -.058, 2 +.061 -> zero at a~1.74. rough relaxed (100): zero at a~1.52
finished; never opened anything else under /home/user; no result seen.
Mon Dec 28 01:11:37 UTC 2026
