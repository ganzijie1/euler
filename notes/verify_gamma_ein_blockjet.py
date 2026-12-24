"""Exact p-local interpolation matrices for exp(-x) and Ein(x)."""
from fractions import Fraction as F
from math import factorial, isqrt


def product(a,b):
    return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(len(a))]


def inverse(p):
    l = isqrt(p-1)+1
    cols = [(i,j) for j in range(l) for i in range(l)][:p]
    m = [[F((-i)**(n-j),factorial(n-j)) if n>=j else F(0) for i,j in cols]
         +[F(n==i) for i in range(p)] for n in range(p)]
    for i in range(p):
        r = next(j for j in range(i,p) if m[j][i])
        m[r],m[i] = m[i],m[r]
        m[i] = [t/m[i][i] for t in m[i]]
        for j in range(p):
            if j!=i:
                m[j] = [a-m[j][i]*b for a,b in zip(m[j],m[i])]
    return cols, [row[p:] for row in m]


def test(p,k):
    cols,mat = inverse(p)
    assert all(c.denominator%p for row in mat for c in row)
    bases = [[F((-i)**(n-j),factorial(n-j)) if n>=j else F(0)
              for n in range(k+1)] for i,j in cols]
    ein = [F(0)]+[F((-1)**(j-1),j*factorial(j)) for j in range(1,k+1)]
    checked = 0
    for j in range(p):
        series = [sum(mat[r][j]*bases[r][n] for r in range(p)) for n in range(k+1)]
        assert series[:p]==[F(i==j) for i in range(p)]
        for i in range((k-j)//p+1):
            if i:
                series = product(ein,series)
            for n,v in enumerate(series):
                scaled = v*p**(2*(n//p))
                assert scaled.denominator%p
                if n//p>=i:
                    target = (-1)**i if n==p*i+j else 0
                    assert (scaled-target).numerator%p==0
                checked+=1
    print(p,k,checked)


if __name__=='__main__':
    for p,k in [(5,32),(7,49),(11,37),(13,51),(17,63)]:
        test(p,k)
