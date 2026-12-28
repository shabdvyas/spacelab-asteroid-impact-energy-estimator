import math
def impact(diameter_m,velocity_kms,density=3000):
    mass=4/3*math.pi*(diameter_m/2)**3*density
    energy=0.5*mass*(velocity_kms*1000)**2
    megatons=energy/4.184e15
    crater=1.8*(megatons**0.28) if megatons>0 else 0  # rough km scaling
    return mass,megatons,crater
def main():
    cases=[("Chelyabinsk-like",20,19),("Tunguska-like",60,27),("City-block rock",140,20),("1 km asteroid",1000,20),("Chicxulub-like",10000,20)]
    for name,d,v in cases:
        m,mt,cr=impact(d,v)
        print(f"{name:18s} d={d}m v={v}km/s mass={m:.3g}kg energy={mt:.4g} Mt crater~{cr:.2f} km")
if __name__=="__main__": main()
