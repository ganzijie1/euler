"""Check common denominators by integer recurrences and direct convolution."""
from math import factorial, gcd, lcm
from fractions import Fraction

def check(limit):
    rad = [1]*(limit+1)
    for p in range(2,limit+1):
        if rad[p] == 1:
            for m in range(p,limit+1,p):
                rad[m] *= p
    a, b, f, den = 0, 1, 1, 1
    for n in range(1,limit+1):
        a += b
        if n <= 80:
            conv = sum(Fraction((-1)**(j-1), j*factorial(n-j)) for j in range(1,n+1))
            assert conv == Fraction(a,n*f)
        predicted = f*rad[n]//(2 if n%4==0 else 1)
        f *= n
        den = lcm(den,f//gcd(a,f))
        assert den == predicted, n
        b = 1-n*b
    print("Common denominators verified up to",limit)

if __name__ == "__main__":
    check(1200)
