# Sheet for blind readers: does a foam of voxels settle by itself, who pays for a new voxel, and what does a port do when its wall pulls harder?

You are asked to work this out yourself. Somebody else has worked it and you must not see the result; if you come across it, stop reading and say so.

## The picture (all of it put in by hand)
The vacuum is a foam of voxels, all alike on average, that fills space. A wall between two neighbors is a capacitor, a seam where walls meet is a coil. A wall ("port") has an area A, a span l (the whole way between the centers of its two voxels) and a capacity C = A/l (in units of the vacuum's epsilon). Light is a wave of this circuit, 377 ohm and light's pace for waves much longer than a voxel. A voxel is 1e-31 m wide (volume of a voxel: take width cubed; nobody has measured the width). Light's zero-point noise on the circuit is 11.65 beats a voxel, where one beat is hbar c / width; call that amount N, 3.68 million J at 1e-31 m. It goes as one over the voxel's width.

What a voxel of room v holds is e(v) = law(v) + noise(v) (v = 1 at the size where e'(v) = 0, energies in N, noise = v^(-1/3)). Three sorts of law, each adjusted so that e'(1) = 0:
- a favorite size: law = k (v - v0)^2 / 2, nought at its best room v0; k from 8/3 to 300;
- a film of strength a that pulls, with something shut in each voxel that pushes: law = a v^(2/3) + (2a-1) v^(-1/3) (a trapped wave), or a v^(2/3) - (2a-1)/3 ln v (vapor at one temperature, its own heat not counted); a from 0.85 to 7;
- a springy wall: a cost for each wall of c0 A + c1 A l + c2 A l^2.

Names: pressure p = -e'(v), the outside pressure that keeps the same voxels at room v ("pull" if negative). "Settled": p = 0 and the cost rises both ways. Price of one more voxel, mu: what one more voxel costs in a room that is held. "Fixed number": no voxel comes or goes. "Free": voxels come and go until one more costs nothing.

Gravity and growth: the standard laws. Growth of an even flat space: 3 c^2 H^2 / (8 pi G) = the energy per cubic meter that gravity reads; H today 67.4 km/s per megaparsec. The measured level of dark energy is 5.25e-10 J per cubic meter. On this branch gravity is a common mode of the circuit: each voxel's pace of time is like a voltage, the energy on a voxel is like a current fed into its node, and the ties between voxels count only differences of pace.

A person working on this has the working assumption "new voxels can form as space grows, and gravity reads only changes from the vacuum's resting level".

## Part A: the books
A1. How are e, p, v and mu related? Take the three statements "one more voxel costs nothing", "there is no outside pressure", "a voxel holds something". Which of them can be true together?
A2. With a fixed number of voxels, does each law settle by itself, without anything tuned? With voxels free to come and go, does it? What size, level and pressure come out for a favorite size of k = 3 and 10 and for a film round a trapped wave?
A3. Space grows by adding voxels of one size. Someone claims: "the work of stretching pays the whole bill for a new voxel, light's noise included." Is the arithmetic right? Who does the work, and how much can the growth of space pay for each new voxel, (i) if gravity reads the noise, (ii) if it reads only the measured level? In joules, and as a share of what the voxel holds. *Is it fair to say that the rest is "unpaid"? What does the standard theory of gravity say about energy being kept in a growing space?* Think hard about this one; both a yes and a no need a reason.
A4. In gravity's own books (standard law for an even space), does a foam with a fixed number of voxels stay settled if nudged? How fast does it leave?
A5. Does "gravity reads only changes from the resting level" follow from settling? Does it follow from "a floating circuit never feels what it floats at"? If not, what is the least that has to be put in, and does that need a number? Name what is known in print on this (Volovik; Klinkhamer and Volovik; gravity with a given volume) as far as you know it, marked "from memory".
A6. After settling, what could be left over and be read by gravity: an outer skin round the whole vacuum (a ball as wide as 14.5 billion light-years), a pull that new voxels wait for (say one beat, width/c, of waiting), the answer to the push of the light that fills space, what a slow stretch leaves in a foam without loss, voxels strewn by chance. For each: size against the measured level (a power of ten), sign (does it pull like dark energy?), and how it fades as space grows. Does any of them fit?
A7. A leftover whose level goes as the growth rate H to a power n: what n do the distance surveys allow (data in SURVEY.md)?

## Part B: the ports
B1. One wall of an otherwise even foam pulls one per cent harder (one per cent of a film with a = 1). How do its area, its span and its port's capacity change? Its neighbors'? For Kelvin's foam, laws as above.
B2. All walls pull one per cent harder: same questions.
B3. Do 377 ohm and light's pace survive, for one wall, for all walls, for soft and for stiff walls? Is there an exact reason, and what does it assume about the shape of the walls (flat? square to the way between the voxels?) and about the gap? List every condition.
B4. Someone says "unequal ports bend or partly reflect a signal". For which waves, and how strongly? Give the amplitude or power, and say which, for a step of one per cent in width and visible light.
B5. A cut through the foam ("skin"): what does a square of voxel width cost in light's noise alone, and with a film a? From what film strength on does the skin hold a drop together?

Give for each answer: the number with its range, how you got it, how sure you are, and what it would hang on. Say plainly which of these results are identities that would hold for any medium.
