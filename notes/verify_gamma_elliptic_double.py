from fractions import Fraction as F
from math import comb


def coeff(n,t):
    c,d = [F(1)], [F(0)]
    for j in range(n):
        x,y = t+j+F(1,2), t+j+1
        u = x*x/(y*(j+1))
        d.append(u*(d[-1]+c[-1]*(2/x-1/y)))
        c.append(c[-1]*u)
    return c,d


def reflect(row):
    n = len(row)-1
    return [sum((-1)**j*comb(i,j)*row[i] for i in range(j,n+1))
            -(-1)**n*row[j] for j in range(n+1)]


def check(n):
    for row in coeff(n,-n-F(1,2)):
        assert not any(reflect(row))
    a,b = map(reflect,coeff(n,F(0)))
    H = [F(0)]
    for j in range(1,2*n+1):
        H.append(H[-1]+F(1,j))
    p = 2*n+1
    assert b[-2]/a[-2] == 4*H[2*n]-3*H[n]+F(4,p)-F(4,p-2)
    if all(p%j for j in range(2,p)):
        assert all(x.numerator % p**2 == 0 and x.denominator % p for x in a)
        assert all(x.numerator % p == 0 and x.denominator % p for x in b)
        assert a[-2].numerator % p**3 and b[-2].numerator % p**2


if __name__ == "__main__":
    for n in range(1,65):
        check(n)
    print("64 exact reflection checks passed")
