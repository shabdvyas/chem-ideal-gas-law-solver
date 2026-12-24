# PV = nRT with P in atm, V in litres, T in kelvin.
R=0.082057
def pressure_atm(n,v,t): return n*R*t/v
def volume_l(n,p,t): return n*R*t/p
def moles(p,v,t): return p*v/(R*t)
def temperature_k(p,v,n): return p*v/(n*R)
def to_kelvin(c): return c+273.15
def main():
    print("1 mol at STP (0 C, 1 atm):",round(volume_l(1,1,to_kelvin(0)),3),"L")
    for name,n,v,c in [("O2 cylinder sample",2.0,10.0,25),("CO2 in flask",0.5,2.0,30),("Helium balloon",0.2,5.0,27)]:
        print(f"{name:<20} n={n} mol V={v} L T={c} C -> P={pressure_atm(n,v,to_kelvin(c)):.3f} atm")
    print("Moles in 24.5 L at 1 atm, 25 C:",round(moles(1,24.5,to_kelvin(25)),3))
    assert abs(volume_l(1,1,273.15)-22.414)<0.01
    assert abs(temperature_k(1,volume_l(1,1,300),1)-300)<1e-6
    print("Self-check passed.")
if __name__=="__main__": main()
