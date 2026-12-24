from fractions import Fraction as F
from math import prod, factorial, comb


def check(M, d, x):
    roots = {F(j,2*h) for h in range(1,M+1) for j in range(1,2*h)}
    n = 3*d
    assert n > 2*d+len(roots)-1
    harmonic = [F(0)]
    for i in range(1,2*M*(x+n+1)+1):
        harmonic.append(harmonic[-1]+F(1,i))
    for m in range(2,M+1):
        a = 2*m
        def poly(x):
            return prod(b.denominator*x+b.numerator for b in roots if b!=F(1,a))
        pivot = poly(F(-1,a))*F(1-a,a*a)**d*(-a)**n*factorial(n)
        pivot /= prod(a*i+1 for i in range(x,x+n+1))
        assert pivot
        for h in range(1,M+1):
            total = F(0)
            for j in range(n+1):
                i = x+j
                weight = (-1)**(n-j)*comb(n,j)*(i*(i+1))**d*poly(i)
                total += weight*(harmonic[2*h*(i+1)]-harmonic[2*h*i]
                                 -harmonic[h*(i+1)]+harmonic[h*i])
            expected = 0 if h%m else (-1)**(h//m+1)*F(m,h)*pivot
            assert total==expected, (M,m,h,x)
    return M*(M-1)


if __name__=='__main__':
    print(sum(check(M, 2*M*M, x) for M in range(2,7) for x in (5,43,256)),
          'exact scale identities passed')
