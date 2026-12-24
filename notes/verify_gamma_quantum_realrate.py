"""Evaluate the scaled real errors using finite windows and bound omitted weights."""
from mpmath import mp


def scaled(p, x0, r):
    n = x0**p+x0+r
    x = mp.findroot(lambda t:t**p+t-n, x0)
    eta = mp.pi/p
    lam = 2*(1-mp.cos(eta))
    phase = 2*x*mp.sin(eta)-eta/2-2*mp.pi*n/p
    first = n % p
    W = mp.mpf(1)
    t = s = mp.mpf(0)
    for m in range(first,n+1,p):
        j = (n-m)//p
        s += W
        t += W*(mp.harmonic(m)-mp.harmonic(j)/p)
        ratio = ((n-m)/mp.fprod(range(m+1,m+p+1)))**2
        W *= ratio
        if ratio < mp.mpf("0.5") and 2*W*mp.exp(lam*x)*(1+mp.log(n)) < s*mp.mpf("1e-24"):
            break
    val = (-2*p*t/s+2*(p-1)*mp.euler+2*mp.log(p))*mp.exp(lam*x)/(4*mp.pi)
    waves = [mp.exp(2*x*(mp.expj(k*eta)-1)-1j*k*(eta/2+2*mp.pi*n/p))
             for k in range(1,(p+1)//2)]
    full = mp.exp(lam*x)*sum(k*w.imag for k,w in enumerate(waves,1))/(1+2*sum(w.real for w in waves))
    corrected = (1+(mp.cos(eta)-1)/(16*x))*mp.sin(phase-mp.sin(eta)/(16*x))
    return abs(val-mp.sin(phase)), abs(val-full), abs(val-corrected)


if __name__ == "__main__":
    mp.dps = 140
    for p in (5,7,11):
        for x in (20,100,500):
            pairs = [scaled(p,x,r) for r in range(p)]
            err,fullerr,phaseerr = map(max, zip(*pairs))
            print(p,x,mp.nstr(err,6),mp.nstr(fullerr,6),mp.nstr(phaseerr*x*x,6))
            assert fullerr < 2/x
            if x >= 500:
                assert phaseerr < 1/x**2
