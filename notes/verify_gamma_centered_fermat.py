"""Compare the original weights modulo p^2 with the small odd Fermat quotients."""
from math import comb, isqrt
from fractions import Fraction


def test(p):
    h = (p-1)//2
    kmax = min(h, isqrt(p)+3)
    logs = [0]
    for j in range(1, h+kmax+1):
        a = pow(j, p-1, p**3)-1
        logs.append((2*a-a*a)*pow(2*(p-1), -1, p**3)%p**3)
    values = []
    for k in range(1, kmax+1):
        m = h+k
        den = comb(2*m, m)
        total = p
        for j in range(1, m+1):
            c = Fraction(2*(-1)**(j-1)*p*comb(2*m, m-j), den)
            total -= c.numerator*pow(c.denominator, -1, p**3)*logs[j]
        assert total%p**2 == 0
        values.append(total//p**2%p)
        predicted = 0
        for i in range(1,k+1):
            r = 2*i-1
            coef = 1
            for t in range(1, k+1):
                if t != i:
                    z = 2*t-1
                    coef = coef*z*z*pow(z*z-r*r, -1, p)%p
            predicted += coef*((pow(r, p-1, p*p)-1)//p)
        assert (values[-1]-values[0]-predicted)%p == 0, (p,k)
    assert len(set(values)) > 1
    return kmax


if __name__ == "__main__":
    primes = [p for p in range(11, 401) if all(p%j for j in range(2,isqrt(p)+1))]
    print(len(primes), "primes,", sum(map(test, primes)), "rows")
