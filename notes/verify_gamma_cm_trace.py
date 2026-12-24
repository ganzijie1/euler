"""Independent Fourier sum and reduction checks for CM traces."""
from mpmath import mp
mp.dps=70
coeff=[0]*60
for d in range(1,len(coeff)):
    for k in range(d,len(coeff),d):
        coeff[k]+=240*d**3

def E(z):
    scale=1
    while True:
        z-=mp.nint(z.real)
        if abs(z)>=1:
            break
        scale/=z**4
        z=-1/z
    q=mp.exp(2*mp.pi*1j*z)
    return scale*(1+mp.polyval(coeff[::-1],q))

base=E(mp.mpc(0,1))
for j in range(1,10):
    n=2**j
    r=2*mp.harmonic(n)-mp.harmonic(n*n)-mp.mpf(1)/n
    z=n*r+1j
    via_sum=mp.fsum(E((z+t)/n) for t in range(n))/(n**4*base)
    via_formula=((8-mp.mpf(n)**-3)*E(z)-8*(1-mp.mpf(n)**-3)*E(2*z))/(7*base)
    error=abs(via_sum-via_formula)
    assert error<mp.mpf('1e-60')
    print(n, mp.nstr(error,4),mp.nstr(via_formula,12))
