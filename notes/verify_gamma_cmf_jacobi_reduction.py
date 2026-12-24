from fractions import Fraction as F
from functools import cache
from math import comb, factorial


@cache
def H(n):
    return sum((F(1, i) for i in range(1, n+1)), F(0))


@cache
def Z(n, m):
    q, p = 0, F(0)
    for i in range(n+1):
        w = factorial(i)*comb(n, i)**2*comb(m, i)
        q += w
        p += w*(2*H(n-i)+H(m-i)-2*H(i))
    return q, p


def test(n, x, d):
    w = [0]*(2*d+1)
    for i in range(d+1):
        for j in range(d+1):
            w[i+j] += (-1)**(d-i+j)*comb(d, i)*comb(x+d+i, d)*comb(d, j)
    for j in range(d):
        assert sum(a*comb(x+i, j) for i, a in enumerate(w)) == 0
        assert sum(a*comb(x+i, j)*H(x+i-j) for i, a in enumerate(w)) == 0
    for k in range(2):
        lhs = sum(a*Z(n, x+i)[k] for i, a in enumerate(w))
        assert lhs == (-1)**d*factorial(d)*comb(n, d)**2*Z(n-d, x+d)[k]
    return 1


if __name__ == "__main__":
    print(sum(test(n, x, d) for n in range(1, 19)
              for x in (n, n+1, 2*n) for d in range(n+1)))
