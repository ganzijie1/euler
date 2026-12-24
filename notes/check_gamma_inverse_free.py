from fractions import Fraction as F
from math import lcm, gcd, prod, comb, factorial


def measure(n,s):
    h=[F()]
    for i in range(1,n+1):
        h.append(h[-1]+F(1,i))
    for i in range(1,n+1):
        h[i]-=F(1,2*i)
    u=[h[2*i]-h[i]-(h[2]-h[1]) for i in range(n//2+1)]
    k=lcm(*range(1,n))
    g=0
    for d in range(4*s-2,n//2-1):
        r=sum((-1)**(d+1-i)*comb(d,i-1)*(i*(i+1))**(2*s)*(u[i+1]-u[i])
              for i in range(1,d+2))
        assert r==F((-2)**d*factorial(d),4**(2*s)*prod(range(3,2*d+4,2)))
        assert (r*k).denominator==1
        g=gcd(g,(r*k).numerator)
    t=2**((n-2).bit_length()-2)
    v=sum((-1)**(t+1-i)*comb(t,i-1)*i**(2*s)*u[i] for i in range(1,t+2))
    assert (k*v).denominator==1
    assert gcd(g,(k*v).numerator)==1
    return n//2-4*s+1


if __name__=='__main__':
    total=0
    for s in range(2,8):
        for n in (64*(s+1),64*(s+1)+2,1024):
            total+=measure(n,s)
    print(total,"harmonic difference formulas and 18 projections checked")

