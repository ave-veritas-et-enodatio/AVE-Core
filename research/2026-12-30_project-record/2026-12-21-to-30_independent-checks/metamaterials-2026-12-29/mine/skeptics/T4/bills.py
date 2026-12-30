import math
H=2.19e-18*3.156e7; c=2.998e8; E1=755e3
print("a kg on the rows gains %.1e J a year; a part's noise gives up %.1e J a year"%(c*c*H,E1*H))
print("matter 2.4e-10 J/m3 gains %.1e J/m3 a year on the rows"%(2.4e-10*H))
print("gravity if it stayed put on the rows would grow for atoms by 2H = %.1e a year, factor 4 since half size"%(2*H))
print("noise-made gravity (map, test 18: 160,000 to 720,000 times too strong now) would fit only at 1+z = %.0f to %.0f"%(160e3**.5,720e3**.5))
print("twist: 0.277/0.057 = %.2f sigma, %.4f rad"%(0.277/0.057,math.radians(0.277)))
print("1/137 left alone: 0.30 %% / 1e-6 = %.0f times the limit; per year 2.9e-13 / 1e-18 = %.0e"%(3e-3/1e-6,2.9e-13/1e-18))
print("burst photon of 0.2 MeV: k=%.1e /m; turn for 1e-37 over 1e26 m: %.1f rad"%(0.2e6*1.602e-19/(1.0546e-34*c),1e-37*0.2e6*1.602e-19/(1.0546e-34*c)*1e26/2))
