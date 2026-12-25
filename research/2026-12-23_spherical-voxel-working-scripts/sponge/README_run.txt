Run in this order (numpy, scipy, matplotlib). Each part a minute or two on four cores. Outputs go to out/, one file per script or sponge.
  foam_signs.py kelvin | check | wp | thrown | evened      which patterns of plus and minus a foam allows (Q1625, Q1626)
  rest.py D|K1|K2|G                                         waves at rest, speed, the two halves, load by kind of window (Q1627 to Q1630)
  zone.py D|K1|K2|G 1|3|12                                  the rest of the zone, speed in three directions (Q1627, Q1628)
  weight.py thick|share|level|layer <sponge>                thickness, imbalance, the wall with two flips (Q1630 to Q1632)
  misfit.py D 3 2x2x2 13; D 3 3x3x3 13; D 8 2x2x2 17; K1 3 3x3x3 11     one wrong sign, a swapped pair (Q1633)
  ceilings.py                                               arithmetic (Q1631, Q1634)
  random_signs.py random 3 16 5 900 <sample> 0.5,0.7 0 ; K1:0.05 3 16 5 1500 <sample> 0.7 0 ; K1|random 3 14 5 900 1 - 1 ; K1|random 6 10 8 1000 1 - 1     (Q1635)
  sea.py                                                    the electron's own filled sea (Q1636)
  displacement.py weights | cost | walls                    plus and minus displacement (Q1637, Q1638)
  naming.py                                                 ports that turn the wave's sign over (Q1639)
  second_way.py                                             the whole matrix at once, as a check
  pace.py <sponge> <strengths>; tilt.py                     added after the lines were fixed
  picture.py sponge | charts                                the two pictures
waves.py holds the four sponges and the block method for the lowest levels. Random draws have fixed seeds.
D: four-port net with its voxels grown. K1, K2: the two patterns of Kelvin's foam. G: three-port net and its mirror image.
