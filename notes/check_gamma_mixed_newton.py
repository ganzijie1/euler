"""Check endpoint derivatives against the signed binomial transform."""
from math import comb, factorial
from fractions import Fraction


def check(limit):
    # endpoint values of an antiderivative of exp(t)*t^j at t=1, divided by e
    endpoint = [1]
    for j in range(1, 2*limit+1):
        endpoint.append(1-j*endpoint[-1])
    values = []
    d = 1
    for n in range(limit+1):
        f = factorial(n)
        u = sum(comb(n, k)*(f//factorial(k))*endpoint[n+k]
                for k in range(n+1))
        values.append(Fraction(u, f))
        if n:
            d = n*d+(-1)**n
        assert sum((-1)**(n-j)*comb(n, j)*values[j]
                   for j in range(n+1)) == Fraction(d*d, f)
        assert sum((-1)**(n-j)*comb(n, j)*factorial(j)
                   for j in range(n+1)) == d
    print('verified through', limit)


if __name__ == '__main__':
    check(128)
