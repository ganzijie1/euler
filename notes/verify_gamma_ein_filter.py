"""Integer arithmetic for the coefficients, numerical saddle comparison."""
from fractions import Fraction
from math import factorial, lcm, log
import mpmath as mp


def block(b, k):
    x, y, a = 2**b, 2**(b-1), b-1
    d = a*k
    center = b*x+a*y+d//2
    m = (center+b-1)//a
    L = lcm(*range(1, m+1))
    h = [0]
    for i in range(1, m+1):
        h.append(h[-1]+L//i)
    # Logarithmic derivative of ((1-z^b)/(1-z))^k
    p = [1]
    for i in range(1, d+1):
        t = (i-1+k)*p[-1]
        if i >= b:
            t += (i-b-b*k)*p[i-b]
        if i > b:
            t += (a*k-i+b+1)*p[i-b-1]
        assert t%i == 0
        p.append(t//i)
    assert sum(p) == b**k
    p = [c << (d-i) for i,c in enumerate(p)]
    f = factorial(m)
    den, num = [0]*b, [0]*b
    for u in range(m+1):
        high = center+b-1-a*u
        v = max(0, (high-b+1-d+b-1)//b)
        if v > high//b:
            continue
        z = f//(factorial(u)*factorial(v))
        while v <= high//b:
            i = center-a*u-b*v
            for j in range(max(0,-i), min(b,d-i+1)):
                w = z*p[i+j]
                den[j] += w
                num[j] += w*(b*h[u]-a*h[v])
            v += 1
            z //= v
    return [Fraction(t,s*L) for t,s in zip(num,den)]


def test(b):
    x, y = 2**b, 2**(b-1)
    k = 2*((b*x+(b-1)*y)//(2*b*b))
    mp.mp.dps = x+50
    alpha = mp.mpf(b-1)/b
    n = x+alpha*y
    vals = block(b,k)
    errors = [mp.mpf(r.numerator)/r.denominator-mp.euler for r in vals]
    mp.mp.dps = 55
    delta = 2*mp.pi/b
    def g(t):
        return (x*mp.exp(1j*t)+y*mp.exp(1j*(alpha*t-delta))-1j*n*t
                +k*mp.log(mp.sin(t/2)/(b*mp.sin((2*mp.pi+t)/(2*b)))))
    z = mp.findroot(lambda t:mp.diff(g,t), 1/mp.sqrt(b))
    q = x+alpha**2*y+k*(1-1/mp.mpf(b)**2)/12
    amp = 4*mp.pi*mp.sqrt(q/(-mp.diff(g,z,2)))*mp.exp(g(z)-x-y-2j*mp.pi*n)
    err = max(abs(e-(amp*mp.exp(-1j*j*(delta+z/b))).imag)
              for j,e in enumerate(errors))/abs(amp)
    print(b,k,'signs',min(errors)<0<max(errors),'max abs',mp.nstr(max(map(abs,errors)),6),
          'relative discrepancy',mp.nstr(err,5),
          'min log q/n',float(min(log(r.denominator) for r in vals)/n),flush=True)


if __name__ == '__main__':
    for b in range(5,11):
        test(b)
