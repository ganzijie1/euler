"""Test harmonic block lifts with rational recurrence data."""
from fractions import Fraction as F
from sympy import primerange


def residue(x,p):
    return (x.numerator*pow(x.denominator,-1,p))%p


def check(limit):
    a,b,h,d = [F(0)],[1],[F(0)],[0]
    for j in range(1,limit**2):
        a.append(2*j*a[-1]-(j-1)**2*a[j-2]+F(2,j)-1)
        b.append(2*j*b[-1]-(j-1)**2*b[j-2])
        h.append(h[-1]+F(1,j))
        if j<limit:
            from math import comb, factorial
            d.append(sum(2*comb(j,i)**2*factorial(i)*(h[j]-h[j-i]) for i in range(j+1)))
    total = 0
    for p in primerange(3,limit):
        for k in range(1,p):
            for r in range(p):
                n = p*k+r
                assert (b[n]-b[r]-p*k*(d[r]-k*b[r]))%(p*p)==0
                assert residue(a[n]-2*h[k]*b[n]/p-a[r]-k*(k+2)*b[r],p)==0
                total += 1
    print('verified',total)


def singular(limit):
    hits = []
    for p in primerange(3,limit):
        b = [1,2]
        for i in range(2,2*p):
            b.append((2*i*b[-1]-(i-1)**2*b[-2])%(p*p))
        for i in range(1,p):
            if not b[i] and not b[i+p]:
                hits.append((p,i,'Q'))
            if (2*b[i]-i*b[i-1])%(p*p)==0 and (2*b[i+p]-(i+p)*b[i+p-1])%(p*p)==0:
                hits.append((p,i,'T'))
    print('singular',hits)


if __name__=='__main__':
    check(32)
    singular(2500)
