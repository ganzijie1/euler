"""Exact rational checks for the projection onto a prescribed grid."""
from fractions import Fraction as F
from math import comb, factorial, gcd, lcm, prod


def ord2(n):
    return (n & -n).bit_length()-1


def test(d,N):
    n = 3*d
    M = 16*N
    e = n+ord2(factorial(n))-2*d
    grid = lcm(*range(1,M+1))
    h = [F(0)]
    for j in range(1,M+3):
        h.append(h[-1]+F(1,j))
    k = M//2+1
    u = sum((-1)**j*comb(d+1,j)*(k-j)**d*(h[2*(k-j)]-h[k-j]) for j in range(d+2))
    assert ord2(u.denominator) == ord2(M)
    numerator = (-2)**n*factorial(n)
    q = [F(numerator,4**d*prod(2*x+2*j+1 for j in range(n+1))) for x in range(N,120*N+1)]
    assert all(ord2(f.numerator)==e for f in q)
    assert all((2*x+2*n+3)*b==(2*x+1)*a for x,(a,b) in enumerate(zip(q,q[1:]),N))
    common = lcm(*(f.denominator for f in q))
    g = F(gcd(*(int(common*f) for f in q)),common)
    target = F(1,35*grid)
    mod = M*2**e
    def residue(x):
        return x.numerator*pow(x.denominator,-1,mod)%mod
    t = residue(M*target)*pow(residue(M*u),-1,mod)%mod
    assert ((target-t*u)/g).denominator==1
    print(d,N,'exact grid generator passed')


if __name__ == '__main__':
    for d in (2,4,6,8,10):
        for N in (32,64,128):
            test(d,N)
