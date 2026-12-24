from fractions import Fraction as F
from math import prod,comb,factorial,gcd
from verify_gamma_harmoniclocalorbit import G,D


def factors(q):
    for s in range(1,q):
        for a,b in ((q,s),(2*q,s),(2*q,q+s)):
            g=gcd(a,b)
            yield a//g,b//g


def check(primes,J):
    rows=set(f for q in primes for f in factors(q))
    for p in primes:
        other=rows-{(2*p,1)}
        def A(j):
            return prod(a*j+b for a,b in other)
        r=F(-1,2*p)
        residue=D(r)*A(r)
        assert residue
        for h in (len(rows)+4,len(rows)+15,len(rows)+41):
            R=[(-1)**i*comb(h,i)*D(J+i)*A(J+i) for i in range(h+1)]
            assert sum(F(c,D(J+i)) for i,c in enumerate(R))==0
            for q in primes:
                y=sum(c*G(q,J+i) for i,c in enumerate(R))
                if q!=p:
                    assert y==0
                else:
                    assert y==residue*F((2*p)**h*factorial(h),prod(2*p*(J+i)+1 for i in range(h+1)))
    print(primes,J,len(rows),'passed')


if __name__=='__main__':
    check([2,3,5],40)
    check([2,5,7,11],139)

