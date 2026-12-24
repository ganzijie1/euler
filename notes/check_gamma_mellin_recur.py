"""Check integer shift propagation and finite prefix polynomial bounds."""
from flint import fmpz_poly
from math import comb

X=fmpz_poly([0,1])
one=fmpz_poly([1])


def evaluate(q,a):
    return sum((v*X**(a*i) for i,v in enumerate(q.coeffs())),fmpz_poly())


def verify(q):
    n=q.degree()
    coeff=[one]+[fmpz_poly() for _ in range(n+1)]
    for i in range(n+1):
        for j in reversed(range(1,i+2)):
            coeff[j]-=X**i*coeff[j-1]
    pol=[evaluate(q,i) for i in range(2*n+4)]
    for a in range(n+2,2*n+4):
        assert not sum((coeff[i]*pol[a-i] for i in range(n+2)),fmpz_poly())
        assert all((coeff[i]*pol[a-i]).degree()<=a*n for i in range(n+2))
    return n+2


if __name__=="__main__":
    count=0
    p=one
    for j in range(1,10):
        for i in range(1,j+1):
            p*=one-X**i
            if j<=4:
                count+=verify(p*p)
        assert max(map(abs,p.coeffs()))**2<=(j+1)**(j+1)
    print(count,"step recurrences verified")
